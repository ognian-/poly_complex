# Theory307 — independent review of the full-rank integral norm lane

Review scope: `theory307-integral.md/json`, `apoly/theory307_integral.py`,
and `apoly/test_theory307_integral.py`, including the inherited quadratic
and native-action conventions needed for the new proof. No corpus source
was read. No integral source file, atlas, grammar, or commit was changed by
this reviewer. The finite computations are advisory evidence subject to
main-agent receiver-local adjudication; `automatic_promotions=0`.

## Mathematical verdict

The rank-48 rational projection proves the advertised lower bound over ALL
175 lattice correction coordinates. The binary integrality code gives
matching witnesses for every one of its 2^44 words, with a direct injectivity
argument on cosets. The noncode-tail strict inequality and even-norm gap are
valid. The signed 144-class correction is necessary and correct, and its
actual native orbit sets and full quotient/radical addresses were independently
reconstructed. These are substantive exact results, not a large finite search
being extrapolated to all words.

One critical generic enumerator API defect was found: an approximate supplied
LDL factor could pass a coerced equality test and produce a false exhaustive
negative certificate. This did NOT affect the pinned native result, whose
LDL computation was exact. The defect, fix, and post-fix validation are
recorded below; the hostile must remain in the recovery record.

## 1. Rank-48 positive-semidefinite certificate

Let Q be the pinned positive definite integral rank-175 Gram, E the stated
tail coordinate inclusion, and R=16Q^(-1)E. The checked identities QR=16E
and E^tR=I imply

    P=RE^t, P^2=P, QP=P^tQ=16EE^t,
    Q-16EE^t=(I-P)^tQ(I-P).

Since Q is positive definite, the latter matrix is positive semidefinite,
with rank 127. This is an exact factorization, not a claim inferred from
floating eigenvalues. Expanding the factorization yields

    x^tQx >= 16 ||E^t x||^2.

For x=v/2+z with integral v,z, each odd coordinate of E^tv forces absolute
tail coordinate at least 1/2, and each even coordinate contributes at least
zero. Hence the lower bound 4 wt(E^tv mod 2) is uniform over every z in
Z^175. It does not suppress off-frame corrections. Equality in the first
bound requires x=Px, because the residual Q-norm must vanish. The sharpness
witness Re_j has tail e_j and norm 16, so replacing 16 by 17 is indeed false.

The shipped tests independently check positive definiteness of the actual
Q and the projection identity. The producer also constructs exact positive
rational LDL pivots and checks the full identity. A rational orthogonal
splitting is all that follows: half-integral frame columns rule out silently
calling this an integral orthogonal direct-sum splitting.

## 2. Every one of the 2^44 certified binary-section cosets

Because 2R is integral, for every integral word p one has

    Rp integral iff (2R mod 2)(p mod 2)=0 iff H(p mod 2)=0.

The row-space check and rank(H)=4 therefore give a binary code C of dimension
44. For its literal binary words, v_p=Rp is an actual integral vector,
Qv_p=16Ep, and x_p=v_p/2 belongs to the dual lattice since Qx_p=8Ep is
integral. The upper norm 4 wt(p) matches the universal lower bound exactly.
This proves the minimum for all codewords without enumerating those words.

Distinct binary words cannot give the same coset: the tail of
(Rp-Rp')/2 is (p-p')/2, whose coordinates can all be integral only when
p=p'. Thus the section contains precisely 2^44 distinct 2-torsion classes,
including zero. More precisely, every nonzero one has exact order two; the
zero class has order one. Reading the packet's "order-two" as the usual
order-dividing-two sector avoids an otherwise minor wording ambiguity.

For any order-dividing-two class represented by w/2, the pairing is

    (Rp/2)^t Q(w/2)=4p^t E^t w,

an integer. Its doubled reduction modulo 2 is zero, so x_p is in the radical
of the RESTRICTED polar form. Its norm 4 wt(p) is even. This does not make it
orthogonal to every higher-order discriminant class and does not identify
the restricted polar radical with a radical of the full discriminant pairing.

The code count was checked two ways: the producer's 16-word dual-code
MacWilliams computation and the test's syndrome/weight dynamic program.
I additionally reconstructed the syndrome multiplicities: exactly 12
distinct nonzero syndrome columns, each occurring four times. Consequently
there are no weight-one words and exactly 12*binomial(4,2)=72 weight-two
supports. The minimum positive norm in THIS binary section is therefore 8.
It is not a minimum statement about all lattice or discriminant classes.

## 3. Why 144 signed classes, and native correctness

Replacing the binary lift by signed entries does not change the integrality
condition, and the norm becomes 4 times support size. On each weight-two
support the words e_i+e_j and e_i-e_j yield different cosets because their
half-vector difference is Re_j, which is nonintegral: the j-th syndrome
column is nonzero. Global sign produces the same two-torsion class because
Rp is integral. Different supports are separated by tail parity. These
arguments give exactly two classes on each of the 72 supports, hence 144,
all with certified minimum 8. Relative sign must not be erased.

The supplied S matrices are the inherited, factor/cofactor-corrected native
integral actions, not arbitrary automorphisms of the quotient quadratic form.
For every generator, the checked identities SR=RP_S and E^tS=P_SE^t,
the integral signed-permutation property of P_S, and preservation of the
H-row space prove stability of the signed family. This uses the inherited
geometric/native origin of S4, not a newly inferred full automorphism group.

