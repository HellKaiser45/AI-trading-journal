#!/usr/bin/env python3
"""Tests for the grading engine (scripts/resolve_expired.py) and ticket validation."""
import datetime
import os
import sys
import tempfile
import unittest

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(REPO_ROOT, "scripts"))

from journal import TomlError, validate_trade  # noqa: E402
from resolve_expired import replay, write_review  # noqa: E402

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


if __name__ == "__main__":
    unittest.main()
