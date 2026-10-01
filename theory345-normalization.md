# Theory345 — coefficient-aware Reedy normalization and signed orbit factorization

Baseline `098a568df5635a33613ebea6368ca7bc76ac10b4`. This is a bounded native
author/exact-source assignment after the Hodge/Kähler blind packet was frozen.
The source mirror was read only; no downloads or corpus management occurred.
This role edits only this record, `apoly/theory345_normalization.py` and
`tests/test_theory345_normalization.py`. Root adjudicates atlas/grammar authority.
`automatic_promotions=0`.

## 1. A normalization graph with an actual category behind it

Take the full simplex subcategory on the actual ordered sets
`[1]={1}` and `[2]={1,2}`. Its seven arrows are `id1`, two maps
`i1,i2:[1]->[2]`, the unique `s:[2]->[1]`, and
`End([2])={id2,c1,c2}`, where `c_i=i_i s`. Composition means left after
right, and is composition of the actual monotone functions. Thus

    s i1=s i2=id1,     c_i c_j=c_i.

Degree is0/1. Positive arrows are the injections and identities; negative
arrows are the surjection and identities. Every constant has its unique
epi-then-mono factorization `i_i s`; all automorphism groups are trivial.
These are the source's generalized Reedy hypotheses on this finite receiver,
not inferred hypotheses of an arbitrary finite graph.

At `[2]` there is exactly one normalization fibre:

    F_(s,s)={id2,c1,c2}.

For any commutative coefficient ring R, fix
`Phi=id2+a c1+b c2`, with `a+b=-1`. Let `e=a c1+b c2`. The native
composition table gives `e²=(a+b)e=-e`. Consequently

    s Phi=(1+a+b)s=0,
    c_i Phi=(1+a+b)c_i=0,
    Phi²=1+2e+e²=1+e=Phi.                         (1)

No inverse of2, field rank or semisimplicity is used. Conversely, normalized
boundary coefficient1 and `s Phi=0` force `a+b=-1`, so the full normalization
choice fibre is parametrized by **all** a in R, with `b=-1-a`.

The executable receiver fixes `R=F2[x]/(x²)`. Elements are literal pairs
`[constant,x-coefficient]`; both the nilpotent coefficient and its action are
retained. There are exactly four choices. The entered default `a=x` gives

    Phi=id2+x c1+(1+x)c2.

The two constant terms are not replaced by independently weighted parallel
edges. They are actual composites in this category. The code reconstructs
all composable pairs and checks associativity on all composable triples.

### Actual representable/standard splitting, not only an idempotent scalar

`P2=R C([2],-)` has basis `s` at `[1]` and `id2,c1,c2` at `[2]`. Its
singular subfunctor I has basis `s` at `[1]` and `c1,c2` at `[2]`.
`Delta2=P2/I` is0 at `[1]` and R with basis `class(id2)` at `[2]`.
Right multiplication by Phi kills the entire I and takes `id2` to Phi.
Since its identity coefficient is1, the section
`j(class(id2))=Phi` satisfies `qj=id`; moreover `jq=R_Phi`.
Naturality is literal postcomposition of the seven actual maps. Hence

    P2=P2 Phi direct-sum I,       P2 Phi ≅ Delta2.    (2)

Object `[1]` has no nonidentity negative arrow, so `Delta1=P1`. This proves
the two standard modules split in this native finite functor category.
It does not establish an arbitrary graph-to-idempotent construction.

### A genuine off-diagonal summand survives

On `Delta1([2])=R{i1,i2}`, let `d=i1-i2`. Native left composition gives

    Phi i1=-b d,      Phi i2=a d.

Since `a+b=-1`, the coefficients a and b generate the unit ideal, so this
image is exactly the free summand R d. The map s kills d. Yoneda, or the
literal naturality equation for a map out of Delta2, therefore gives

    Hom(Delta2,Delta1)=R d,
    Hom(Delta1,Delta2)=Delta2([1])=0.                (3)

Over the executable ring the image vector is `(1,1)` and its coordinate map
is `(b,a)`; their composite is `a+b=1`. Every normalization choice has this
same image, while its section/projection changes. Thus split standard modules
do **not** imply core-groupoid Hom-orthogonality or a canonical normalization.
This is an actual finite categorical off-diagonal construction. It is not
the categorical Kähler conjecture's native geometric arrow or nonlinear
moment comparison; no such identification has been supplied.

### Why the previous parallel-section obstruction survives

On the same dual-number ring, take the actual presentation `D=[1,0]`, image
R, and sections `S_k=(1,k)^T`. Let

    T_h=[[1,0],[h,0]],       P=1,       D T_h=P D.

