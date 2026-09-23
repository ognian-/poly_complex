# Theory 246 selective Lean authority

The stable combinatorial kernel in
[EnvLean/Theory246Core.lean](env-lean/EnvLean/Theory246Core.lean)
formalizes addressed word starts crossing a cut:
\(s<b<s+w\) implies membership in a bounded crossing window,
that window has at most \(w-1\) starts, and the union over a finite set
of cuts has cardinality at most
\(\#\mathrm{cuts}\cdot(w-1)\). The union theorem does not assume the
windows are disjoint. It is registered in EnvLean and both
targeted and default lake builds passed. The Lean axiom audit reported
only ordinary Lean/Mathlib propext, Classical.choice, and Quot.sound,
with no sorry, new axiom, or formal shadow.

This formal theorem discharges exactly the **finite boundary-crossing
count** used in the adaptive normality transfer. It does not prove the
prime number theorem, the uniform exceptional-mass hypothesis (U),
digit normality, or the source manuscript's analytic inputs. The
Fermat join/IVHS arguments remain receiver-local mathematics with
exact finite receipts and cited primary geometry, not kernel-checked
Lean theorems. This selective boundary is more informative than a
large formal-shadow file.
