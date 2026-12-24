#!/usr/bin/env python3
"""Tests for the grading engine (scripts/resolve_expired.py) and ticket validation."""
import contextlib
import datetime
import io
import os
import subprocess
import sys
import tempfile
import unittest

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO_ROOT, "scripts"))

from casebook import risk_anchor  # noqa: E402
from fetch_candles import interval_from_toml  # noqa: E402
from journal import TomlError, parse_iso, ts, validate_trade  # noqa: E402
from resolve_expired import load_candles, replay, write_review  # noqa: E402
import costs  # noqa: E402

SCRIPTS = os.path.join(REPO_ROOT, "scripts")

T0 = datetime.datetime(2026, 1, 1, 0, 0, tzinfo=datetime.timezone.utc)


def candle(i, o, h, l, c):
    return (T0 + datetime.timedelta(hours=i), o, h, l, c)


def ticket(side, etype, price, tp, sl):
    return {"side": side, "etype": etype, "price": price, "tp": tp, "sl": sl}


class ReplayTests(unittest.TestCase):
    def test_long_tp_is_win(self):
        res = replay(ticket("LONG", "MARKET", None, 110.0, 95.0), [
            candle(0, 100, 102, 99, 100),
            candle(1, 100, 111, 99, 110),
        ])
        self.assertEqual(res["kind"], "WIN")
        self.assertAlmostEqual(res["pct"], 10.0)

    def test_long_sl_is_loss(self):
        res = replay(ticket("LONG", "LIMIT", 100.0, 110.0, 95.0), [
            candle(0, 102, 103, 99, 101),
            candle(1, 101, 102, 94, 95),
        ])
        self.assertEqual(res["kind"], "LOSS")
        self.assertAlmostEqual(res["pct"], -5.0)

    def test_short_tp_is_win(self):
        res = replay(ticket("SHORT", "MARKET", None, 90.0, 105.0), [
            candle(0, 100, 101, 99, 100),
            candle(1, 100, 100, 89, 90),
        ])
        self.assertEqual(res["kind"], "WIN")
        self.assertAlmostEqual(res["pct"], 10.0)

    def test_short_sl_is_loss(self):
        res = replay(ticket("SHORT", "LIMIT", 100.0, 90.0, 105.0), [
            candle(0, 98, 101, 97, 99),
            candle(1, 100, 106, 99, 105),
        ])
        self.assertEqual(res["kind"], "LOSS")
        self.assertAlmostEqual(res["pct"], -5.0)

    def test_both_tp_and_sl_in_one_candle_is_loss(self):
        res = replay(ticket("LONG", "LIMIT", 100.0, 110.0, 95.0), [
            candle(0, 101, 102, 99, 101),
            candle(1, 101, 111, 94, 100),
        ])
        self.assertEqual(res["kind"], "LOSS")

    def test_gap_through_sl_after_fill_exits_at_gap_open(self):
        res = replay(ticket("LONG", "LIMIT", 100.0, 120.0, 95.0), [
            candle(0, 101, 102, 99, 101),
            candle(1, 80, 85, 79, 82),
        ])
        self.assertEqual(res["kind"], "LOSS")
        self.assertAlmostEqual(res["exit_px"], 80.0)
        self.assertAlmostEqual(res["pct"], -20.0)

    def test_limit_never_fills_is_unfilled(self):
        res = replay(ticket("LONG", "LIMIT", 100.0, 120.0, 95.0), [
            candle(0, 105, 107, 101, 104),
            candle(1, 104, 108, 102, 106),
        ])
        self.assertEqual(res["kind"], "UNFILLED")
        self.assertIsNone(res["pct"])


