# Theory285 compression — runtime reproduction addendum

Append-only clarification after independent review; frozen designs, code,
results and their pins are unchanged. `automatic_promotions=0`.

The typed receipt was generated using **CPython3.11.15**, conda-forge build
`main, Aug11 2026,10:26:29`, GCC14.4.0, via the repository's documented glibc
wrapper. System CPython3.14.6 was used only for the16 pure-Python unit tests
and does not reproduce the native engine's bytecode-dependent contract hash.

Exact reproduction command:

```bash
PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly \
  /home/ogi-agent/.local/bin/glibc-local-run \
  /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python \
  /home/ogi-agent/github/poly_complex/apoly/theory285_compression_typed.py
```

The wrapper changes the working directory to `/`; the absolute paths matter.
The interpreter binary SHA256 is
`65ed06b354e71d62b59f9a33966b786aede1fa6e2f3a5b970dc259c1bbdbe766`;
wrapper SHA256 is
`782a9843378b60137d92aae021703af3d0fdeaf41aa2d4be8ee0c18c58f37f04`.

The inherited `theory261_search._callable_id` incorporates `co_code` and other
Python code-object data in the engine contract digest. Therefore identical
mathematical source pins do not promise an identical engine digest across
Python versions. A3.14 rejection of the3.11-pinned engine is a fail-closed
runtime mismatch, not evidence that the ASTs or source bytes changed. This
packet claims reproduction under the frozen runtime, not runtime portability.

The author reran the complete typed computation under the original runtime
after the report: all native source pins matched, the engine digest remained
`86f7d953643456a6bc42efcdfd8afbbfa3b953aff24478552ad909793ed3fe73`,
and the entire parsed result equaled `theory285-compression-typed-result.json`.
Independent review remains separate. A portable source/AST digest would be
a future versioned engine change, not a retroactive alteration of this result.
