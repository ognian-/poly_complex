# Theory323 — advisory chart code audit boundary

The new CLI chart uses the managed cache and canonical source verification.
Its advisory V3 chart computation does not invoke the native mathematical
service verifier; `atlas_search_driver_v3.py` is not part of that inherited
native closure. Thus a future edit of V3 code is not rejected by the native
closure merely because current chart tests passed.

`theory323-chart-code-audit.json` separately freezes and verifies the tested
chart/code snapshot at publication. It is a reproducibility audit, not a claim
of runtime immutability or a theorem-promoting chart. The current mathematical
receivers and source-memory backend have their own guards and are not weakened
by this distinction. No result is promoted automatically.

A future current chart wrapper can enforce its own versioned code closure,
without retroactively attributing that behavior to this CLI. The immediate
cache fixes address disk bounds, active-reader leases and canonical input
changes, not all possible future code edits.
