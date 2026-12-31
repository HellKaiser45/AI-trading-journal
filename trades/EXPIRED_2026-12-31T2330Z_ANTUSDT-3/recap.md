# Recap — PENDING_2026-12-31T2330Z_ANTUSDT-3

No fill, no tested forecast, no R. Rung 3 failed three independent ways: 5x on a 3x-max symbol; STOCK subtype with the whole ticket life inside the Jan 1–3 cash closure; and — the one that would have mattered even on a legal symbol — SL 132.4 at 2.50% from entry 135.8, inside triggerProtect 3% at fill and only 0.91 ATR4h. The bracket could not have armed.

This is the record's recurring tight-stop signature in its purest form: the deepest ladder rung got the tightest stop, exactly backwards. The exhaustion-ladder logic says the deepest rung is the highest-conviction fill and should carry the SAME invalidation stop as the others — here all rungs shared SL 132.4, but from 135.8 that shared stop is 0.91 ATR4h of noise, while from 141.8 it is 2.4 ATR4h. A shared invalidation level does not mean a shared stop distance; the deepest rung needs the invalidation level itself to be farther away, or the rung should not exist. The 136.88/135.26/133 shelf was Dec 16–23 structure already tested twice — a third test is where shelves break, not where they hold.

Lesson: when a ladder shares one SL, check each rung's stop distance in ATR and against triggerProtect separately. The rung that fails is dropped, not tightened.