The section equation is `T_h S_k=S_k P`, equivalently `k=h`.
The two addressed occurrences `h=0` and `h=x` each have a unique compatible
section, but their simultaneous choice fibre is empty. This is the same
mechanism as344's incompatible parallel sections, with the coefficient change
declared rather than silently identifying its F3 fixture with this F2 one.
Equations(1)–(3) do not erase that obstruction: actual category relations and
the full normalization fibre are additional native structure.

## 2. Cyclic signed factorization with all wraparound terms

For every finite N>=1 let `T e_j=e_(j+1 mod N)` on `Z^N`, and `A=I+T`.
The j-th coefficient is `m_j=n_j+n_(j-1 mod N)`. In particular, N=1 gives
`A=[2]`, not `[1]`; the coincident identity/shift occurrences retain their
multiplicity. The universal group-ring identity is

    (I+T) sum_(k=0)^(N-1) (-T)^k=(1-(-1)^N)I.       (4)

It holds over every commutative ring. It is an inverse only when its scalar
is a unit, and an even-N annihilator is not an inverse.

For an entirely integral construction put `r_0=0` and
`r_j=m_j-r_(j-1)` for1<=j<N. Every possible solution has

    n_j=(-1)^j t+r_j.                               (5)

The sole remaining equation is the wraparound at j=0:

    (1+(-1)^(N-1))t=m_0-r_(N-1).                   (6)

### Odd N: parity remains, although the rational inverse exists

In this case the right side of(6) has the same parity as `sum_j m_j`.
Thus an integral solution exists iff the total coefficient sum is even;
then `t=(m_0-r_(N-1))/2` and(5) is the **unique** integral solution.
A kernel vector alternates its initial coordinate, and the odd wraparound
requires `2t=0`; over Z this forces t=0. The primitive parity map is onto,
so

    ker A=0,     im A={m:sum m even},     coker A=Z/2. (7)

Equivalently, the unique rational solution is
`n_j=(m_j-m_(j-1)+...+m_(j-(N-1)))/2`. It need not be integral or
nonnegative. For N=3, target `(1,0,0)` has rational solution
`(1/2,-1/2,1/2)` and no integral one. Denominator2 is debt, not a silently
adjoined coefficient unit.

### Even N: an alternating obstruction and a full affine choice fibre

Write `ell(m)=sum_j (-1)^j m_j`. Equation(6) is precisely `ell(m)=0`.
When it vanishes, (5) is integral for every t in Z. The kernel is generated
by `k_j=(-1)^j`. Since ell is a primitive surjective functional,

    ker A=Z k,     im A=ker ell,     coker A=Z.       (8)

No extra torsion is being hidden by rational rank. A successive triangular
minor has determinant1, independently checking saturation in the small tests.
For nonnegative factorization, the **entire** allowable integer parameter
interval is

    max_(j even)(-r_j) <= t <= min_(j odd)(r_j).       (9)

For target `(1,1,1,1)`, this interval is `[0,1]`; the two nonnegative
solutions are `(0,1,0,1)` and `(1,0,1,0)`. Neither is canonically preferred.

### Characteristic two: both parity cases change

For any commutative ring R with `2=0`, the recurrence is
`n_j=m_j+n_(j-1)`. Wraparound is equivalent to `sum_j m_j=0` in R,
independently of the initial t. The kernel is the constant vectors, so

    ker A=R(1,...,1),
    im A={m:sum m=0},       coker A=R.               (10)

This is a written all-N ring statement, not a field-rank inference. The
bounded executable freezes R=F2 and retains its two-element solution fibre
for every admissible target, including N=1 where A is zero. It does not
claim a generic arbitrary-ring solver or put an order/nonnegativity notion
on characteristic-two coefficients.

## 3. Free shift orbits: the lower tail is load-bearing

A source multisegment is a finite nonnegative integer multiplicity function
on actual integer intervals `[a,b]`; nu sends it to `[a+1,b+1]`. For each
fixed cardinality, starts a form a **free Z-orbit**, not a cycle. Aggregation
retains multiplicity and all addressed input occurrences.

Let the support on one nonzero orbit lie in `[L,U]`. Define

    S_a=sum_(t>=0) (-1)^t m_(a+t),
    S_a+S_(a+1)=m_a,       n_a=S_(a+1).              (11)

