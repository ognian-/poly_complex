# Theory307 — independent review of character and projector APIs

Bounded review of `apoly/theory307_characters.py`,
`apoly/theory307_projectors.py`, their two test modules, and algebraic
Sections 4–6 of `theory307-prym.md`. Source theorem verification is explicitly
deferred to the separate corpus reader. This review does not certify the
source-current geometric premises, construct Chow classes by computation,
or promote any claim automatically. `automatic_promotions=0`.

## Verdict

The checked APIs correctly implement their declared finite rational matrix
receivers. The ring repair agrees with the separately written independent
proof in `theory307-review-projector-repair.md`. The point-supported degree
argument is correct for constructible rational sheaves, conditional on the
inherited point-support and truncation premises. No unresolved mathematical
API defect was found after the parser hardening recorded below.

Reviewed file SHA256 pins:

| Path | SHA256 |
| --- | --- |
| `apoly/theory307_characters.py` | `708bce929de6900cef761056400a616026fbb4961efb3cdea341908d87999b6a` |
| `apoly/theory307_projectors.py` | `33c3b3ddc8148190c5bedcbaf166b94916cadaa289fef688eacb21d9787d9d8a` |
| `apoly/test_theory307_characters.py` | `814a204d928bc5222989e92adbe4eeea19fd854540c39c38761757177a701cfa` |
| `apoly/test_theory307_projectors.py` | `cb7bc4d431e69fd0c716b257c1fc3f1aaae725a63272d9262e4eb66cfa96bc7b` |
| `theory307-prym.md` | `268e83d59d5259dab0e0eba8cc6ebfb274f67fa4a82bc2b209fd896d5a4b31b1` |

## 1. One found parser issue, repaired and rechecked

The initially inspected `rat` called `Fraction(value)` on any string of at
most 320 characters, before checking the normalized numerator/denominator
512-bit bounds. Fraction accepts scientific notation, so a short enormous
exponent could request a huge integer allocation before the intended bound
was checked. It also accepted decimal, underscore, sign/whitespace syntax
outside the intended integer-or-fraction literal interface.

This issue was reported immediately to the main agent. The main agent added
an anchored preparse integer/fraction regex and a regression test. The pinned
code above is the repaired version, not the initial version. Inputs such as
`"1e1000000000"`, `"0.5"`, `"1_0"`, `" 1 "`, `"+1"`, `"1+1"`, booleans,
and machine floats now fail before inappropriate numeric construction.
Integer/fraction conversion is bounded by the 320-character string budget,
and the normalized rational still has the explicit 512-bit bound. Existing
integer objects are separately type-checked, excluding Python bool.

The public `certificate` entry points check exact dictionary fields, literal
coefficient/receiver tags, list-shaped matrices, common square dimensions,
and their algebraic hypotheses. The lower-level `projectors` and `repair`
functions take already-constructed exact SymPy matrices; they are arithmetic
helpers, not alternate untyped JSON parsers. Their rational checks do not
promote an arbitrary geometric object to a matrix receiver.

## 2. Character API soundness

For commuting involutions A_1,...,A_m, the implemented projector is

    P_b = product_j (I + (-1)^b_j A_j)/2.

Each factor is idempotent; opposite signs for any one generator multiply
to zero; all factors commute. This gives P_bP_c=delta_(b,c)P_b and
sum_b P_b=I. The code rejects non-involutions, noncommuting generators,
nonrational entries, inconsistent dimensions, and unsupported budgets.
The ordinary intertwiner and rational change-of-basis tests protect the
expected functoriality of this matrix construction.

The group label `(Z/2)^m` denotes the abstract group represented by the
supplied involutions. The action need not be faithful or its generators
independent; some character projectors may be zero. This is mathematically
valid, not a reason to infer that the generated matrix subgroup itself has
order 2^m. An additional identity-generator check confirmed that degenerate
actions are handled consistently.

`nodal_control` constructs an explicit diagonal representation with the
prescribed inherited multiplicities. It verifies exact character arithmetic
on that model; it does not compute geometric cohomology from a curve, infer
point support, or construct Chow correspondences. Its receipt labels and the
written discussion preserve that authority distinction.

## 3. Repair API and Sections 4–5

`repair` checks exactly the sufficient ring hypotheses used by the independent
proof: E,P1,P2 idempotent; EPi=PiE=Pi; and P2P1=P1. The multiplication order
in D2=(E-P1)P2 is correct. Both-order orthogonality, sum E, and

    (D1+D2)P2=P2,   P2(D1+D2)=D1+D2

