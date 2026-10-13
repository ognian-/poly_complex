# Theory401 checked-service runtime review

The first completed review, `review-v1.json`, consumes root contracts v3. All 210 inherited registry rows remain byte-for-byte equivalent as parsed JSON, and two proposed separately callable services produce a 212-row candidate registry. No public admission was performed.

The actual dispatcher ran 29 cases: four checked instances, 23 exact guard rejections and two schema preflight rejections. Sixteen additional malformed/raw cases were rejected both by preflight and by the direct CLI. Fifteen altered dependency/hash/path controls and two unadmitted-public-service controls also passed. Precision-20 Frobenius and Verschiebung residues match reductions of the independently requested precision-64 output. The perpetuity service returns certified finite-tail error intervals, not samples.

The original calculators needed a narrow response-schema/exit-code adapter. An early adapter attempted to spawn Sage's `sys.executable`, which is not a host path in this environment; the failed run and its frozen inputs are retained. The successful v3 adapter runs the frozen calculator within the existing interpreter, preserves unexpected failures as execution failures, and leaves all mathematics unchanged. A missing-file case explicitly remains an operational failure, not a mathematical guard rejection. The standard service owner supplies the bounded parent timeout.

All active input pins use immutable Theory400 manual and configuration snapshots. The review does not pin live `search-current.json` or `search-manual.md` aliases. Mathematical admission, the learned trajectory lane, and public search integration remain separate root responsibilities.