class AmbiguousPathTests(unittest.TestCase):
    def test_first_candle_after_place_at_marks_review_ambiguous(self):
        with tempfile.TemporaryDirectory(dir=os.path.dirname(os.path.abspath(__file__))) as d:
            info = {"place_at": T0, "etype": "LIMIT"}
            res = {"kind": "WIN", "pct": 10.0, "fill_px": 100.0, "fill_i": 0,
                   "exit_px": 110.0, "exit_i": 1, "label_note": None}
            candles = [candle(0, 100, 101, 99, 100), candle(1, 100, 111, 99, 110)]
            first_gap = datetime.timedelta(minutes=30)
            write_review(d, "WIN+10.00%_2026-01-01T0000Z_TEST", res, candles,
                         datetime.timedelta(hours=1), info, first_gap=first_gap)
            with open(os.path.join(d, "review.md"), encoding="utf-8") as fh:
                text = fh.read()
            self.assertIn("AMBIGUOUS", text)


class OverlapCandleTests(unittest.TestCase):
    def test_placement_mid_candle_uses_overlapping_candle_without_ambiguous(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "outcome_candles.csv"), "w", encoding="utf-8") as fh:
                fh.write("time,open,high,low,close\n")
                fh.write("2026-01-01T12:00:00Z,100,100.5,99.5,100\n")
                fh.write("2026-01-01T13:00:00Z,100,111,99,110\n")
                fh.write("2026-01-01T14:00:00Z,110,111,109,110\n")
            place = parse_iso("2026-01-01T12:30:00Z")
            now = parse_iso("2026-01-01T15:00:00Z")
            candles, step = load_candles(d, place, now)
            self.assertEqual(ts(candles[0][0]), "2026-01-01T12:00:00Z")
            info = {"place_at": place, "side": "LONG", "etype": "MARKET",
                    "price": None, "tp": 110.0, "sl": 95.0, "interval": "1h"}
            res = replay(info, candles)
            self.assertEqual(res["kind"], "WIN")
            self.assertAlmostEqual(res["pct"], 10.0)
            write_review(d, "WIN+10.00%_2026-01-01T1230Z_BTCUSDT", res, candles,
                         step, info, first_gap=candles[0][0] - place)
            with open(os.path.join(d, "review.md"), encoding="utf-8") as fh:
                text = fh.read()
            self.assertNotIn("AMBIGUOUS", text)
            self.assertIn("Placement falls inside the first candle", text)


class MissingFirstCandleTests(unittest.TestCase):
    def test_missing_first_candle_is_ambiguous_and_excluded_from_clean_set(self):
        with tempfile.TemporaryDirectory() as d:
            trades = os.path.join(d, "trades")
            os.makedirs(trades)
            name = "LOSS-5.00%_2026-01-01T1230Z_BTCUSDT"
            folder = make_folder(
                trades, name,
                toml_text(tp=110.0, sl=95.0, place_at="2026-01-01T12:30:00Z"),
                candles=("time,open,high,low,close\n"
                         "2026-01-01T13:00:00Z,100,101,99,100\n"
                         "2026-01-01T14:00:00Z,100,101,94,95\n"
                         "2026-01-01T15:00:00Z,95,96,94,95\n"))
            place = parse_iso("2026-01-01T12:30:00Z")
            now = parse_iso("2026-01-01T16:00:00Z")
            candles, step = load_candles(folder, place, now)
            self.assertEqual(ts(candles[0][0]), "2026-01-01T13:00:00Z")
            info = {"place_at": place, "etype": "LIMIT"}
            res = {"kind": "LOSS", "pct": -5.0, "fill_px": 100.0, "fill_i": 0,
                   "exit_px": 95.0, "exit_i": 1, "label_note": None}
            write_review(folder, name, res, candles, step, info,
                         first_gap=candles[0][0] - place)
            with open(os.path.join(folder, "review.md"), encoding="utf-8") as fh:
                text = fh.read()
            self.assertIn("AMBIGUOUS", text)
            make_folder(trades, "WIN+10.00%_2026-01-01T1230Z_ETHUSDT",
                        toml_text(), review="# Review\nOutcome: WIN+10.00%\n")
            out = subprocess.run(
                [sys.executable, os.path.join(SCRIPTS, "casebook.py"), "--root", d],
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True).stdout
            self.assertIn("CLEAN RESULTS  (excludes 1 ambiguous graded trade)", out)
            self.assertIn("ALL RESULTS (includes 1 ambiguous)", out)


