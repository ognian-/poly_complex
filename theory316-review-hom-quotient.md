# Theory316 independent review — relative Hom and polynomial quotient primitives

Reviewer: the differential-transfer worker, not the producer of these two
lanes. Main-agent adjudication remains separate; automatic promotions=0.
Read the complete root proofs, producers and tests, plus the inherited
bar substitution/inversion and native Hom differential they actually use.
No root-owned files were edited by this review. Pins below identify the
versions reviewed, not future versions after any guard wording changes.

## Pinned inputs

- `apoly/theory316_hom.py`: `a1e546739dce9afab24dcee74aafd11fc194e54b1c0830fd2aa770302671e232`.
- `theory316-hom.md`: `6cdbd6190bf0e0bb29d13fedcbe76b76ad7c6929c041e0537161855b7c9708a3`.
- `apoly/theory316_quotient.py`: `556919fea5680aec90690e30d64ca792fd2f800add14991a6d640d8680bbc9cc`.
- `theory316-quotient.md`: `d8e7ebce376b4a5266053d2e583849f715492c22647eb3577cab65634dded9b5`.
- Read-only source2609.21043 `source/main.tex`, passages351–405 and418–452,
  SHA256 `81f3f5af16cbf78d7933decc1471d17ddde3a9553788b3a2f0a0efbd2e1591cd`.

## 1. Hom: accepted with the stated strict-inverse boundary

The normalization order is correct: A=F1, H=A^-1 F gives F=A H,
so F^-1=H^-1 A^-1. In a fixed conilpotent arity quotient H-id strictly
lowers tensor length; its operator logarithm and inverse exponential are
finite. They are not componentwise logarithms. No analytic convergence or
inverse of the induced cohomology map is being substituted for a native
coalgebra inverse.

From B_T F=F B_S, the actual inverse satisfies
F^-1 B_T=B_S F^-1. Therefore K=G F^-1 obeys B_T K=K B_T.
The proof works through the supplied finite arity without pretending that
a jet automatically extends to an infinite solution. A compatible supplied
all-arity family has the corresponding all-arity conclusion. Invertibility
of G1 is needed only to make K invertible, not to construct its endomorphism.

Independent reconstruction did **not** reuse the bar logarithm/exponential:
set J1=F1^-1 and recursively compute

    Rn=corestriction_arity_n(F compose (J1+...+J_(n-1))),
    Jn=-F1^-1 Rn.

The unique new contribution at arity n is F1 Jn, so this proves the inverse
by a separate triangular route. This agrees with the producer at N=2,3,4,5
for three different native dilation inputs (2,3),(-1/2,-2),(1,1): twelve
comparisons. For each, a second family with parameters(3,5) was precomposed
with the nonzero inherited cohomological source bar-log. The review checked
K F=G and the target bar equation by a separate Hom-differential/binary-
insertion expansion, not `theory316_hom.intertwining`.

Additional checks retain a singular G1 as a valid **noninvertible** relative
endomorphism; verify that changing actual lower choices changes relative
Taylor components; and reject singular F1, an altered higher coefficient,
wrong homogeneous output degree and a Boolean basis index. All five producer
tests pass. No mathematical correction is requested.

## 2. Quotient: accepted theorem; clarify the executable group domain

The Euler proof is valid. A linear action preserves total polynomial weight
and commutes with the Euler vector field. Each homogeneous closed piece
therefore has the invariant primitive i_E(alpha_w)/w. Characteristic zero
makes division legitimate; summing finitely many pieces gives an invariant
polynomial and hence a literal element df in the image of Omega1(R).
The primitive is unique modulo constants by the polynomial derivative
criterion. Finiteness of G is compatible with the quotient setting but not
needed by the Euler identity itself.

The distinction from the cited quotient theorem is correct. The source
compares all Kähler/reflexive forms on complex quotient singularities; the
new elementary assertion only places **closed polynomial** invariant forms
in the Kähler image. The nonclosed cotorsion witness and the nonclosed but
Kähler-realizable x²d(y²) separate two different questions. The characteristic-p
and Laurent dlog counterexamples give the right reopening boundaries.

Independent polynomial checks: for each order1..16 and the three weight
pairs (0,0),(0,m-1),(m-1,m-1), construct a sum of all invariant monomials
x^i y^j with0≤i,j≤4 and i+j>0, coefficient(i+j+1)/7. Differentiate the
polynomial, pass its native sparse gradient to the receiver, and compare
the reconstructed primitive exactly with the original. All48 instances
pass, as do the five producer tests. This is independent input generation,
not repeated execution of the single fixture.

One nonblocking but mathematically meaningful clarification was sent to the
root: over Q, residues mod m describe a **diagonal mu_m coaction**, or a
constant cyclic action after adjoining m-th roots of unity. They do not
describe an arbitrary constant cyclic group represented diagonally over Q
when m>2. The algorithm correctly checks that diagonal character grading;
the receipt/docs should name it. The general finite-linear-group theorem
does not need alteration. No root file was changed by the reviewer.

## 3. Authority and reproducibility

All checks used the absolute audited Python wrapper, explicit repository
PYTHONPATH and `TMPDIR=/home/ogi-agent/.cache/poly-complex-t316.qmLBq9`.
The independent inverse and Euler recipes above determine their exact
input families. `theory316-review-hom-quotient.json` freezes case counts,
pins and verdicts. These tests corroborate the written arguments; they do
not formalize conilpotent coalgebras, all finite-group actions or source
smoothness theorems. Existing all-arity/nonpolynomial/geometric debts remain.

## 4. Clarification resolved after rereading the active artifacts

The requested mu_m distinction is now explicit in the quotient proof's
opening paragraphs, producer module documentation and returned authority
string. The active `theory316-quotient-v2.json` repeats the corrected domain.
Reread pins: proof `d8e7ebce376b4a5266053d2e583849f715492c22647eb3577cab65634dded9b5`,
producer `556919fea5680aec90690e30d64ca792fd2f800add14991a6d640d8680bbc9cc`,
v2 receipt `b060ec036206958e2b95e34428674f62f894ba75228aee5784e5bc322f219d40`.
The proof/producer digests agree with the pins already captured above:
the first reading and the later hash capture straddled the root's staging
correction. This reread resolves the wording recommendation without erasing
that chronology. No mathematical or executable change is requested.
