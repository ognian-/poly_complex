# Theory290 — exact degree-two filtered extension service

The new supplied-table service builds H⊕J⊕N with I=J⊕N, I²=N and I³=0
only after checking ALL associativity shapes. It keeps the first cocycle f,
ideal product mu, both action corrections lambda/rho and the second cocycle
g separate. Checking g alone misses genuine mixed-shape obstructions.

`apoly/theory290_search.py::check_filtered_extension` is pure and bounded:
H,J,N each have dimension 1–4 over Q; reduced literal rational pairs obey
|numerator|≤128 and denominator≤32. It reuses the full Theory289 first-order
checker, checks the second bimodule and unit laws, requires mu to span N,
then evaluates every full basis associator and both regular-action variances.
An invalid table returns its first exact associator without creating an
implicit quotient. Unit evaluation independently checks the regular witness.

`solve_second_cocycle` first checks EVERY mixed triple. If any fails, g
cannot repair it. Otherwise it solves the finite normalized linear system
delta(g)=rho(f,-)-lambda(-,f), returning a primal solution or an exact dual
inconsistency certificate. It does not guess action corrections. Any solved
coefficients outside the literal input budget remain a nonexecutable partial.

The full input, including source scope, enters its digest. The finite-Q
native-E1 binding is rejected by the reconstructed Q2 field separator.
Changing the label to selected-laws does not provide a mathematical map:
every successful result explicitly states `native_adapter=false`.

## Checked constructions, obstruction and feedback

`theory290-search.json` contains exact receipts for two positive selected-law
receivers (Q[t]/t^6 with I=(t²), and noncentral UT3(Q)), a mixed-action
obstruction that g cannot repair, a first cocycle with a dual-certified
second-order obstruction, and a malformed second cocycle repaired by solving
the actual linear equations. The independently derived tables are compared
entrywise in the tests.

The inherited first-order algebra-splitting status is retained separately.
Second-order algebra splitting, module splitting and gauge-equivalence
classification are not computed by the new second-cocycle solver.

The frozen question/proposal/probe/repair record starts by deleting only
lambda/rho from the fixed polynomial receiver. The exact mixed associator
rejects that proposal. Repair restores separately supplied direct-product
corrections; no source binding or native authority changes. Direct associator
checking and regular representation are deterministic equal-table checks,
not learned ranking or a generic performance claim.

## Reproducible entry points

    python3 apoly/test_theory290_solid.py -v
    python3 apoly/theory290_search.py check < search-examples/t290-order2-polynomial.json
    python3 apoly/theory290_search.py check < search-examples/t290-order2-triangular.json
    python3 apoly/theory290_search.py solve < search-examples/t290-order2-obstructed.json
    python3 apoly/theory290_solid.py

These stdlib-only script entry points work without importing the repository's
SymPy-dependent package initializer. Package-mode unittest under the system
Python fails because that initializer needs SymPy; this is not a checker
dependency. Fourteen direct-script tests pass. Current search defaults and
authoritative service registries are unchanged; root owns any integration.

## Native boundary

`theory290-solid.md` gives a real native A/I³ presentation and a right-L-linear
regular representation. Those infinite-Q receivers are not inputs to this
finite checker. Actual I²/I³ nonvanishing, higher Tor and completed/solid
transport remain separate mathematical obligations. automatic_promotions=0.
