# Independent skeptical package review: Theory442

The reviewed frozen K3, octic and moving packages pass this bounded independent
review. I found no decisive mathematical error in the central proof chains or
the new Frobenius corollary. All seven documented verification entry points
passed after physical relocation, and 25 additional reviewer-authored requests
passed with the expected acceptance, nonintegrality or guard rejection. This is
an internal mathematical and reproduction review, not external peer review,
novelty certification, or formal verification. `automatic_promotions = 0`.

The campaign baseline supplied to this reviewer is
`abfb7bb139f7a5cc0d6dd82949624748112bde51`. Exact reviewed bytes are listed in
[relocation-v1.json](relocation-v1.json); the machine-readable decision and
additional input pins are in [independent-review-v1.json](independent-review-v1.json).
Only `campaign-code/theory442/review/` was edited by this reviewer. The author
packages were copied to temporary directories outside the repository. K3 was
also copied to a physically separate parent containing only the K3 package.

The K3 proof retains the actual integral extension rather than inferring a
carrier from an abstract discriminant. The index-three calculation, unipotent
fixed line, irreducibility by the valuation at a=0, and explicit cohomological
quotient lattice are compatible. Lemma 3.2 correctly uses the persistent
rank-four local system and then restricts at Picard jumps. Lemma 4.1 supplies
the missing product-cover field argument; its geometric integrality and degree
36 give linear disjointness, while the six distinct pairings give the desired
fixed field. Lemma 5.1 gives a valid lisse-specialization obstruction without
requiring a generic coordinate isomorphism to extend to a chosen fibre.

The root's Frobenius derivation and its incorporation into manuscript §5 are
coherent. At a=2 the nonintegral rational j-invariant excludes CM, so the
characteristic-zero transcendental summand has rank four and Frobenius trace
zero at five. The rational correspondence transports this trace to the twist.
The equation lambda^6=-9 has a Q5 root congruent to 1 by Hensel's lemma, so the
same trace applies to the specified untwisted model. The counts 96 and 56 give
H2 traces 70 and 30 and divisor character values 14 and 6. This concerns the
specialized characteristic-zero divisor subspaces. It does not compute the
full divisor Galois module or identify all divisors of the reduction.

I independently opened the primary passages of
[Hoshi–Miyake, Example 5.3](https://arxiv.org/pdf/0804.4875v2),
[Cardona–Quer, equation (12)](https://arxiv.org/pdf/math/0203165v1), and
[Braun–Fortin–Lopez Garcia–Villaflor, §§3.4 and 5](https://arxiv.org/html/2401.00470v2).
The revised descriptions agree with them: the first supplies the exact
six-pairing resolvent, the second the genus-two quotient moduli, and the third
the sextic precedent and period-plus-plane integrality method. The revisions
correctly distinguish these precedents from the particular marked K3 theorem
and the specific integral octic sector. No exhaustive literature search was
performed by this reviewer and no priority conclusion follows.

The octic proof makes the essential geometric-to-finite transition explicit.
The global ideal identities, torus saturation and generic boundary lengths
support the Chow relation; matching degrees alone is not used to discard the
boundary. The interleaved determinant and complete-intersection normalization
agree with the geometric intersection control. The pole-three reduction has
the factor (A-1)(A-2)/2, and the simplex/Gamma calculation retains orientation,
the signed-coordinate phase and (2 pi i)^2. It is a written analytic argument,
not a normalization inferred from the desired lattice. Integral topological
unit duals then prove rank-eight and rank-36 saturation. The degree-one plane
genuinely supplies the missing projective coordinate for rank 37. The actual
scheme conjugations justify the arithmetic action; the norm quotient is not
identified with the image of all integral Chow classes over Q.

The moving note now supplies the parameter functions, root rigidification,
degree-six elliptic map and homogeneous graph equations. Its written
dependencies distinguish the regular local Hodge calculation from a finite-jet
match, prove the cylinder multiplier, remove the two explicit ambient cones,
and calibrate the graph contraction by the degree-two CM trace. The resulting
coordinates (-8,8,0,16) agree with -8v1+8v2 and the second translated class.
The 288-coordinate central witnesses test full classes rather than merely
their rational projections. The sharp central denominator eight and moving
upper bound 128 remain different assertions. The finite verifier does not by
itself prove analytic continuation, flatness or the underlying topological
comparison; the corresponding written arguments remain essential inputs.

Documented commands were run through a Sage-enabled Python for the Sage
programs, and the host Python for standard-library programs. The unavailable
suggested conda path and this installation's unsupported `sage -python`
option were detected before testing. Actual runtimes were SageMath 10.9 with
Python 3.12.13, and host Python 3.14.7. The final guides state the interpreter
requirement rather than requiring a repository launcher. Exact commands,
working directories, exit codes and output hashes are in the seven `*.run.json`
receipts; full stdout/stderr are adjacent.

| Relocated entry point | Result |
|---|---|
| K3 `reproduce_v1.py` | PASS; universal identities, hostile signs and counts 56/96/96 |
| K3 `validate_prior_art_v1.py` | PASS; 19 supplied cases |
| K3 `polarization_theta_adapter_v1.py` | PASS; finite polarization/theta representation |
| Octic `verify_v1.py` | PASS; global ideals, normalized periods, unit duals, arithmetic norm |
| Octic `verify_plane_sectors_v1.py` | PASS; independent regeneration agrees semantically |
| Octic `validate_adapter_v1.py` | PASS; 15 supplied cases |
| Moving `verify_v1.py` | PASS; map, stabilizer, phase collection and central witnesses |

The [additional request harness](independent_requests_v1.py) imports no author
module. It invokes the copied public checkers in isolated Python mode. Four
new K3 parameters include a=-7/3, 1/3, -5/4 and 13/8, with independently
constructed sextic coefficients and marks. Hostiles alter a valid torsion
point to its opposite, a resolvent coefficient, the CQ branch, the domain,
required fields and numeric types; a 4500-digit JSON integer is also rejected.
The five octic targets include signed integral coefficients, denominators
2/3/5/7/11, a residual third, the zero class and 2h²/3. The last has integral
affine periods but a fractional plane period. For every accepted target the
returned cycle recipe is independently recombined using the orbit-to-basis
matrix and its ambient degree correction. Additional hostiles remove or
change the complement, orientation, receiver or coefficient contract. All 25
results are in [independent-requests-v1/summary.json](independent-requests-v1/summary.json).
They are dependent tests of two checker families, not 25 independent mathematical discoveries.

The early review found stale section references, a degree-eight/degree-sixteen
description error, and archival moving scripts described as standalone
execution tools. The author corrected the text and public entry-point
boundary before the reviewed freeze. Some historical producer files still
contain repository paths and are explicitly archived provenance; they are not
portable execution entry points. All advertised entry points and their executed
local dependencies ran without repository module imports. The remaining README
phrase grouping Sage 10.9 and Python 3.14 can be made more precise by naming
the separate Sage and host interpreters; this is nonblocking documentation.

No correction is required by the tested mathematics. Optional successor
research remains the exact general Tate-form geometric application, explicit
K3 coordinate isomorphisms and full divisor descent, conceptual structure of
the full rank-36 norm module, mixed integral gluing, optimal moving denominators
and moving integral Chow realization. These are not conditions silently
added to the present proofs. The two service proposals preserve their
separately-callable, non-native authority boundary. I read the new publisher's
root-admission and inherited-contract checks, but did not perform an independent
publisher execution audit; this review must not be used as such an audit.
