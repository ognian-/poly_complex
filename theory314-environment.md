# Theory314 execution environment

SETUP.md identifies the intended Sage/Python and Lean toolchains, but its
example miniforge path is not present on this host. System Python3.14 can
run the metadata-only predecessor queries but has no SymPy. The first
combined presearch invocation completed and froze all eight source-query
results, then failed importing the native constructor chain for that reason.
Those successful queries are not rerun as a trust ritual.

The installed exact Python environment is invoked with absolute paths:

```sh
/home/ogi-agent/.local/bin/glibc-local-run \
  /home/ogi-agent/.local/sage-10.9/bin/python \
  /home/ogi-agent/github/poly_complex/apoly/theory314_presearch.py prospective
```

The wrapper enters a compatibility mount namespace and starts at `/`;
relative script paths are not valid there. Its Sage CLI does not accept
`-python`. Child processes already inside the wrapper must use
`sys.executable` rather than nesting the wrapper. Lean is supplied by
`./lean-env.sh`; its scope will be reported separately from Python evidence.

No old evidence, environment dependencies or installed packages were changed.