Above U these values vanish. Compute S backwards down through **L-1**, not
only at the input's occurring segments. Below L the recurrence is
`S_(a-1)=-S_a`. Therefore the signed n in(11) is finitely supported iff
`S_(L-1)=0` (equivalently `S_L=0`). A finitely supported kernel of I+nu must
alternate forever and hence is zero. The integer solution, when it exists,
is unique. In group-ring terms, multiplication by `1+u` on
`Z[u,u^-1]` is injective, and its cokernel is Z by evaluation at `u=-1`.

For nonnegative m, the source numerical criterion is exactly:

    S_a>=0 for every a
    iff S_(L-1)=0 and every S_a on [L,U] is nonnegative
    iff m=n+nu n for a finite nonnegative n.          (12)

The implication from all-a positivity to finite support is not omitted:
below support two adjacent nonnegative values sum to zero, so both vanish.
Conversely, the finite boundary condition makes all omitted lower values
zero, and(11) supplies a nonnegative producer. The executable checks both
outer reconstruction boundaries when it constructs the finite signed n.

Hostile controls:

- A singleton `m_0=1` has `S_0=1` but `S_-1=-1`. Looking only inside support
  gives the wrong answer; there is no finite integer solution.
- Targets at starts0 and3, each multiplicity1, have a finite integer solution
  but a negative interior tail value `S_2=-1`; positivity is a separate guard.
- Targets at starts0 and2, each multiplicity1, fail on the free orbit. On the
  **different** cyclic N=3 receiver, `(1,0,1)` has the nonnegative producer
  `(0,0,1)`: its wraparound pays an edge that does not exist on the free orbit.
- Duplicate occurrences are not replaced by a set; two entered occurrences
  at start0 produce multiplicity2 before any recurrence is evaluated.

Thus folding a free orbit into a cyclic one changes native boundary and
kernel/cokernel data. Neither source proximity nor the shared formal stencil
licenses that fold. The numerical Speh result is not the still-open general
distinguished-implies-Speh statement, nor a p-adic-to-finite-field adapter.

## 4. Exact source scope and coefficient nonapplication

The source mechanisms are source-scoped; the displayed native derivations
above are independently receiver-local arguments, with exact companions.

Liping Li, `2609.38992v1`, *Normalization graphs and Dold-Kan equivalences for
generalized Reedy categories*, is read at `source/v1.tex`:

- 199–240: locally finite generalized Reedy hypotheses, actual commutative
 coefficient ring, representable/standard modules and variance;
- 241–330: composition fibres, balanced annihilators and Hom correspondence;
- 331–574: projective splitting, normalization idempotence and choice fibre;
- 698–765: actual simplex normalization, including its commutative-ring scope;
- 944–950: finite-vector-space branch requires q to be invertible in k.

The source pin also preserves root's exact independently read anchors
308–399 and492–530. The Speh pin preserves root's720–811 anchors separately
from this role's broader native-definition/criterion reading.

The field-only rank criterion is kept separate from the commutative-ring
image equation. For `k=F2[x]/(x²)` and q=2, the coefficient q is zero; its
inverse fibre is empty. The VA_q/guarded affine theorem is **not applicable**
here. This is a hypothesis failure, not a proof that every normalization in
that category is impossible. The actual simplex calculation(1) remains
valid without dividing by2. Arbitrary graph fibres, missing composition,
left-inverse hypotheses or uniqueness cannot be imported from the source.

Hariom Sharma, `2609.21384v1`, *Duality, rigidity, and peeling for multisegments:
on hypotheses of Mitra, Offen, and Sayag*, is read at
`source/Mitra_Offen_Sayag_Hypotheses.tex`:230–285 (actual integer intervals,
multiplicity and nu),480–500 (distinguished versus Speh),695–811 (signed
recurrence and numerical criterion, including the lower-tail finite-support
proof). No order-sensitive peeling theorem, general distinguishedness result
or representation-theoretic receiver is inferred from this section.

Source pins (existing archives independently rehashed; no mirror changes):

| Source | TeX SHA256 | Archive SHA256 |
|---|---|---|
| `2609.38992v1` | `56ffd476b061038a5c4099f80ade85616faa54df606f9391650cedc723c95bb9` | `82040c673e597d82d6460c85f4dc889c3f9bfeae4ee6f499ffe717ff84944f60` |
| `2609.21384v1` | `c2dc7b45f92fa82bf5411c7c3a1e61fb836458b24a5dafce9a2e2a32a75b2f3b` | `2913ca16f7245b7f5598dbde5f3ad36a36f86f6bbcf73ced961ba3f5dd929caf` |

## 5. Execution, tests, authority and debt