are independently checked in the code. The last pair certifies equality of
cumulative images, not equality of cumulative operators. The output exposes
that distinction explicitly and reports whether the raw difference happens
to be idempotent without assuming it is.

Section 4's implication from triangular summands is correct as algebra:
if sum A_i=E, EA_i=A_iE=A_i, and A_iA_j=0 for i>j, then
(E-P_l)P_k=0 for l>=k, so P_lP_k=P_k and in particular every P_k is
idempotent. Individual A_i need not be idempotent. The nilpotent hostile in
Section 5 correctly demonstrates this. Whether the named geometric Fourier
summands satisfy those hypotheses in the required Chow endomorphism ring
is a separate source audit, not established by this review.

The source-conditioned application of the ring repair supplies rational
orthogonal projectors if those actual correspondence identities hold. No
nilpotence theorem for homologically trivial correspondences is needed.
The finite matrix tests cannot substitute for proving the source premises
modulo rational equivalence.

## 4. Point-supported degrees and realization images

Let i:{zeta}->B be the closed point. In the CONSTRUCTIBLE derived category
of rational sheaves, i_* is fully faithful: i^* is exact and i^*i_*=id.
This is not the generally false analogous assertion about coherent derived
pushforward along a closed immersion. The written Section 5 should specify
"constructible derived category" to make the intended setting explicit.

Point-supported rational sheaves are perverse in degree zero. Therefore a
point-supported summand whose ordinary cohomology is in degrees d=2,3,4
has those same perverse degrees; the full-base dimension-one shift does not
apply. Conditional on the supplied bound k+dim(B)=k+1, p_eta,1 keeps d=2,
p_eta,2 keeps d=2,3, and p_eta,3 keeps all three degrees. This arithmetic is
consistent. Verification that the source has exactly those bounds and that
the given eta summand really is point-supported remains with its source and
inherited Theory306 evidence.

Inside the realized E-corner, full faithfulness reduces the endomorphism
calculation to bounded complexes of Q-vector spaces. There are no nonzero
derived maps between pure cohomological pieces of unequal degrees, because
positive Ext groups over a field vanish. Thus a cumulative idempotent with
the stipulated full truncation image is identity on retained whole degrees
and zero on the omitted degrees. The cumulative realizations commute even
if the Chow correspondences themselves do not. Applying the correction
therefore isolates ranks 1,2,1 in degrees 2,3,4, respectively.

This stronger conclusion uses full degreewise truncation images on the
point-supported realized corner, not ranks alone. Arbitrary matrices with
ranks 1,3,4 would not independently establish cohomological degree labels.
The code's four-dimensional diagonal repair model is a finite consistency
control for those stipulated degree pieces, not evidence deriving them.

## 5. Group averaging and the Chow boundary

Section 6's character averaging formula is the same valid group-algebra
idempotent construction, conditional on an actual action by correspondences
in the relevant rational relative Chow endomorphism ring. In the exponent-two
case both inverse characters and inverse group elements equal themselves,
so the stated transpose/inverse convention causes no sign ambiguity.
Membership of the graph classes in the applicable geometric correspondence
framework is not proved by the matrix implementation.

The document correctly refuses to infer E=e_kappa in Chow from equal
realizations. Realization is not assumed faithful. Likewise the averaging
projector alone does not supply the perverse splitting. The code receipts,
theorem discussion, and explicit lack of automatic promotion keep finite
matrix construction, source-scoped geometric premises, and actual Chow
conclusions separate.

## 6. Executed validation

Both targeted suites passed after the parser fix: 12 tests, 0.119 seconds
in the audited runtime. Seven additional malformed-payload controls were
rejected (extra field, absent generators, nonsquare matrix, mixed dimensions,
float, exponent string, and over-budget rational). Additional checks covered
dependent identity generators and the genuinely noncommuting three-grade
repair with ranks (1,1,1) and corrected cumulative operator unequal to P2.

Reproduction command:

    PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly:/home/ogi-agent/github/poly_complex /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python -m unittest -v apoly.test_theory307_characters apoly.test_theory307_projectors

No implementation or test files were edited by this reviewing agent.
The only review-owned change is this document. No corpus source was read,
and no source-current Fourier, geometric support, or Chow identity is
certified merely by this algebra/API review.