Beyond the shipped tests, I independently rebuilt the action on all 144
full parity words using the actual 175-dimensional S matrices; reconstructed
the resulting connected orbit sets; and compared those SETS, not merely
their sizes, with the frozen receipt. There are exactly eight orbits of
size six and eight of size twelve. All 432 full quotient/radical action
addresses also agree with the inherited binary actions. The 175-coordinate
integer corrections in Sv_source=v_target+2z are independently checked by
the shipped tests. Thus the native transport retains actual lattice carries
and all radical coordinates.

## 4. The noncode +2 gap and the full radical tail map

For a radical coset, norms of all representatives are even integers: the
inherited restricted quadratic form is zero on the entire radical, the
lattice is even, and translating a dual vector by a lattice vector changes
its norm by an even integer. For tail parity p outside C, attaining the
frame bound would force both of the following:

    x=R E^t x,
    2E^t x is a signed 0/1-support word s with s mod 2=p.

It would follow that 2x=Rs is integral, contradicting Hp!=0. The inequality
is therefore strict; even integrality sharpens it to 4 wt(p)+2. This proof
is uniform across the whole radical stratum with that tail, not just the
111 displayed basis classes. The extra lower bound 2 for nonzero zero-tail
classes also follows from positive definiteness and even integrality; it
must not be applied to the zero class.

The actual 48-by-111 radical tail map was independently compared entrywise
with the frozen matrix. Its rank is 48, and the checked kernel basis has
rank 63. Hence every tail occurs and has exactly 2^63 radical preimages.
The code is a criterion for attaining this particular frame bound, NOT a
restriction on allowable radical tails. A codeword supplies an attaining
coset in its stratum but does not prove that every coset in that stratum
attains it. The packet correctly keeps this distinction.

All 111 basis lower/upper bounds were checked by the shipped suite. Only
the four equality cases are labeled certified minima; the other 107 remain
intervals. I additionally compared all 44 stored code-basis full witnesses
and their full quotient/radical addresses with fresh exact constructions.

## 5. Exact enumeration audit and corrected false-negative hostile

For an exact unit-upper LDL decomposition Q=T^t diag(d)T with positive
rational d, the descending recursion is sound. At coordinate i, later
coordinates fix a rational shift, and the remaining admissible z interval
is bounded by a rational square inequality. The integer square-root ceiling
used in the code encloses the whole interval, and a rational square test
then filters each candidate. Completing all branches certifies exclusion;
hitting a node cap explicitly sets complete=false and refuses a negative
certificate. The node limit bounds visited recursive nodes, not all work
spent sorting a potentially large candidate range; no uniform runtime bound
should be inferred from that limit alone.

The initial optional-decomposition API, however, did NOT require exact
coefficient rings. The following concrete hostile passed its coerced matrix
equality check:

    Q=diag_QQ(1/10,1/10,1/10), parity=(1,1,1), bound=3/40;
    supplied T=I over RDF, d=(RDF(1/10),RDF(1/10),RDF(1/10)).

The exact run finds all eight choices x_i=+-1/2, each on the boundary.
The floating-factor run pruned every one during rounded residual subtraction
and returned complete=true, vectors=[], negative_answer_certified=true.
This is a genuine generic API false certificate, not merely a formatting
issue. The pinned rank-175 computation was unaffected because its factor
was produced by exact rational LDL, and the primary frame proof does not
depend on enumeration at all.

The defect was reported immediately. The integral agent then added guards
requiring existing ZZ/QQ matrices for Q and T and exact Python/Sage integers
or Sage rationals for bound and d entries, BEFORE any conversion or arithmetic.
Booleans, floats, RDF/RR values, strings, and malformed factor containers
are rejected. `rational_ldl` and `dual_frame` reject approximate Gram matrices
too. The boundary-vector hostile is now a regression, together with mixed
exact/inexact factors and inexact Gram/bound variants.

I independently reran the revised suite: all eight tests pass in 4.579s.
I also reran the original hostile directly: the exact computation returns
eight boundary vectors, while the RDF decomposition now raises ValueError
before arithmetic. The exact rank-175 18-node receipt still matches.

Final reviewed SHA256 pins:

| Path | SHA256 |
| --- | --- |
| `theory307-integral.md` | `027af025815b21b1242ea69600cc191a8f5ca91ea4c1af1733314448a8917248` |
| `theory307-integral.json` | `4ebc1e1d2e86a9f583b12d627feb2546964e668437b3c48d787bdbb501527888` |
| `apoly/theory307_integral.py` | `0da6b8e8734bb6d4a21e6b4d2a44bd484b06401bb21c945effd96990d57085c8` |
| `apoly/test_theory307_integral.py` | `51f6c3816c480018fa9767f4d632067bfd2ca084bfa651b0fefb52968337d70e` |

Reproduction:

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly /home/ogi-agent/.local/bin/sage -c "import unittest; import test_theory307_integral; r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromModule(test_theory307_integral)); assert r.wasSuccessful()"

No unresolved false-certificate issue remains in the reviewed exact-domain
API. The node-work caveat and deliberately unclassified norm fibers remain
explicit bounded limitations, not reasons to weaken the proven code-section
minimum theorem.

## Authority and residuals

The accepted primary result is an exact rational PSD proof, an exact integral
code-section witness construction, and native finite transport—not a Lean
proof, numerical optimization result, full radical minimum classification,
ambient primitive closure, eight-saturation result, or algebraic-cycle
existence theorem. The rank-127 orthogonal residual and the 63-dimensional
zero-tail radical remain genuine obligations. No historical evidence needs
to be rewritten to preserve this bounded advance and the corrected API
hostile together.