The five detached literal modes are `reedy-dual-number`, `cyclic-integer`,
`cyclic-characteristic-two`, `free-segments` and `source-q2-guard`.
`fixture`, `receive_packet`, `analyze`, `execute` and `certificate` follow the
repository input/result convention. Fixed coefficient, orbit orientation,
carrier/authority/budget fields are type-exact, so `False==0` does not hide a
recipe mutation. Inputs and nested outputs are detached. Duplicate segment
addresses, Boolean coefficients, changed coefficient rings, oversized vectors,
fractional values and unsupported realizations are rejected.

Public bounds: cyclic N1..128; signed integer coefficients of magnitude<=10^6;
characteristic-two coefficients literal0/1; at most64 segment occurrences,
integer endpoints in[-128,128], cardinality1..16 and nonnegative multiplicity
<=10^6. The common1MB/5000-list/24-depth/100000-node literal envelope remains.
These bounded ports are not confused with the all-finite written formulas.

Final validation command:

```text
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/home/ogi-agent/github/poly_complex/apoly:/home/ogi-agent/github/poly_complex/tests /home/ogi-agent/.local/bin/glibc-local-run /home/ogi-agent/.local/sage-10.9/bin/python -m unittest -v test_theory345_normalization
```

All15 final tests passed in0.240s under the actual Sage10.9 Python3.12.13 interpreter.
They independently generate monotone maps/compositions and representable
naturality; enumerate all four normalization choices and all dual-number
module vectors; reconstruct the native off-diagonal image and incompatible
parallel fibre; check ranks/determinants/primitive minors through N16; exhaust
1092 integer targets through N6 and510 F2 target fibres through N8, with
all510 binary source vectors independently enumerated; compare bounded
nonnegative cyclic fibres through N5; reconstruct363 free nonnegative
producers; retain the negative lower/interior/folding controls and strict
detach/guards. The maximal N128 modes retain all128 coefficients,256
identity/shift occurrences and16384 coordinates in each of the operator and
stencil, and their full outputs pass the literal envelope.

Native construction counts are emitted, not only prose estimates: the simplex
receiver has2 objects,7 arrows,26 composable pairs,97 composable triples,
3 endomorphisms at `[2]`,1 normalization fibre,4 normalization choices and
1 off-diagonal free summand. Each cyclic result retains its full N input
coefficients,2N entered operator occurrences, N² operator coordinates and
N² stencil coordinates. The default free receiver retains4 occurrences,
4 distinct nonzero segments,2 free orbits,8 signed-tail coordinates,4 explicit
outer boundaries and2 producer coordinates. The q2 guard checks all4 ring
elements and retains its zero inverse-choice count.

Each `receive_packet` output includes exact UTF8 byte and JSON-value counts
for the input, native construction and entire returned output (including the
count receipt itself). Dictionary keys are counted separately rather than
silently being treated as input nodes. Counts for the default fixtures are:

| Mode | Input bytes/nodes | Construction bytes/nodes | Full output bytes/nodes |
|---|---:|---:|---:|
| Reedy dual number | 580 / 17 | 4061 / 654 | 6066 / 726 |
| Cyclic integer | 566 / 19 | 915 / 97 | 2891 / 171 |
| Cyclic F2 | 576 / 18 | 723 / 75 | 2719 / 148 |
| Free segments | 739 / 35 | 2124 / 141 | 4281 / 231 |
| Source q2 guard | 568 / 14 | 423 / 17 | 2397 / 86 |

Earlier default Python3.14.6 validation passed13 tests, then14 after the
off-diagonal check was added. A first Sage invocation used a slash-style
unittest import accepted by the newer interpreter but failed module discovery
before importing the test. The explicit `apoly:tests` module command above
corrected that invocation; it was not a mathematical/test assertion failure.
The complete default native certificate is12406 UTF8 bytes (including newline);
it retains each native result and source pin, while standalone receiver calls
add their own full-wrapper IO counts.

Authority distinction: equations(1)–(12) are written native mathematical
arguments; finite exhaustive/rank companions are computational checks; source
theorems retain versions/hypotheses; no Lean kernel or whole-paper theorem
verification is claimed. No atlas/grammar/manifest/commit changes or standing
hard-gate discharges are made by this role. Ordinary finite normalization and
the actual off-diagonal arrow are not geometric Kähler reconstruction, and
signed cochain factorization is not Chow/filtered-period realization.

Strongest bounded successors: normalization on a supplied larger category
with actual composition and coefficient image equations; transport of the
full affine normalization choice fibre rather than choosing a canonical
section; explicit free-to-cyclic chain/quotient transport retaining the
boundary obstruction and coefficient change. A missing producer/category or
failed unit hypothesis remains a guarded question, not an executable cast.
