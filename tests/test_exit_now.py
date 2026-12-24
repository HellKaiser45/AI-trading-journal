#!/usr/bin/env python3
"""Tests for the stage-0 discretionary exit (scripts/exit_now.py)."""
import datetime
import os
import subprocess
import sys
import tempfile
import unittest

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(REPO_ROOT, "scripts")
sys.path.insert(0, SCRIPTS)

T0 = datetime.datetime(2026, 1, 1, 0, 0, tzinfo=datetime.timezone.utc)
NOW = "2026-01-01T02:00:00Z"


def candle(i, o, h, l, c):
    t = T0 + datetime.timedelta(hours=i)
    return "%s,%s,%s,%s,%s" % (t.strftime("%Y-%m-%dT%H:%M:%SZ"), o, h, l, c)


def toml(side="LONG", etype="LIMIT", price=100.0, tp=110.0, sl=95.0):
    return ('symbol = "BTCUSDT"\nside = "%s"\n\n[entry]\ntype = "%s"\ninterval = "1h"\n'
            'chart_interval = "1h"\nprice = %s\n\n[exit]\ntp = %s\nsl = %s\n\n'
            '[schedule]\nplace_at = 2026-01-01T00:00:00Z\n'
            % (side, etype, price, tp, sl))


class ExitNowTests(unittest.TestCase):
    def run_exit(self, root, args):
        return subprocess.run(
            [sys.executable, os.path.join(SCRIPTS, "exit_now.py"), "--root", root] + args,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)

    def make(self, name, t, candles):
        d = tempfile.mkdtemp()
        trades = os.path.join(d, "trades")
        os.makedirs(trades)
        folder = os.path.join(trades, name)
        os.makedirs(folder)
        with open(os.path.join(folder, "trade.toml"), "w", encoding="utf-8") as fh:
            fh.write(t)
        with open(os.path.join(folder, "outcome_candles.csv"), "w", encoding="utf-8") as fh:
            fh.write("time,open,high,low,close\n" + "\n".join(candles) + "\n")
        return d, trades, folder

    # --- a resting order that never filled is pulled, carrying no %
    def test_untouched_pending_limit_becomes_expired(self):
        d, trades, _ = self.make(
            "PENDING_2026-01-01T0000Z_BTCUSDT",
            toml(price=96.0, tp=110.0, sl=90.0),
            [candle(0, 100, 101, 99, 100), candle(1, 100, 101, 98, 99)])
        r = self.run_exit(d, ["PENDING_2026-01-01T0000Z_BTCUSDT",
                              "--note", "structure gone", "--now", NOW])
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        self.assertEqual(sorted(os.listdir(trades)), ["EXPIRED_2026-01-01T0000Z_BTCUSDT"])
        with open(os.path.join(trades, "EXPIRED_2026-01-01T0000Z_BTCUSDT", "review.md"),
                  encoding="utf-8") as fh:
            text = fh.read()
        self.assertIn("structure gone", text)
        self.assertIn("never touched", text)
        # a pulled order carries no %: the folder name stays bare EXPIRED
        self.assertNotIn("+", os.listdir(trades)[0])

    # --- an open position is closed at market, cost-adjusted
    def test_open_position_closes_at_market_cost_adjusted(self):
        d, trades, _ = self.make(
            "OPEN_2026-01-01T0000Z_BTCUSDT", toml(),
            [candle(0, 100, 101, 99, 100), candle(1, 101, 104, 100, 103)])
        r = self.run_exit(d, ["OPEN_2026-01-01T0000Z_BTCUSDT",
                              "--note", "momentum flipped", "--now", NOW])
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        name = os.listdir(trades)[0]
        self.assertTrue(name.startswith("EXPIRED+2.9"), name)
        folder = os.path.join(trades, name)
        with open(os.path.join(folder, "review.md"), encoding="utf-8") as fh:
            text = fh.read()
        self.assertIn("momentum flipped", text)
        self.assertIn("booked +2.91%", text)
        self.assertIn("Exit: EXPIRED_PCT at 103.0", text)
        # the taker exit leg is charged: 5.25 bps fee + 3.3 bps exit slip against +3.00% gross
        self.assertIn("exit slip +3.3 bps", text)
        with open(os.path.join(folder, "trade.toml"), encoding="utf-8") as fh:
            self.assertIn("fill_price = 100.0", fh.read())

    # --- a short closed at market is signed the other way
    def test_short_closed_at_market_is_a_loss(self):
        d, trades, _ = self.make(
            "OPEN_2026-01-01T0000Z_BTCUSDT",
            toml(side="SHORT", price=100.0, tp=90.0, sl=105.0),
            [candle(0, 100, 101, 99, 100), candle(1, 100, 103, 99, 102)])
        r = self.run_exit(d, ["OPEN_2026-01-01T0000Z_BTCUSDT",
                              "--note", "short premise gone", "--now", NOW])
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        name = os.listdir(trades)[0]
        self.assertTrue(name.startswith("EXPIRED-2.0"), name)

    # --- the bracket owns a folder whose TP/SL already printed
    def test_resolved_bracket_is_refused(self):
        d, trades, _ = self.make(
            "OPEN_2026-01-01T0000Z_BTCUSDT", toml(),
            [candle(0, 100, 101, 99, 100), candle(1, 101, 111, 100, 110)])
        r = self.run_exit(d, ["OPEN_2026-01-01T0000Z_BTCUSDT",
                              "--note", "x", "--now", NOW])
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("resolve_expired.py", r.stderr)
        self.assertEqual(sorted(os.listdir(trades)), ["OPEN_2026-01-01T0000Z_BTCUSDT"])

    # --- a PENDING folder whose entry has printed is FILLED first, not exited blind
    def test_filled_pending_is_refused_until_marked_open(self):
        d, trades, _ = self.make(
            "PENDING_2026-01-01T0000Z_BTCUSDT", toml(),
            [candle(0, 100, 101, 99, 100), candle(1, 101, 104, 100, 103)])
        r = self.run_exit(d, ["PENDING_2026-01-01T0000Z_BTCUSDT",
                              "--note", "x", "--now", NOW])
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("OPEN", r.stderr)

    # --- the reason is required: no silent exits
    def test_note_is_required(self):
        d, trades, _ = self.make(
            "OPEN_2026-01-01T0000Z_BTCUSDT", toml(),
            [candle(0, 100, 101, 99, 100), candle(1, 101, 104, 100, 103)])
        r = self.run_exit(d, ["OPEN_2026-01-01T0000Z_BTCUSDT", "--now", NOW])
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("--note", r.stderr)

    # --- set_status.py still refuses a result status without the grading scripts
    def test_set_status_refuses_expired_pct_directly(self):
        d, trades, _ = self.make(
            "OPEN_2026-01-01T0000Z_BTCUSDT", toml(),
            [candle(0, 100, 101, 99, 100), candle(1, 101, 104, 100, 103)])
        r = subprocess.run(
            [sys.executable, os.path.join(SCRIPTS, "set_status.py"), "--root", d,
             "OPEN_2026-01-01T0000Z_BTCUSDT", "EXPIRED+3.00%"],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("exit_now.py", r.stderr)


if __name__ == "__main__":
    unittest.main()
