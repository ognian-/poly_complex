# Actual octic: ambient primitivity and arithmetic descent

This advisory packet strengthens the Theory436 rank-eight orbit theorem in
two directions. Root adjudication remains the authority boundary.

The [proof](ambient-pham-and-descent-proof-v1.md) constructs eight actual
integral Pham cycles with pairing matrix (I_8) against the eight orbit
generators. Consequently (L_S=(L_S\otimes\mathbf Q)\cap H^4(X,\mathbf Z)).
This is ambient Betti primitivity of this rank-eight lattice; it does not
identify the full integral Hodge lattice or saturate the rank-36 Aoki lattice.

The same proof computes arithmetic conjugation of the actual surface
equations and the resulting integral Galois module. The fixed lattice over
\(\mathbf Q\) has basis (b_{010}+b_{011}, b_{100}+b_{101}), and its
generators are represented by explicit rational cycles defined over
\(\mathbf Q\), obtained by half of a field trace. The trace image has index
four. This is an index for the stated trace operation, not an obstruction to
all possible integral Chow descent. Coefficient Galois on normalized residue
summands is kept distinct from arithmetic conjugation of cycle equations.

The separator (b_{000}/2) has even integral square and integral pairings
with all of (L_A), but its pairing with one actual Pham cycle is (1/2).
Thus these necessary tests against the explicit algebraic lattice do not
decide ambient integrality.

Run the separately callable checker from the repository root:

```sh
bash campaign-code/theory361/run-python.sh campaign-code/theory437/octic/pham_descent_checker_v1.py --input campaign-code/theory437/octic/requests/changed-valid.json
```

The [service contract](service-contract-v1.json) specifies exact fields,
bounds and theorem dependencies. [Validation](validation-v1.json) records
three accepted requests (including a valid nonintegral class input) and
seven hostile rejections. The [period probe](pham-probe-v1.json) verifies
all 64 entries of the unit pairing via both the unsimplified cyclotomic
formula and its short Fourier form, plus six exact plane-normalization
controls. The symbolic derivation, rather than a finite test alone,
establishes the normalization and the general plane formula.

[Source-to-execution](source-to-execution-v1.json) and
[coverage](effort-and-coverage-v1.json) record six substantive bounded units,
four with actual source-to-adapter implementation. Source pins include
read-only mirror excerpts with their version boundary stated. The initial
question and prospective current-atlas search are frozen before the new
mechanism was derived. [Candidate records](candidate-records-v1.json) are
advisory; native ports and automatic promotions remain zero.

Independent review by the Theory437 mathematical reviewer confirmed the
actual integral normalization, the unit pairing and the subgroup trace
indices. The review's clarification concerning the simplex boundary and
the use of a chosen reduced representative was applied before this freeze.
The executable checks finite arithmetic conditional on this written
geometric theorem; it does not itself prove the analytic comparison.

Remaining questions include integral Chow descent beyond the explicit
trace image, saturation of (L_A), arbitrary external class marking, and
the full integral Hodge lattice. No old evidence or authoritative atlas,
grammar or ledger was changed in this packet.