class ValidatorTests(unittest.TestCase):
    def _base(self):
        return {
            ("", "symbol"): "BTCUSDT",
            ("", "side"): "LONG",
            ("entry", "type"): "LIMIT",
            ("entry", "price"): 100.0,
            ("exit", "tp"): 120.0,
            ("exit", "sl"): 95.0,
            ("schedule", "place_at"): "2026-01-01T00:00:00Z",
        }

    def test_long_with_sl_above_entry_is_rejected(self):
        data = self._base()
        data[("exit", "sl")] = 105.0
        with self.assertRaises(TomlError):
            validate_trade(data)

    def test_long_with_sl_below_entry_is_accepted(self):
        self.assertEqual(validate_trade(self._base())["side"], "LONG")

    def test_legacy_ticket_without_interval_parses(self):
        self.assertIsNone(validate_trade(self._base())["interval"])

    def test_bad_interval_is_rejected(self):
        data = self._base()
        data[("entry", "interval")] = "7q"
        with self.assertRaises(TomlError):
            validate_trade(data)


def toml_text(side="LONG", etype="LIMIT", price=100.0, ref_price=None,
              interval="1h", tp=110.0, sl=95.0, place_at="2026-01-01T00:00:00Z",
              symbol="BTCUSDT", fill_price=None):
    lines = [
        'symbol   = "%s"' % symbol,
        'side     = "%s"' % side,
        '', '[entry]', 'type     = "%s"' % etype,
    ]
    if interval is not None:
        lines.append('interval = "%s"' % interval)
    if price is not None:
        lines.append('price    = %s' % price)
    if ref_price is not None:
        lines.append('ref_price = %s' % ref_price)
    if fill_price is not None:
        lines.append('fill_price = %s' % fill_price)
    lines += ['', '[exit]', 'tp       = %s' % tp, 'sl       = %s' % sl,
              '', '[schedule]', 'place_at  = ' + place_at, '']
    return "\n".join(lines)


def make_folder(trades_root, name, toml, review=None, candles=None):
    d = os.path.join(trades_root, name)
    os.makedirs(d)
    with open(os.path.join(d, "trade.toml"), "w", encoding="utf-8") as fh:
        fh.write(toml)
    if review is not None:
        with open(os.path.join(d, "review.md"), "w", encoding="utf-8") as fh:
            fh.write(review)
    if candles is not None:
        with open(os.path.join(d, "outcome_candles.csv"), "w", encoding="utf-8") as fh:
            fh.write(candles)
    return d


class MarketRTests(unittest.TestCase):
    def test_risk_anchor_prefers_price_then_ref_price(self):
        self.assertEqual(risk_anchor({"entry": 100.0, "ref_price": 99.0}), (100.0, "price"))
        self.assertEqual(risk_anchor({"entry": None, "ref_price": 99.0}), (99.0, "ref_price"))
        self.assertIsNone(risk_anchor({"entry": None, "ref_price": None}))

    def test_casebook_computes_market_r_from_ref_price(self):
        with tempfile.TemporaryDirectory() as d:
            trades = os.path.join(d, "trades")
            os.makedirs(trades)
            make_folder(trades, "WIN+10.00%_2026-01-01T0000Z_BTCUSDT",
                        toml_text(etype="MARKET", price=None, ref_price=100.0, tp=110.0, sl=95.0),
                        review="# Review\nOutcome: WIN\n")
            make_folder(trades, "WIN+4.00%_2026-01-01T0000Z_ETHUSDT",
                        toml_text(etype="MARKET", price=None, ref_price=None, tp=110.0, sl=95.0),
                        review="# Review\nOutcome: WIN\n")
            out = subprocess.run(
                [sys.executable, os.path.join(SCRIPTS, "casebook.py"), "--root", d],
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True).stdout
            self.assertIn("with risk=1", out)
            self.assertIn("(no entry price: 1)", out)
            self.assertIn("ref_price risk: 1", out)
            self.assertIn("[risk from entry.ref_price]", out)


