# Actual finite Witt F,V,R execution

This new directory preserves the sealed integral packet and its review. The
question and exact source body were pinned before this implementation in
`prospective-question-and-source-pins-v1.json`. Source authority is Hesselholt's
polynomial decomposition (4.2),(4.3), Theorem4.6, initiality Proposition2.5,
truncation independence Corollary5.7 and degree-zero quotient Lemma7.1. The
last lemma alone is not a deRham-Witt quotient theorem; the initiality argument
below is essential. All arithmetic and matrices here are newly constructed.

The actual rings are F3[t,e]/e10 -> F3[t,d]/d27, e maps to d³, t maps to t.
Only the t-free degree-one additive groups are represented. Inclusion of the
t-free rings and evaluation at t=0 split compatibly with this map, so their
initial Witt complexes inject into those of the original rings. Orders and
independence are therefore unchanged on this slice. These finite groups are
modules over the constant Witt coefficients Z/3^n and carry F,V,R; they are
not full W_n(F3[t])-submodules. There is no multiplication by arbitrary
polynomials, base dt, full deRham differential, derivedPD/Nygaard or solid
limit interface in this service.

## Polynomial coordinates and the exact formulas

Write B_j=[x]^(j-1)d[x] at integral weightj and
D_s,j=dV^s([x]^j) at weightj/3^s, with3 not dividingj and1<=s<n.
The base initial complex ofF3 has W_n(F3)=Z/3^n in degreezero and no positive
degrees. The polynomial theorem consequently gives coefficient orders3^n
forB_j and3^(n-s) forD_s,j. For constants, d(coefficient)=0 and the source's
odd-prime dlog[-1] terms vanish. Its formulas become

    F B_j = B_(3j),
    F D_s,j = D_(s-1),j  (s>1),
    F D_1,j = j B_j,
    V B_j = 3 B_(j/3)  (3 divides j),
    V B_j = (3/j) D_1,j  (3 does not divide j),
    V D_s,j = 3 D_(s+1),j.

Division byj means its inverse in the relevant finite3-power coefficient
group; no division by3 occurs. F lowers length, V raises length. RestrictionR
keeps a basic form and reduces its coefficient, except thatD_(n-1),j
vanishes when restricted from lengthn. The implementation computes these
formulas on every cyclic generator and checks their well-definedness modulo
the actual quotient orders.

The original ring map gives, by naturality and V([d]³)=3[d],

    B_j -> 3 B_(3j),
    D_s,j -> 3 D_(s-1),j  (s>1),
    D_1,j -> 3j B_j.

The coefficientj in the last formula is required. It is1 for the original
length-four D_1,1 seed, but becomes essential on other closure components.

## Quotient relations are derived, not entered as nine order constants

LetP=F3[x], I=(x^m). Quotient the polynomial initial complex by the smallest
differential graded ideal system closed underF,V,R containingW_n(I) at all
levels. Lemma7.1 identifies its degreezero quotient withW_n(P/I). Any Witt
complex overP/I receives the unique polynomial initial map, which kills that
ideal system. The quotient thus has the initial universal property overP/I.
Corollary5.7 permits doing this within lengths1..4 without losing relations
from a larger truncation set.

For a polynomial degreezero component V^s(3^v[x]^j), the first nonzero Witt
coordinate is s+v with monomial exponent3^v j. For s=0 this means the basic
component3^v[x]^j. It lies inW_n((x^m)) precisely when3^v j>=m. The constructor
enumerates this coefficient valuation condition in every retained weight
and length, differentiates these actual generators, and closes the resulting
one-form relation groups under the source F,V,R matrices. Its output
`polynomial_ideal_derivatives` retains the generator, valuation, first
coordinate, exponent and derivative coefficient. The quotient order of each
basic one-form is the gcd of its polynomial order and all generated relation
coefficients. No list of nine target orders is built into the algorithm.

To justify that this bounded enumeration is sufficient, normalize allR
operations by commuting them to every input factor; R commutes with d,F,V
and products. Their inputs remain the correctW_n(I), with shortened
coefficient groups. After this normalization, d preserves weight, F
multiplies weight by3 while lowering length, V divides weight by3 while
raising length, and multiplication adds nonnegative weights. Thus the ideal
has no weight below m/3^(n-1) at lengthn. Multiplicative relations above the
window could only re-enter throughR; pushingR to their inputs shows either
that their weight still exceeds the window or that the shortened coefficient
vanishes. One cannot simply claim thatR raises a weight lower bound.

At the boundary weightm/3^(n-1), only zero-weight scalar factors can multiply
minimal generators without leaving the window. No positive-weight one-form
factor timesW_n(I) can enter it. The enumerated degreezero derivatives and
theirF,V,R closure therefore give all boundary relations. This uses the
source-dependent initiality and normalized-weight proof; the finite program
is not a universal Witt-ideal solver for arbitrary inputs outside the window.

