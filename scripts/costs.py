#!/usr/bin/env python3
'''costs.py - the measured cost model (slippage + fees) applied when a ticket is graded.

Deterministic arithmetic only: it converts a candle-replay outcome into the result the
venue would actually have booked. Every constant is measured from real venue fills, never
assumed - the derivation and the calibration residuals are in docs/cost_model.md:

  docs/slippage_report.md           14 tickets matched to exact Aster fills, per-leg bps
  docs/slippage_report_archive.md   65 resolved tickets paired to the realized-PnL ledger

ENTRY SLIPPAGE, adverse bps off the ticket level
  LIMIT                       0.0   8/8 fills landed on the limit price exactly
  STOP / STOP_MARKET        +14.1   mean of 6 (range +7.0 .. +39.2): spread plus first tick
  MARKET                    +14.1   taker entry, same measured class as STOP_MARKET
EXIT SLIPPAGE, signed drag (positive = adverse, negative = favourable)
  SL exit                    +3.3   mean of 11 stop fills (range -13.9 .. +22.4)
  TP exit                    -3.4   mean of 3; the level is touched, never crossed
  OPEN (marked to close)      0.0   a mark is not a fill
FEES, per leg
  maker leg                  1.25 bps   observed 0.05348580 USDT / 427.89 USDT
  taker leg                  4.00 bps   observed 0.16757888 USDT / 418.95 USDT
  LIMIT entries and TP exits are maker legs; STOP / STOP_MARKET / MARKET entries and
  SL exits are taker legs.

Slippage is applied to a simulated fill only when that fill happened at the ticket's own
level: a fill that already gapped (the replay fills a gap at the candle open, never better
than the level) is left alone, so the gap is not charged twice. MARKET entries have no
level and always carry the taker-entry slip.

Re-measure the constants on a new venue sample before trusting them; never invent a number.
'''

MAKER_FEE_BPS = 1.25
TAKER_FEE_BPS = 4.0

# Entry slippage, adverse bps of the entry level.
ENTRY_SLIP_BPS = {'LIMIT': 0.0, 'STOP': 14.1, 'STOP_MARKET': 14.1, 'MARKET': 14.1}
# Exit slippage, signed drag: > 0 adverse, < 0 favourable.
# CLOSE is the discretionary market exit of exit_now.py: it has no ticket level, so it is
# charged the measured taker-exit drag unconditionally.
EXIT_SLIP_BPS = {'LOSS': 3.3, 'WIN': -3.4, 'OPEN': 0.0, 'CLOSE': 3.3}

TAKER_ENTRY_TYPES = ('STOP', 'STOP_MARKET', 'MARKET')
TAKER_EXIT_KINDS = ('LOSS', 'OPEN', 'CLOSE')   # SL, a mark and a market close are taker legs


def _sign(side):
    return 1.0 if side == 'LONG' else -1.0


def entry_slip_bps(info, fill_px):
    """Entry slippage that applies to this simulated fill, in adverse bps."""
    bps = ENTRY_SLIP_BPS.get(info['etype'], 0.0)
    if bps <= 0.0:
        return 0.0
    level = info.get('price')
    if info['etype'] != 'MARKET' and level is not None:
        # A gapped fill (the replay fills a gap at the open) already carries its slippage.
        if abs(fill_px - level) > abs(level) * 1e-12:
            return 0.0
    return bps


def exit_slip_bps(exit_px, level, kind):
    """Exit slippage that applies to this simulated exit, signed (positive = adverse)."""
    drag = EXIT_SLIP_BPS.get(kind, 0.0)
    if kind == 'CLOSE':
        return drag   # a discretionary market exit has no level by construction
    if drag == 0.0 or level is None:
        return 0.0
    if abs(exit_px - level) > abs(level) * 1e-12:
        return 0.0   # gapped exit: the gap is the slippage
    return drag


def entry_fill(info, fill_px):
    """Entry price the venue would have filled: the simulated fill, slipped adversely."""
    bps = entry_slip_bps(info, fill_px)
    return fill_px * (1.0 + _sign(info['side']) * bps / 10000.0)


def exit_fill(info, exit_px, level, kind):
    """Exit price the venue would have filled, slipped in the direction of `drag`."""
    drag = exit_slip_bps(exit_px, level, kind)
    return exit_px * (1.0 - _sign(info['side']) * drag / 10000.0)


def fee_bps(info, kind):
    """Round-trip fee in bps: one maker/taker charge per leg."""
    entry = TAKER_FEE_BPS if info['etype'] in TAKER_ENTRY_TYPES else MAKER_FEE_BPS
    exit_leg = TAKER_FEE_BPS if kind in TAKER_EXIT_KINDS else MAKER_FEE_BPS
    return entry + exit_leg


def apply(info, fill_px, exit_px, kind, level=None):
    """Cost-adjust one simulated fill -> exit.

    `fill_px` / `exit_px` are the gross simulated prices from the fill model, `level` the
    ticket level the exit resolved at (tp, sl, or None for a mark). Returns a dict with the
    net result, the net prices and the per-leg cost breakdown.
    """
    up = info['side'] == 'LONG'
    sign = _sign(info['side'])
    gross = sign * (exit_px - fill_px) / fill_px * 100.0
    in_bps = entry_slip_bps(info, fill_px)
    out_bps = exit_slip_bps(exit_px, level, kind) if exit_px is not None else 0.0
    e_fill = entry_fill(info, fill_px)
    x_fill = exit_fill(info, exit_px, level, kind) if exit_px is not None else None
    fee = fee_bps(info, kind)
    if x_fill is None:
        net = None
    else:
        net = sign * (x_fill - e_fill) / e_fill * 100.0 - fee / 100.0
    return {
        'gross_pct': gross,
        'net_pct': net,
        'entry_fill': e_fill,
        'exit_fill': x_fill,
        'entry_slip_bps': in_bps,
        'exit_slip_bps': out_bps,
        'fee_bps': fee,
        'cost_pct': None if net is None else net - gross,
    }