class CandleValidationTests(unittest.TestCase):
    def _load(self, rows):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "outcome_candles.csv"), "w", encoding="utf-8") as fh:
                fh.write("time,open,high,low,close\n")
                for r in rows:
                    fh.write(",".join(str(x) for x in r) + "\n")
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                try:
                    load_candles(d, T0, T0 + datetime.timedelta(hours=2))
                except SystemExit as e:
                    return e, err.getvalue()
            return None, err.getvalue()

    def _reject(self, bad_row, needle):
        good = ("2026-01-01T00:00:00Z", 100, 102, 99, 101)
        exc, err = self._load([good, bad_row])
        self.assertIsNotNone(exc, "expected rejection, stderr=%r" % err)
        self.assertIn(needle, err)
        self.assertIn("2026-01-01T01:00:00Z", err)

    def test_valid_candles_load(self):
        exc, err = self._load([
            ("2026-01-01T00:00:00Z", 100, 102, 99, 101),
            ("2026-01-01T01:00:00Z", 101, 103, 100, 102),
        ])
        self.assertIsNone(exc, err)

    def test_nan_price_rejected(self):
        self._reject(("2026-01-01T01:00:00Z", "nan", 102, 99, 101), "non-finite")

    def test_inf_price_rejected(self):
        self._reject(("2026-01-01T01:00:00Z", 100, "inf", 99, 101), "non-finite")

    def test_zero_price_rejected(self):
        self._reject(("2026-01-01T01:00:00Z", 0, 102, 99, 101), "zero or negative")

    def test_negative_price_rejected(self):
        self._reject(("2026-01-01T01:00:00Z", 100, 102, -99, 101), "zero or negative")

    def test_high_below_low_rejected(self):
        self._reject(("2026-01-01T01:00:00Z", 100, 98, 99, 100), "high < low")

    def test_open_outside_range_rejected(self):
        self._reject(("2026-01-01T01:00:00Z", 105, 102, 99, 101), "open outside")

    def test_close_outside_range_rejected(self):
        self._reject(("2026-01-01T01:00:00Z", 100, 102, 99, 98), "close outside")


class RepeatedSettlementTests(unittest.TestCase):
    def test_already_settled_folder_is_not_regraded(self):
        with tempfile.TemporaryDirectory() as d:
            trades = os.path.join(d, "trades")
            os.makedirs(trades)
            name = "WIN+10.00%_2026-01-01T0000Z_BTCUSDT"
            review = "# Review\nOutcome: WIN+10.00%\nExit: WIN at 110.0 (candle 2026-01-01T01:00:00Z)\n"
            folder = make_folder(trades, name, toml_text(), review=review,
                                 candles="time,open,high,low,close\n2026-01-01T00:00:00Z,100,102,99,101\n") 
            r = subprocess.run(
                [sys.executable, os.path.join(SCRIPTS, "resolve_expired.py"), "--root", d, name],
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
            self.assertNotEqual(r.returncode, 0)
            self.assertTrue(os.path.isdir(folder))
            with open(os.path.join(folder, "review.md"), encoding="utf-8") as fh:
                self.assertEqual(fh.read(), review)


class CleanAmbiguousPartitionTests(unittest.TestCase):
    def test_casebook_separates_clean_and_ambiguous(self):
        with tempfile.TemporaryDirectory() as d:
            trades = os.path.join(d, "trades")
            os.makedirs(trades)
            make_folder(trades, "WIN+10.00%_2026-01-01T0000Z_BTCUSDT",
                        toml_text(), review="# Review\nOutcome: WIN+10.00%\n")
            make_folder(trades, "LOSS-5.00%_2026-01-01T0000Z_ETHUSDT",
                        toml_text(tp=110.0, sl=95.0),
                        review="# Review\nOutcome: LOSS-5.00%\nData quality: the first 30 minutes "
                               "after placement are unobserved; the outcome is AMBIGUOUS\n")
            out = subprocess.run(
                [sys.executable, os.path.join(SCRIPTS, "casebook.py"), "--root", d],
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True).stdout
            self.assertIn("CLEAN RESULTS  (excludes 1 ambiguous graded trade)", out)
            self.assertIn("ALL RESULTS (includes 1 ambiguous)", out)
            self.assertIn("AMBIGUITY  graded outcomes marked AMBIGUOUS in review.md: 1 of 2", out)
            clean_part, all_part = out.split("ALL RESULTS (includes 1 ambiguous)", 1)
            self.assertIn("sum % +10.00%", clean_part)
            self.assertIn("sum % +5.00%", all_part)


class IntervalTests(unittest.TestCase):
    def test_fetch_reads_entry_interval(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "trade.toml"), "w", encoding="utf-8") as fh:
                fh.write(toml_text(interval="5m"))
            self.assertEqual(interval_from_toml(d), "5m")

    def test_fetch_fails_without_interval(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "trade.toml"), "w", encoding="utf-8") as fh:
                fh.write(toml_text(interval=None))
            err = io.StringIO()
            with contextlib.redirect_stderr(err):
                with self.assertRaises(SystemExit):
                    interval_from_toml(d)
            self.assertIn("entry.interval", err.getvalue())


