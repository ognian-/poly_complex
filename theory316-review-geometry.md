# Theory316 — independent three-face geometry review

Reviewer: the fresh Hodge/Kähler sentinel, reassigned after its blind freeze
and separate common-field construction. Baseline
`09d57415f6b1b75cc084197b85fd40bf785db37b`. This is advisory review, not an
atlas authority decision. `automatic_promotions=0`. No author file was edited.

Verdict: the stated finite simplex construction, its integral signs and
relative support, the surviving triple hostile, and the separately typed
27-generator graph-product comparison are supported. No mathematical blocker
was found in that scope. The changed carrier and missing Thom/geometric
identification are essential retained limits, not discharged obligations.

## 1. Exact pins and independent checking

Read the full proof, implementation, receipt, tests and Lean kernel, plus
the necessary inherited `cup_one`, ordinary boundary, octahedral sphere and
literal graph comparison definitions. Exact source SHA256 pins are in the
JSON companion. Principal pins:

- `theory316-geometry.md`:
  `ad45723db7adc01953fec8aa4662c267b194708b916e0254894fd133f25c0d63`.
- `apoly/theory316_geometry.py`:
  `89658d9dbfa816d5e50e8d16dc7027ee8eb3276fd7388366601c00638d3820ff`.
- `theory316-geometry.json`:
  `f40080be55fb8e1c2633d895fc4c2d933f4af2d12feee21cda8c6fd2f78609d5`.

The independent checker reconstructed edge coboundaries, cup-one evaluations,
Q, the cone primitive K and the full differential without calling the
producer's cochain, cap or differential helpers for its own calculation.
It then compared all168 absolute and88 relative stratum-basis outputs with
the producer: all256 agree and independently square to zero. It checked
dK=Q on all7 relevant simplices, dQ=0, and the two sign-sensitive hostiles.
It also reconstructed all27 product-axis sign identities. The current eight
unit tests were rerun and passed; no old campaign suite was replayed.

## 2. Reconstructed totalization signs

For a pair of remaining positions r<s at an address of size p, the two
orders of f give

    f²_pair=(-1)^(r+s-1)(A_s A_r-A_r A_s).

The target address for g has size p+2, so the boundary sign agrees with
the source sign. With `g_pair=(-1)^(p+r+s) h_rs`, one obtains

    (delta g+g delta)_pair
       =(-1)^(r+s)(partial h_rs+h_rs partial),

which is precisely the negative of the preceding expression by the
cup-one identity. This verifies the pair cancellation also at p=1, not
only at the initial address.

At the initial address, f followed by g contributes
`h12 A0-h02 A1+h01 A2`; g followed by f contributes
`-A2 h01+A1 h02-A0 h12`. Front-cap composition reverses cup order, so
their sum is exactly Q_cap with the six displayed terms and signs in the
proof. Since K has cochain degree4,

    partial(K cap)-(K cap)partial = -(dK)cap = -Q_cap.

The target of k has address size3, hence
`delta k+k delta=-partial k+k partial=Q_cap`.
The corrected differential must therefore contain **minus k**, as supplied.
Every omitted composite would increase address size beyond3; it vanishes
for that grading reason, not because cup multiplication is commutative.

The noncommutative polynomial for dQ cancels associatively. The Lean file
proves exactly that polynomial and a ring identity conditional on the
graded zero products and preceding equations. It does not purport to
prove the actual support, geometry or cone realization. This review read
the kernel but did not rerun Lean; its compilation remains the author's
separate formal receipt.

## 3. Relative support and a nonzero witness

For each a_i, a nonzero evaluated triangle ends at a vertex at least3+i.
Every term in H_ij or Q similarly forces its last vertex into every
required terminal face. A cap returns a suffix, so all returned vertices
lie in those faces and in the already fixed stratum. Prepending0 to
evaluate K does not change that last vertex. It is not a chain operation
that adds0 to the output.

A suffix is a face of the input simplex. Thus every simplicial relative
subcomplex is preserved by these cap maps. The relative quotient argument
does not require R to be stable under the cochain cone. For terminal full
F012, the relative cochain complex against the induced subcomplex on
outside vertices describes precisely the supported primitive question;
its H5 class is the appropriate obstruction for this cochain-cap method,
not a universal obstruction to all chain homotopies.

The independent values are

    Q(0,1,3,4,5,6)=Q(0,2,3,4,5,6)=-1,
    K(1,3,4,5,6)=K(2,3,4,5,6)=-1,

with all other Q/K entries in their degrees zero. On
s=(0,1,3,4,5,6), K cap s vanishes because its evaluated prefix contains0.
In K cap partial s, only the face deleting0 contributes, yielding -[6].
Vertex6 survives R, so the pair-only square is genuinely -[6] in the
relative triple stratum. Correcting with -k gives0; using +k gives -2[6]
over Z. The last test is sensitive to sign, not just rank or mod2 data.

One additional scope observation: every relative stratum here is a simplex
modulo its nonempty facet, hence acyclic over Z. Filtering the corrected
finite total complex by address size has acyclic associated-graded pieces,
so the total relative complex is also acyclic. This is consistent with,
and does not diminish, the nonzero *pair-only square* before correction.
It prevents reading this finite coherence test as the production of new
nonzero global cohomology classes.

## 4. Actual graph products and the independent sign hostile

For distinct a,b, the homogeneous graph equation really expresses
`z=(x-a)/(x-b)`. The inverse is `x=(bz-a)/(z-1)`; its determinant is a-b,
so it is a degree-one map. The zero and pole are simple and disjoint, and
z=1 corresponds to x=infinity. Thus the deleted point, actual algebraic
face divisor `[a]-[b]`, and oriented sphere/relative model agree. The three
coordinate products meet their own cubical faces properly. No assertion
about moving arbitrary algebraic cycles is needed for these27 generators.

In the target a W factor has total degree2 and a fixed point factor degree1.
For a free axis i at remaining position r and e preceding fixed factors,
`r=i-e`. The source sign is (-1)^r; the tensor sign is (-1)^e. The ratio
of comparison signs when i becomes fixed is (-1)^i. Hence

    (-1)^(sum I) (-1)^e
      =(-1)^r (-1)^(sum(I union {i})),

which independently verifies every product-axis square, with the same
common factor for both endpoint signs.

Removing this comparison sign is a further hostile: on WWW, the tensor
boundary minus the unsigned image of the source boundary is

    2 WAW - 2 WBW

in oriented product-generator notation, nonzero over Z. This checks the
odd fixed-factor grading that an all-even tensor model would miss.
The explicit unsigned source regrading is honest: it is not being passed
off as a conventionally signed suspension.

The graph product target is the tensor cellular relative model of three
actual graph spheres. It is not identified with the nested terminal-face
simplex chart or with the old non-product four-ball. A comparison carrying
the geometric Thom data and the chosen K primitive remains unsupplied.

## 5. Authority and residual

Acceptable scoped conclusion: an actual finite integral relative-chain
coherence repair and a separate supplied-graph forward comparison. Do not
promote either to transverse Thom realization, subdivision naturality,
the old same-object receiver, higher-face coherence, a general PL-to-Chow
return, or a categorical Kähler discharge. The proof and current receipt
already preserve those distinctions. No correction was requested.
