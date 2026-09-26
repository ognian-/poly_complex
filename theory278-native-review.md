# Theory278 — independent torus-fold constructor and formal-scope review

ADVISORY review; `automatic_promotions=0`. The reviewer did not author or
modify the constructor, spectral proof, native packet or Lean kernels.
No blocking defect was found. Admit the supplied bounded finite receiver at
its exact computational scope, subject to main's final publication checks.

## Row/transpose convention and the actual receiver

The proof uses the torus map x->A x with A written by rows. Character columns
pull back by A^T; equivalently the two standard characters pull back to the
two **rows** of A, and their product pulls back to their row sum. This is
exactly `image_forms(A)`. The finite boundary translates by those row vectors.
On a Fourier mode k its Gram symbol is the standard A2 symbol evaluated at
A k moduloN (a common sign convention for translation disappears in the
absolute square). Thus the constructor's literal image of A, rather than
A^T, is the correct finite image for the reported spectral samples.

This convention is not interchangeable for noninvertible finite maps. An
independent exact squared-chord check at N=4, weights(1,2,1), gives:

| Matrix | Rank | Pseudodeterminant | Image/fiber cardinalities |
| --- | --- | --- | --- |
| ((1,1),(0,2)) | 4 | 2^24 | 8 / 2 |
| Its transpose ((1,0),(1,2)) | 4 | 2^20 | 8 / 2 |

The constructor matches the full characteristic polynomial in both cases.
Equal determinant2 and equal cardinalities do not replace the labelled image.
The review reference computes characters directly and calls no author spectral
helper. A negative-determinant coprime case and the noncyclic-image collapse
A=2I modulo4 also pass exact full-spectrum/image/fiber checks.

## Finite arithmetic and guard boundary

The reported image is the directly enumerated set of A k moduloN. Every fiber
over that image is a coset of the kernel of a finite group homomorphism, so
N^2/|image| is an integer and the common fiber cardinality. The review additionally
counts every fiber in its four cases. Invertibility is equivalent to det(A)
being a unit moduloN, hence to gcd(det(A),N)=1, including compositeN and
negative determinants. The adjugate proves sufficiency without treating Z/N
as a field. In that case the code compares the entire characteristic polynomial,
not just rank or trace.

The returned boundary determines the actual integer Gram D^T D computed
inside the helper. If rank=r, the coefficient at position r of its monic
characteristic polynomial is(-1)^r times the product of positive eigenvalues;
taking its absolute value gives the stated pseudodeterminant. Rank0 correctly
returns the empty product1. The ordinary determinant and kernel convention
remain explicit. Finite trace equals the congruence-zero Laurent coefficient
sum; the group coefficient is the ordinary zero coefficient. Injectivity of
A^T over the integral character lattice justifies preservation of that group
coefficient under nonzero determinant.

The diagonal-only extra reconstruction invokes exactly the proved
A=diag(1,d), d>0 product formula. Other admitted matrices do not incorrectly
use it. The native weights are positive **literal integers**1..3, N is a
literal integer2..4, and the literal2x2 matrix has integer entries-3..3 with
nonzero determinant. Exact dictionary fields and coefficientZ are enforced.
Neither floats representing integers nor booleans are silently coerced.
Sixteen reviewer guard cases reject, including genuine in-range singularity,
rational/float/Boolean entries, malformed shape, fractional/Boolean/float
weights, noninteger N, wrong coefficient and missing/extra fields.

The helper functions outside the admitted interface have broader Python
signatures; they are not advertised as self-validating generic constructors.
The rule's ordered single `TorusFoldInput` port is the validation boundary.
Adding that raw sort/rule/interface does not add a literal catalogue object
or bind arbitrary historical records. The inherited weighted-root rule remains.

## Actual facade and authority

The inspected preflight packet records the real `native --execute` command,
an explicitly supplied object, separately supplied expected goal, reviewer,
evidence and checker budget1. It uses the new Theory278 facade on explicitly
pinned **parent Theory277 data**, not an already-published Theory278 default.
The result constructs with one checker call; advisory source retrieval is
`not-requested` and unmaterialized. At A=diag(1,3), N=3, the pulled rank is0
and its pseudodeterminant1. The interface/rule counts81/87 and unchanged54-object
catalogue agree with the new native tests. Main must separately validate the
eventual maintained publication paths; this review does not claim it did so.

`infinite_law_proved_by_execution=false` and
`native_geometric_binding=false` are correct. Real weights, Haar probability,
Mellin continuation, heat asymptotics, geometric cells and benchmark receivers
are not proved or constructed by this execution. The written spectral proof
and its independent analytic review are separate authority classes. Singular
matrices may define other mathematical operators, but are correctly outside
this finite-index-torus-cover interface.

## Lean statements and receipt

The three source statements are appropriately narrow:

* `uniform_fiber_sum` assumes a literal constant fiber count over every point
  of the target and proves the finite weighted sum identity. Empty finite
  types and zero fiber size are allowed at this sum level.
* `uniform_fiber_average` additionally assumes nonempty target and nonzero
  fiber size. The cardinality identity then supplies the normalization.
* `missing_fiber_separates_average` uses the indicator of a missing point
  of a nonempty target. Empty source is permitted with Lean's zero-division
  convention, as the prose explicitly records.

For a non-surjective torus quotient the first two kernels apply to its actual
image as codomain, after proving constant fibers. They do not magically give
uniform measure on the full finite quotient. Nor does the file formalize the
matrix-to-character map, integer Gram computations or infinite Haar theorem.
The source contains no `sorry`; the pinned successful compiler receipt prints
only propext, Classical.choice and Quot.sound for each theorem, with no
additional assumed analytic or geometric theorem. All source/environment pins
match. The reviewer inspected this fresh receipt rather than rerunning the
compiler; no claim of a second independent Lean build is made.

## Validation and non-claims

The new native test module passes4 tests. The separate reviewer helper checks
four exact finite cases and16 guard rejections, without replaying the spectral
review's1,161-case sweep. All11 native/formal source and environment pins in
the existing receipts match. These are proportional checks of a new receiver,
not a historical campaign replay. No author files, maintained defaults,
publication data or mirrors were changed. Main alone may admit the constructor
and formal kernels; global hard obligations and analytic authority are unchanged.