CANDLES_WIN = ("time,open,high,low,close\n"
               "2026-01-01T00:00:00Z,100,101,99,100\n"
               "2026-01-01T01:00:00Z,100,111,99,110\n")
CANDLES_LOSS = ("time,open,high,low,close\n"
                "2026-01-01T00:00:00Z,100,101,99,100\n"
                "2026-01-01T01:00:00Z,100,101,94,95\n")


def run_script(script, args):
    return subprocess.run(
        [sys.executable, os.path.join(SCRIPTS, script)] + args,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)


class FillPriceTests(unittest.TestCase):
    def _settle(self, d, name, now="2026-01-01T02:00:00Z"):
        return run_script("resolve_expired.py", ["--root", d, name, "--now", now])

    def _toml(self, folder):
        with open(os.path.join(folder, "trade.toml"), encoding="utf-8") as fh:
            return fh.read()

    def test_win_writes_fill_price_to_trade_toml(self):
        with tempfile.TemporaryDirectory() as d:
            trades = os.path.join(d, "trades")
            os.makedirs(trades)
            name = "PENDING_2026-01-01T0000Z_BTCUSDT"
            make_folder(trades, name, toml_text(tp=110.0, sl=95.0), candles=CANDLES_WIN)
            r = self._settle(d, name)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            done = os.path.join(trades, "WIN+10.01%_2026-01-01T0000Z_BTCUSDT")
            self.assertTrue(os.path.isdir(done), r.stdout + r.stderr)
            self.assertIn("fill_price = 100.0", self._toml(done))

    def test_loss_writes_fill_price_to_trade_toml(self):
        with tempfile.TemporaryDirectory() as d:
            trades = os.path.join(d, "trades")
            os.makedirs(trades)
            name = "PENDING_2026-01-01T0000Z_BTCUSDT"
            make_folder(trades, name, toml_text(tp=110.0, sl=95.0), candles=CANDLES_LOSS)
            r = self._settle(d, name)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            done = os.path.join(trades, "LOSS-5.08%_2026-01-01T0000Z_BTCUSDT")
            self.assertTrue(os.path.isdir(done), r.stdout + r.stderr)
            self.assertIn("fill_price = 100.0", self._toml(done))

    def test_unfilled_and_close_do_not_write_fill_price(self):
        cases = (
            ("UNFILLED", "time,open,high,low,close\n"
                         "2026-01-01T00:00:00Z,105,107,101,104\n"
                         "2026-01-01T01:00:00Z,104,108,102,106\n"),
            ("CLOSE", "time,open,high,low,close\n"
                      "2026-01-01T00:00:00Z,105,111,104,110\n"
                      "2026-01-01T01:00:00Z,110,111,109,110\n"),
        )
        for label, csv_text in cases:
            with self.subTest(outcome=label), tempfile.TemporaryDirectory() as d:
                trades = os.path.join(d, "trades")
                os.makedirs(trades)
                name = "PENDING_2026-01-01T0000Z_BTCUSDT"
                folder = make_folder(trades, name, toml_text(tp=110.0, sl=95.0),
                                     candles=csv_text)
                r = self._settle(d, name)
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
                self.assertTrue(os.path.isdir(folder), "folder was renamed: " + r.stdout)
                self.assertNotIn("fill_price", self._toml(folder))

    def test_rerun_on_terminal_folder_is_refused_and_fill_price_not_duplicated(self):
        with tempfile.TemporaryDirectory() as d:
            trades = os.path.join(d, "trades")
            os.makedirs(trades)
            name = "PENDING_2026-01-01T0000Z_BTCUSDT"
            make_folder(trades, name, toml_text(tp=110.0, sl=95.0), candles=CANDLES_WIN)
            r = self._settle(d, name)
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            done_name = "WIN+10.01%_2026-01-01T0000Z_BTCUSDT"
            done = os.path.join(trades, done_name)
            before = self._toml(done)
            self.assertEqual(before.count("fill_price"), 1)
            r2 = self._settle(d, done_name)
            self.assertNotEqual(r2.returncode, 0)
            self.assertEqual(self._toml(done), before)
            self.assertEqual(self._toml(done).count("fill_price"), 1)