For the source take weights a/3^(n-1), a=1,...,9, all strictly below10/3^(n-1).
There are no quotient relations in these components. For the target take
a=1,...,27, a safeF,V,R-closed envelope through the boundary27/3^(n-1).
At that boundary, the degreezero generators have coefficient3^(n-1) and
integral exponent27/3^(n-1), so their derivatives have coefficient27. This
iszero at lengths1,2,3. At length4 it is the actual relation27B_1=0; the
polynomial order81 becomes27. The program derives this relation from the
valuation criterion andd. A hostile unquotiented order81 would give image
order27 instead of9 and is rejected.

## Minimal source closure and the image system

The nine original length-four seeds are

    D_1,1; D_2,1,D_2,2; D_3,1,D_3,2,D_3,4,D_3,5,D_3,7,D_3,8.

At lengthn index each retained weight bya=3^(n-1)*weight. F andV preservea;
R dividesa by3 when its coefficient survives. Starting from the nine seeds,
the closure constructor repeatedly adjoins actual operator images and takes
gcds of cyclic subgroup strides. It obtains exactly all nine source
componentsa=1,...,9 at each of the four lengths. The saved closure receipts
show each step; multiplication by invertible constants is legitimate in the
additive subgroup. This is the minimal additiveF,V,R system generated by
the seeds, not an assertion about polynomial-multiplicative closure.

The ring map sends source indexa to target index3a. Its image system is also
the minimal additiveF,V,R closure of the nine actual seed images; the two
independent constructions are checked to agree. The chosen27-weight target
envelope is safe and convenient, but is not claimed minimal among ambient
envelopes. In particular, just keeping the nine ambient basic components
under the original images would failR closure: at length4 D_2,1 restricts
to nonzeroD_2,1 at length3, outside those nine ambient weights. Its actual
image multiple3D_2,1 restricts tozero. The envelope keeps this distinction.

WritingC_k forZ/k, the selected source maps have

| Length | Source group | Kernel | Image |
|---|---|---|---|
|1|C3^9|C3^9|0|
|2|C9^3 plus C3^6|C3^3|C3^9|
|3|C27 plus C9^2 plus C3^6|C3|C9^3 plus C3^6|
|4|C27 plus C9^2 plus C3^6|C3|C9^3 plus C3^6|

At lengths3 and4 the kernel generator is9 times the source component of
index9, respectively9B_1 and9D_1,1. ThusF maps the length-four kernel
isomorphically to the length-three kernel, whileR kills it. Matrices for all
kernel and image operations are saved, not merely these abstract groups.

The cokernel of this selected source module into the chosen27-weight target
envelope isC3^27 at every length. It is not the cokernel of the full
initial deRham-Witt ring map. Its inducedF maps have rank27, itsV maps
arezero, and each one-stepR map has rank9. These ranks are computed by
independent mod3 elimination on the induced matrices. TogetherS_n -> T_n
forms a finite two-term comparison complex in degrees-1,0 with this kernel
and cokernel as cohomology. Its differential is the ring-induced map onq1;
it is not the deRham-Witt differential or the full derived comparison cone.

## Callable evaluation and verification

`witt_service_v1.py` accepts exactly six JSON fields: schema, source_ring,
target_ring, start_level, coefficients, word. The coefficients are arbitrary
nine integers of absolute value at most1000000 in the displayed length-four
seed order. The start level is an integer1..4. Initialization restricts the
original seeds byR to that level, then applies the supplied word left to
right. This initial restriction is distinct from allowing arbitrary vectors
in the full lower-level closure: the latter are reachable byF words from
the original length-four seeds. The word has at most64 lettersF,V,R and
must stay within levels1..4. Wrong rings, unknown fields, duplicate keys,
noninteger coefficients, oversized values, invalid operators and level
crossings are rejected with typed JSON and exit code2.

The service reconstructs the finite modules and operator coefficients, applies
the word to arbitrary mixed inputs, computes the original ring image and
checks every naturality square along the word. It returns actual coefficients,
weights, orders, intermediate states and the final selected-source map
structure. It does not load an answer table for the nine original orders.

Verification checks every operator column's coefficient order, allFV=VF=3,
RF=FR andRV=VR identities on every cyclic generator, and every ring-map
naturality square. Kernel/image/cokernel matrices are constructed by actual
subgroup embeddings or quotient projection and satisfy the same identities.
An exhaustive cyclic enumeration independently checks the198 source-component
elements relevant to kernel/image classification. Eighty changed mixed
coefficient/word inputs are compared to a separate rational-weight evaluator;
short controls retain nonzero outputs, while longer nilpotent paths often
vanish. Twenty-one public CLI controls include nonzero mixedFV, RF, VF andFF
words, the original nonzero kernel and itsF image, and strict rejection cases.

The remaining frontier is multiplication beyond this finite envelope, the
absolute dt terms, the full operator-compatible differential/cone with the
seven negative cotangent classes, filteredPD/Nygaard and solid limits. This
new finite execution supplies a reusable actualq1 comparison operand for
those questions, without closing their broader predicates.
