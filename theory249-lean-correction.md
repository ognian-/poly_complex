# Theory 249 — append-only correction of the Theory 248 Lean availability note

The sentence in [Theory 248's formalization assessment](theory248-formal.md)
that says no runnable Lean or Lake binary was exposed by the environment is
**incorrect**. It arose from checking only `command -v lean` and
`command -v lake`; both are absent from the default shell `PATH`. The
[repository setup](SETUP.md) specifies `./lean-env.sh`, which locates the
pinned toolchain outside that path and supplies the required environment.

At the Theory 249 baseline, the following checks succeeded:

```text
./lean-env.sh status
  Lean 4.33.0; Lake 5.0.0; project env-lean
  lean=/home/ogi-agent/.local/lean-4.33.0/bin/lean
  lake=/home/ogi-agent/.local/lean-4.33.0/bin/lake
./lean-env.sh build EnvLean.Basic
  Build completed successfully (8706 jobs; cached replay)
./lean-env.sh lake env lean EnvLean/Basic.lean
  exit 0; outputs semiring and commRing
```

This supersedes only the *availability* claim, not Theory 248's honest
authority boundary. Its geometric relative Chow and nonline transfer
constructions were not kernel-checked in Lean, and Python exact receipts
are not Lean proofs. The old note remains in place as frozen historical
evidence; this correction is an append-only successor. A new small finite
kernel is now formalized in
[`Theory248Tangent249.lean`](env-lean/EnvLean/Theory248Tangent249.lean).
Both `./lean-env.sh lake env lean EnvLean/Theory248Tangent249.lean` and
`./lean-env.sh build EnvLean.Theory248Tangent249` pass. The kernel proves
the finite exponent-addition and rank-two coordinate-map identities for
the four selected Theory 248 characters. Its append-only Theory 249 section
also checks the mixed monomial product and socle test used in the new period
obstruction. It does **not** formalize the relative Chow construction,
Hodge locus, Gauss–Manin connection, or geometric nonvanishing.