class DataQualityTests(unittest.TestCase):
    def _settle(self, d, name, now):
        return run_script("resolve_expired.py", ["--root", d, name, "--now", now])

    def _settled_review(self, d, now):
        trades = os.path.join(d, "trades")
        os.makedirs(trades)
        name = "PENDING_2026-01-01T0000Z_BTCUSDT"
        make_folder(trades, name, toml_text(tp=110.0, sl=95.0), candles=self.csv)
        r = self._settle(d, name, now)
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        done = os.path.join(trades, "WIN+10.01%_2026-01-01T0000Z_BTCUSDT")
        self.assertTrue(os.path.isdir(done), r.stdout + r.stderr)
        with open(os.path.join(done, "review.md"), encoding="utf-8") as fh:
            return fh.read()

    csv = ("time,open,high,low,close\n"
           "2026-01-01T00:00:00Z,100,101,99,100\n"
           "2026-01-01T01:00:00Z,100,101,99,100\n"
           "2026-01-01T03:00:00Z,100,111,99,110\n"
           "2026-01-01T04:00:00Z,110,111,109,110\n")

    def test_missing_candle_inside_window_settles_but_is_flagged_ambiguous(self):
        with tempfile.TemporaryDirectory() as d:
            text = self._settled_review(d, "2026-01-01T05:00:00Z")
            self.assertIn("Data quality:", text)
            self.assertIn("missing candles between 2026-01-01T01:00:00Z and "
                          "2026-01-01T03:00:00Z", text)
            self.assertIn("AMBIGUOUS", text)
            out = run_script("casebook.py", ["--root", d]).stdout
            self.assertIn("CLEAN RESULTS  (excludes 1 ambiguous graded trade)", out)
            self.assertIn("AMBIGUITY  graded outcomes marked AMBIGUOUS in review.md: 1 of 1", out)

    def test_complete_series_has_no_data_quality_line(self):
        with tempfile.TemporaryDirectory() as d:
            trades = os.path.join(d, "trades")
            os.makedirs(trades)
            name = "PENDING_2026-01-01T0000Z_BTCUSDT"
            make_folder(trades, name, toml_text(tp=110.0, sl=95.0), candles=CANDLES_WIN)
            r = self._settle(d, name, "2026-01-01T02:00:00Z")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            done = os.path.join(trades, "WIN+10.01%_2026-01-01T0000Z_BTCUSDT")
            with open(os.path.join(done, "review.md"), encoding="utf-8") as fh:
                text = fh.read()
            self.assertNotIn("Data quality:", text)
            self.assertNotIn("AMBIGUOUS", text)

    def test_csv_spacing_finer_than_interval_is_a_spacing_mismatch(self):
        with tempfile.TemporaryDirectory() as d:
            trades = os.path.join(d, "trades")
            os.makedirs(trades)
            name = "PENDING_2026-01-01T0000Z_BTCUSDT"
            make_folder(trades, name, toml_text(interval="1h", tp=110.0, sl=95.0),
                        candles=("time,open,high,low,close\n"
                                 "2026-01-01T00:00:00Z,100,101,99,100\n"
                                 "2026-01-01T00:15:00Z,100,105,99,104\n"
                                 "2026-01-01T00:30:00Z,100,111,99,110\n"))
            r = self._settle(d, name, "2026-01-01T02:00:00Z")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            done = os.path.join(trades, "WIN+10.01%_2026-01-01T0000Z_BTCUSDT")
            self.assertTrue(os.path.isdir(done), r.stdout + r.stderr)
            with open(os.path.join(done, "review.md"), encoding="utf-8") as fh:
                text = fh.read()
            self.assertIn("candle spacing 15m differs from configured interval step 1.0h", text)
            self.assertIn("AMBIGUOUS", text)
            self.assertNotIn("missing candles", text)
            self.assertIn("step 1:00:00", text)


