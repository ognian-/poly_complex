# Octic paper and portable exact supplement

Read [manuscript-v1.md](manuscript-v1.md), then the
[response to feedback](feedback-response-v1.md). The main result is the exact
integral residual lattice and its rank37 algebraic realization. The separate
[moving companion](../moving/manuscript-v1.md) supplies its own definitions and
proof appendices; it is not required for the main saturation or norm theorem.

Copy this entire `octic` directory anywhere. From the copied directory run:

```sh
python verify_v1.py
python3 validate_adapter_v1.py
python3 period_integrality_v1.py --input requests/changed-rational.json
```

Here `python` denotes a Python interpreter in which `import sage.all` succeeds.
On a standard SageMath distribution, `sage -python` supplies that interpreter.
Some environment wrappers named `sage` already invoke Python and instead accept
`sage verify_v1.py`; inspect the installed wrapper rather than adding `-python`
to such a wrapper. These files themselves use no launcher-specific paths.

Tested with SageMath10.9 and Python3.14. The verifier requires Sage; the
supplied-target checker and its validation use only Python's standard library.
No repository imports, network access, absolute paths, or mutation of certificates
is required. Keep `moving` as a sibling if following the optional companion link.

`verify_v1.py` directly reconstructs the global ideal identities and checks their
supplied lifts, reducedness, saturation and boundary unit. It reconstructs the
geometric determinant, all32768 phases, normalized periods, integral basis
relations, Gram matrices, rank36/rank37 unit duals, literal arithmetic conjugations,
group laws and norm image. A deliberately corrupted polynomial multiplier fails.
The analytic Gamma identities and the topological/Chow arguments are printed in
the manuscript; the finite program does not claim to formalize them.

The new public checker accepts exact rational coefficients in the actual integral
residual basis together with a hyperplane-square coefficient (canonical rational strings, at most
64 characters each; request at most16384 bytes). It returns the least
positive integral multiplier and a cycle recipe for that multiple. A nonintegral
target receives a concrete integral Pham-cycle or projective-plane witness. It
rejects a changed receiver, orientation or missing projective complement. This is
a separately callable checker with `automatic_promotions=0`.

The plane-sector calculation in §9 is independently runnable from its local
producer. Run it in a temporary directory because the historical producer writes
its output beside itself:

```sh
python verify_plane_sectors_v1.py
```

The `supplement` also preserves original producers and serialized results for
provenance. Those archived producers can contain historical repository imports;
they are not the execution entry points above. New verifiers consume their
mathematical data directly. `inherited-pins-v1.json` records source hashes;
`manifest-v1.json` records the new public package. Stored status or hash agreement
alone does not establish a mathematical claim.

The strongest claims are computationally checked mathematics with written,
source-dependent proofs. Neither novelty nor external peer-review acceptance is
certified by this package.
