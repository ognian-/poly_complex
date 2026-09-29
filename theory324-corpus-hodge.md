# Theory324 conditioned Hodge source packet

Baseline `2788d9a7daa350fe35cee007c260806c3a6a4238`; automatic promotions=0.
Role `/root/t324_blind_geometry` was the fresh blind geometry sentinel,
then explicitly reused after the complete blind halo froze at SHA256
`45a6361cd862e7c69bd5304fdf7c5a7789d7962d4c2ca5cf564c244ba03acf56`.
This is staged conditioning, not a second independent reader. The two
inherited historical primary sources were the complete screening bound.
The mirror was read-only; no download, extraction or modification occurred.

## Asakura: nearby divisor quotient and logarithmic normal function

Read `../poly-assist/sources/arxiv/1402.0074v2/source/main.tex`, SHA256
`eeb7e95f6cdaa0230c909eab867eb89027e01a94a67bf7652cd6277412c8be4a`:
lines140-215 (definitions and theorem), 338-674 (verticalization, boundary,
admissible extension and real logarithm), 675-771 (the actual Kummer family).
Archive SHA256 `9108f11a99e615ce45f09c6d1f0d96f56cb079b51afbcf673578682d4f66274e`.
The official version page was checked on 2026-09-29 and identifies v2 as
the February 12, 2014 revision. [Asakura, 1402.0074v2](https://arxiv.org/abs/1402.0074v2)

The source requires a smooth projective family of elliptic surfaces with
section and a split I_n fibre specializing to I_m, m>n. Its receiver is
first the quotient by fibre/section classes NF. Passing to all divisor
regulators requires NF_Q=NS_Q. It identifies this Kummer fibration's
singular fibres and NF rank19 away from a=-1, rank20 there. It gives the
rank19/rank20 non-CM/CM distinction for NS. The displayed “iff non-CM”
sentence must be restricted to a!=-1: at -1 both NF and NS have rank20.

The new receiver-local adaptation identifies precisely the specializations
of the two nearby nonidentity I2 components, checks the actual section
attachment, and proves beta orthogonal to the specialized rank19 space.
This avoids confusing that space with the full central NS. Divisor-unit
verticalization changes the nearby divisor part but not this residual.
The main theorem is not treated as a certificate at an arbitrary parameter.

Step3's bounded-remainder real logarithmic expansion is source-scoped.
We explicitly project its flat residue to the varying real Hodge (1,1)
space rather than declare that flat beta remains (1,1). The independently
derived identity `c=1+|beta.Omega|^2/(2 Omega.barOmega)>=1` uses the K3
positive Hodge plane and beta-square -4. It removes the previously missing
positive coefficient lower bound, but neither supplies a numerical bound
for the remainder nor an effective neighborhood. General-parameter
nonvanishing and this qualitative local expansion still do not certify a=3.

Source-reading caveats retained: the fibre CH^2 notation in Lemma km3 is
interpreted through its preceding CH^1 normalization sequence; the signs
of negative-definite determinants depend on dimension, though their
nonvanishing is the property used. No fresh proof of admissibility is
claimed.

## KLM: quotient normalization and product transport

Read `../poly-assist/sources/arxiv/math-0409116v1/source/AJKLM.tex`, SHA256
`b1abf974da5472e55c0b83549280e93d03730b4e1c31c03e1e771ee74cc8634e`:
lines790-847 (n=1 formula and branch sign) and 1040-1155 (currents,
complex map, product and real-regulator compatibility). Archive SHA256
`00e2648e24e7752d4d15ea8db7e49895f56c3c0c9b24e054b76ceafb2a41cbd6`.
The official version page was checked on 2026-09-29 and identifies v1 as
September 7, 2004. [Kerr–Lewis–Müller-Stach, math/0409116v1](https://arxiv.org/abs/math/0409116v1)

The n=1 formula uses the chosen logarithm cut, a bounding membrane and
matching Tate normalization. A change of membrane adds a period. A raw
complex value therefore is not a rational-period-quotient certificate.
The complex-level construction and products justify regulator transport
along genuine properly defined cycle operations; they do not establish
nonvanishing of a previously unknown source class.

The local addition is the full marked retraction family `(k,k-1)`, its
specialization square and preservation of the exact ordinary-cycle-times-
unit quotient. Plane-swap equivariance is with a sign action on the source;
it forces the unique rational row `(1/2,-1/2)`. No integral equivariant
retraction in that middle-factor class exists, while marked integral
retractions do exist. This distinction is a direct lattice/Chow argument,
not a claim imported from KLM.

## Frozen question → probe → feedback

Question: does the literal K3 boundary survive the actual nearby divisor
quotient, and which product retractions preserve that information?
Proposal: compute specialized generators and project, then retain marking
and symmetry as distinct types. Probe: all generator pairings are zero,
beta-square is -4, c(a)>=1, and all middle retractions have row `(k,k-1)`.
Feedback: the exact residue and coefficient debts shrink; effective
remainder/radius, fixed-parameter regulator and old-receiver adapters remain.

Cheapest falsifiers are an omitted E_new specialization component, wrong
section attachment, substitution of central NS, loss of the non-CM guard,
a branch/Tate mismatch, unverified numerical analytic bounds, and trivial
rather than sign action in the symmetry square. No standing hard gate is
discharged; source authority and receiver-local derivations stay separate.