class FillPriceRiskTests(unittest.TestCase):
    def test_casebook_r_uses_fill_price_when_present(self):
        with tempfile.TemporaryDirectory() as d:
            trades = os.path.join(d, "trades")
            os.makedirs(trades)
            make_folder(trades, "WIN+10.00%_2026-01-01T0000Z_BTCUSDT",
                        toml_text(price=100.0, fill_price=101.0, tp=110.0, sl=95.0),
                        review="# Review\nOutcome: WIN+10.00%\n")
            out = run_script("casebook.py", ["--root", d]).stdout
            self.assertIn("[risk from fill_price]", out)
            self.assertIn("(fill_price risk: 1)", out)
            self.assertIn("R +1.68", out)
            self.assertIn("(risk 5.94%, result +10.00%)", out)


class ChartIntervalTests(unittest.TestCase):
    def _finalize(self, d, extra):
        return run_script("finalize.py", [
            "--root", d, "IDEA_2026-01-01T0000Z_BTCUSDT", "--side", "LONG",
            "--type", "LIMIT", "--price", "100", "--interval", "1h",
            "--tp", "110", "--sl", "95"] + extra)

    def test_missing_chart_interval_errors(self):
        with tempfile.TemporaryDirectory() as d:
            trades = os.path.join(d, "trades")
            os.makedirs(trades)
            folder = make_folder(trades, "IDEA_2026-01-01T0000Z_BTCUSDT", "")
            r = self._finalize(d, [])
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("--chart-interval", r.stderr)
            self.assertTrue(os.path.isdir(folder))

    def test_chart_interval_and_interval_both_written(self):
        with tempfile.TemporaryDirectory() as d:
            trades = os.path.join(d, "trades")
            os.makedirs(trades)
            make_folder(trades, "IDEA_2026-01-01T0000Z_BTCUSDT", "")
            r = self._finalize(d, ["--chart-interval", "15m"])
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            done = os.path.join(trades, "PENDING_2026-01-01T0000Z_BTCUSDT")
            self.assertTrue(os.path.isdir(done), r.stdout + r.stderr)
            with open(os.path.join(done, "trade.toml"), encoding="utf-8") as fh:
                text = fh.read()
            self.assertIn('interval = "1h"', text)
            self.assertIn('chart_interval = "15m"', text)



class CostModelTests(unittest.TestCase):
    """The measured cost model (scripts/costs.py) applied at settlement."""

    def _info(self, side, etype, price, tp, sl):
        return {"side": side, "etype": etype, "price": price, "tp": tp, "sl": sl}

    def test_limit_entry_has_no_entry_slippage(self):
        r = costs.entry_slip_bps({"etype": "LIMIT", "price": 100.0}, 100.0)
        self.assertEqual(r, 0.0)

    def test_stop_market_entry_carries_the_measured_slip(self):
        r = costs.entry_slip_bps({"etype": "STOP_MARKET", "price": 100.0}, 100.0)
        self.assertAlmostEqual(r, 14.1)

    def test_gapped_stop_fill_is_not_charged_twice(self):
        # the replay filled a gap at the candle open, above the stop: no extra slip
        r = costs.entry_slip_bps({"etype": "STOP_MARKET", "price": 100.0}, 101.5)
        self.assertEqual(r, 0.0)

    def test_fee_legs_follow_maker_taker(self):
        self.assertAlmostEqual(costs.fee_bps({"etype": "LIMIT"}, "WIN"), 2.5)
        self.assertAlmostEqual(costs.fee_bps({"etype": "LIMIT"}, "LOSS"), 5.25)
        self.assertAlmostEqual(costs.fee_bps({"etype": "STOP_MARKET"}, "WIN"), 5.25)
        self.assertAlmostEqual(costs.fee_bps({"etype": "STOP_MARKET"}, "LOSS"), 8.0)

    def test_costs_deepen_a_loss_and_barely_move_a_limit_win(self):
        # Measured geometry: a TP exit fills 3.4 bps BETTER than the level (touched, never
        # crossed) while a LIMIT round trip costs 2.5 bps of maker fees - so a clean limit
        # win books a hair better than gross, not worse.
        win = costs.apply(self._info("LONG", "LIMIT", 100.0, 110.0, 95.0), 100.0, 110.0, "WIN", level=110.0)
        self.assertAlmostEqual(win["net_pct"], 10.01, places=2)
        self.assertAlmostEqual(win["net_pct"] - win["gross_pct"], 0.0124, places=3)
        # A stop exit takes taker fees plus adverse slip, so a loss always books deeper.
        loss = costs.apply(self._info("LONG", "LIMIT", 100.0, 110.0, 95.0), 100.0, 95.0, "LOSS", level=95.0)
        self.assertLess(loss["net_pct"], loss["gross_pct"])
        self.assertAlmostEqual(loss["net_pct"], -5.08, places=2)
        # A STOP_MARKET ticket pays the taker entry slip too, so its win is curtailed.
        sw = costs.apply(self._info("LONG", "STOP_MARKET", 100.0, 110.0, 95.0), 100.0, 110.0, "WIN", level=110.0)
        self.assertLess(sw["net_pct"], sw["gross_pct"])

    def test_replay_is_gross_by_default_and_costed_on_request(self):
        info = self._info("LONG", "LIMIT", 100.0, 110.0, 95.0)
        candles = [candle(0, 100, 101, 99, 100), candle(1, 100, 111, 99, 110)]
        gross = replay(info, candles)
        self.assertAlmostEqual(gross["pct"], 10.0)
        costed = replay(info, candles, costed=True)
        self.assertNotAlmostEqual(costed["pct"], gross["pct"], places=3)
        # a LIMIT win: maker both legs (2.5 bps) against the favourable TP touch (-3.4 bps)
        self.assertAlmostEqual(costed["pct"], 10.01, places=2)
        self.assertAlmostEqual(costed["gross_pct"], 10.0)

    def test_limit_loss_books_deeper_than_gross(self):
        info = self._info("LONG", "LIMIT", 100.0, 110.0, 95.0)
        candles = [candle(0, 100, 101, 99, 100), candle(1, 100, 101, 94, 95)]
        gross = replay(info, candles)
        costed = replay(info, candles, costed=True)
        self.assertAlmostEqual(gross["pct"], -5.0)
        self.assertLess(costed["pct"], gross["pct"])
        self.assertAlmostEqual(costed["pct"], -5.08, places=2)

    def test_cost_model_can_flip_a_marginal_win_to_a_loss(self):
        # a STOP_MARKET ticket whose TP is 3 bps away: the 14.1 bps taker entry slip eats it,
        # so the cost-adjusted result is negative and the folder must book a LOSS, not a WIN.
        info = self._info("LONG", "STOP_MARKET", 100.0, 100.03, 95.0)
        candles = [candle(0, 100, 100.05, 99.9, 100), candle(1, 100, 100.10, 99.9, 100.03)]
        gross = replay(info, candles)
        self.assertEqual(gross["kind"], "WIN")
        res = replay(info, candles, costed=True)
        self.assertEqual(res["kind"], "LOSS")
        self.assertLess(res["pct"], 0)
        self.assertIn("cost-adjusted", res["label_note"])


if __name__ == "__main__":
    unittest.main()
