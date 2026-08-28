# Arithmetic Polyhedral Complexes — Typed Resolution Transport

## Post–Work-216 successor theory

## Abstract

Theory 11 organized polynomial, factor, EML, ETP, Work2, HDAG, branch,
metric, and indexed structures as a typed interaction atlas. Its decisive
open problem was functorial comparison between two resolutions carrying the
same fold. Works 205–216 solve the first exact part of that problem.

The central result is a typed base-change theorem over finite free integral
chain complexes. For a strictly commuting square of chain folds, vertical
chain isomorphisms restrict to isomorphisms of kernel complexes and induce
isomorphisms of mapping cones. More generally, strict forward and collapse
squares equipped with fold-compatible deformation retracts restrict to
deformation retracts of kernels and induce deformation retracts of mapping
cones. The cone homotopy has a forced negative sign on the shifted rich
summand.

Two independent sectors support the theorem:

* geometric subdivision of a factor/COPY star;
* an algebraic unimodular target-plus-kernel splitting of a guarded EML
  occurrence diamond.

A cyclic indexed factor family then makes the result genuinely interacting:
neighboring blocks share literal chain-incidence rows, finite observations
take boundary closure, and theorem instances at ambient size \(10^{12}\)
require no ambient enumeration.

Five orthogonal lanes remain additional typed data rather than consequences
of the theorem. Root-sheet transport acts on EML values by an affine
\(\pi i\) correction; one added Peiffer constructor kills exactly one proof
class; the COPY ideal has a rank-one conormal module while modular factor
observers retain collisions; and target-specific cost algebras select
opposite representatives from one exact certificate.

Thus the new unifying principle is

\[
\boxed{
\text{meaningful arrangement}
=\text{typed fold}
+\text{resolution}
+\text{comparison cell}
+\text{relative transport}
+\text{independent decorations}.}
\tag{12.1}
\]

The carriers are not identified. What is shared is the law by which a
specified comparison between presentations transports their relative
objects.

## 1. Immutable predecessor boundary

Theory 11 and Theorem Ledger 11 are immutable evidence:

```text
6da62cedb068579afe5b2c9a9d4dfba0bb2e4edda795ce9b838e944ddd58941d  theory-11.md
19ac483439f9be0cf812f0928dadd9e9684f016ba09c74f9beceacaa6a48e0bd  theorem-ledger-11.json
```

Theory 12 is additive. It neither edits those files nor changes the status of
any Work-193–204 record. The eleven campaign commits before this synthesis
are the linear series `Work 205` through `Work 215`.

The campaign uses predecessor sources as narrow evidence surfaces. Its
capstone checks frozen hashes and report identifiers but does not replay old
experiments or rebuild their conclusions.

## 2. Campaign question and discovery discipline

Let

\[
F:C_*\longrightarrow A_*
\tag{12.2}
\]

be a chain presentation of an occurrence-rich to shared semantic fold. A
second presentation gives

\[
G:D_*\longrightarrow B_*.
\tag{12.3}
\]

The campaign asks when vertical maps make

\[
\begin{array}{ccc}
C_*&\xrightarrow{F}&A_*\\
\downarrow R&&\downarrow S\\
D_*&\xrightarrow{G}&B_*
\end{array}
\tag{12.4}
\]

strong enough to transport kernels, cones, contractions, branch data, proof
cells, factor ideals, and finite observations.

Seven orthogonal probes were built before theorem selection. A frozen
25-point tournament ranked interacting indexing first, with factor and EML
as tied independent runners-up. The selected theorem was then constructed
and independently reconstructed before promotion.

The method distinguishes:

\[
\text{same value}
\not\Rightarrow
\text{semantic square}
\not\Rightarrow
\text{chain square}
\not\Rightarrow
\text{relative equivalence}.
\tag{12.5}
\]

Every implication needs its own admitted datum.

## 3. Fold resolutions and relative complexes

### Definition 12.3.1 — typed chain fold

A typed chain fold consists of finite free integral chain complexes \(C_*\)
and \(A_*\), a chain map \(F:C_*\to A_*\), and a declared interface tying
the bases and map to a supplied semantic or occurrence fold. The interface is
part of the type; it is not recovered from the matrices.

The degreewise kernel inherits a differential:

\[
K_n(F)=\ker(F_n),
\qquad
d_C K_n(F)\subseteq K_{n-1}(F).
\tag{12.6}
\]

The mapping cone uses the convention

\[
\operatorname{Cone}(F)_n=A_n\oplus C_{n-1},
\qquad
d_{\rm cone}=
\begin{pmatrix}
d_A&F\\
0&-d_C
\end{pmatrix}.
\tag{12.7}
\]

Kernels measure distinctions killed degreewise by the fold. Cones measure
the selected chain presentation relative to its target. Neither is called a
presentation-independent semantic defect.

### Definition 12.3.2 — strict and retract base change

A strict base-change square is (12.4) with

\[
GR=SF.
\tag{12.8}
\]

Its strict-isomorphism form supplies chain inverses for \(R\) and \(S\).

Its compatible-retract form instead has coarse-to-refined inclusions
\(I_C,I_A\), collapses \(P_C,P_A\), and homotopies \(H_C,H_A\), satisfying

\[
P I=1,
\qquad
1-IP=dH+Hd,
\tag{12.9}
\]

together with both forward and collapse fold squares and

\[
G H_C=H_A G.
\tag{12.10}
\]

These hypotheses remain separately named.

## 4. The factor subdivision panel

The factor source is a three-arm star with leaves \(L_0,L_1,L_2\), release
vertex \(R\), and edges \(e_i:L_i\to R\). It folds to one interval
\(t:P\to R\):

\[
(4,3)\xrightarrow{F}(2,1).
\tag{12.11}
\]

Subdividing every arm and the target interval gives

\[
(7,6)\xrightarrow{G}(3,2).
\tag{12.12}
\]

The inclusions send each edge to the sum of its two half-edges. Collapses
retain the first half and kill the second; midpoint homotopies send each
midpoint to minus its second half-edge.

### Theorem 12.4.1 — bounded factor resolution base change

The source and target subdivisions form strict forward and collapse fold
squares. Their inclusions, collapses, and midpoint homotopies are compatible
deformation retracts. They restrict to a deformation retract from the coarse
kernel of ranks `(2,2)` to the refined kernel of ranks `(4,4)` and induce a
deformation retract from the coarse cone of ranks `(2,5,3)` to the refined
cone of ranks `(3,9,6)`.

All maps and homotopies are integral. Both kernels and cones are acyclic in
this fixture.

### Boundary 12.4.2

A different valid target interval map is a quasi-isomorphism and preserves
the terminal release, but both square defects have rank one. Good vertical
maps and terminal agreement therefore do not supply the fold square.

The factor boundary algebra independently fixes

\[
\delta=x_R-x_L,
\qquad
[\delta]\in I/I^2,
\tag{12.13}
\]

and the two error coefficients \(z\) and \(-y\). This is not a conclusion of
Theorem 12.4.1 without that algebra map.

## 5. The guarded EML splitting panel

The displayed occurrence complex has ranks `(5,5,1)`. Its vertices include
`uL`, `uR`, `joined`, and the output; its two-cell is the occurrence diamond.
It folds to the shared path of ranks `(3,2,0)` on the domain \(u>0\).

A target section plus explicit kernel bases gives unimodular assembly
matrices. Their inverses put the differential into target-plus-kernel block
form.

### Theorem 12.5.1 — bounded strict EML base change

The displayed and split EML folds form a strict base-change square whose
vertical rich map is a chain isomorphism and whose vertical shared map is the
identity. The induced kernel map is an integral chain isomorphism between
rank vectors `(2,3,1)`, and the induced cone map is an integral chain
isomorphism between rank vectors `(3,7,5,1)`.

The occurrence kernel is explicitly contractible. The positivity guard and
the occurrence and diamond tokens remain part of the presentation.

### Boundary 12.5.2

A triangular unimodular chain automorphism mixes kernel coordinates into the
shared coordinates while preserving the terminal output. It remains a chain
isomorphism, but the fold-square defects have ranks `(1,1,0)`. Chain
isomorphism and endpoint agreement do not replace interface-preserving square
commutation.

## 6. Typed resolution base change

### Theorem 12.6.1 — strict-isomorphism base change

Let (12.4) be a strictly commuting square of finite free integral chain
complexes. If \(R\) and \(S\) are chain isomorphisms with explicit inverses,
then:

1. \(R\) restricts to an integral chain isomorphism
   \(\ker F\cong\ker G\);
2. the block maps

   \[
   \operatorname{diag}(S_n,R_{n-1})
   \tag{12.14}
   \]

   form an integral chain isomorphism
   \(\operatorname{Cone}(F)\cong\operatorname{Cone}(G)\).

#### Proof

For \(k\in\ker F_n\), strict commutation gives

\[
G_nR_nk=S_nF_nk=0.
\tag{12.15}
\]

The inverse square follows from (12.8), so \(R^{-1}\) gives the inverse
kernel map. Multiplying the cone differential (12.7) by (12.14) reduces the
chain-map equation to the three supplied identities

\[
d_BS=Sd_A,
\qquad
GR=SF,
\qquad
d_DR=Rd_C.
\tag{12.16}
\]

The block maps built from the vertical inverses are mutual inverses. \(\square\)

### Theorem 12.6.2 — compatible-deformation-retract base change

Suppose the coarse and refined folds have strict forward and collapse
squares, their vertical maps form deformation retracts as in (12.9), and the
homotopies satisfy (12.10). Then:

1. \(I_C,P_C,H_C\) restrict to a deformation retract between the two kernel
   complexes;
2. the vertical source and target maps induce a deformation retract between
   the two mapping cones;
3. a cone homotopy is

   \[
   K_n=\operatorname{diag}(H_{A,n},-H_{C,n-1}).
   \tag{12.17}
   \]

#### Proof

The forward square makes \(I_C\) preserve kernels, the collapse square makes
\(P_C\) preserve kernels, and (12.10) makes \(H_C\) preserve kernels. Hence
the original retract identity restricts.

On cones, inclusion and collapse are the corresponding block-diagonal maps.
Their left-inverse identity holds degreewise. Expanding
\(dK+Kd\) yields the source and target homotopy identities on the diagonal.
The only off-diagonal term is

\[
H_A G-GH_C,
\tag{12.18}
\]

which vanishes by (12.10). The negative sign in (12.17) is forced by the
minus differential on the shifted source in (12.7). \(\square\)

### Independent review 12.6.3

Work 215 rebuilt both examples and both cone constructions without importing
the Work-214 module, then compared public results. It reproduced every rank
profile and the `(1,1,0)` strict control. Replacing the sign in (12.17) by a
plus caused two cone-homotopy failures. The review therefore promotes
Theorems 12.6.1 and 12.6.2 at exactly their stated scope.

## 7. Incidence-closed indexed base change

For \(N\ge3\), let block \(i\) have source arms and target edge

\[
e_{i,a}:p_{i,a}\to p_{i+1,0},
\qquad
t_i:s_i\to s_{i+1}.
\tag{12.19}
\]

Adjacent blocks share actual vertices. A finite block request \(J\) is
observed through

\[
\operatorname{cl}(J)=J\cup(J+1).
\tag{12.20}
\]

### Theorem 12.7.1 — bounded lazy indexed corollary

Every finite incidence-closed observation of the released cyclic factor
schema inherits Theorem 12.6.2 objectwise. In the ten tested observations:

* all ten theorem applications pass;
* three ambient families have size \(10^{12}\);
* the largest observation materializes 164 cells;
* ambient iteration is zero;
* cyclic translation preserves closure, folds, and subdivision; and
* the empty observation is the zero-complex unit case.

This is a theorem about the symbolic schema through finite observations, not
an assertion that a trillion-cell carrier is constructed.

### Boundary 12.7.2

Two copied adjacent blocks retain equal local formulas but have
\(H_0\cong\mathbb Z^2\), rather than \(\mathbb Z\). Keeping requested states
without their successor halo loses a boundary endpoint. Equal denotation is
not shared incidence, and arbitrary restriction is not observation by a
subcomplex.

## 8. Branch transport as an independent coefficient field

The root-sheet carrier has states \((k,s)\) with \(k\in\mathbb Z/8\) and
\(s\in\mathbb Z/2\). Simultaneous deck transport commutes with the occurrence
diagonal, but the EML value transforms affinely.

### Theorem 12.8.1 — bounded affine branch-diagonal equivariance

Writing

\[
y_{k,s}=\exp\!\left(\frac{\pi i(k+8s)}8\right),
\qquad
L_{k,s}=\frac{\pi i(k+8s)}8,
\tag{12.21}
\]

deck transport satisfies

\[
L(\tau y)-L(y)=(1-2s)\pi i.
\tag{12.22}
\]

For \(h_s(y)=e^y-L_s(y)\), the exact transported value is

\[
T_s(z)=z+e^{-y}-e^y-(1-2s)\pi i.
\tag{12.23}
\]

The derivative of this correction transports first jets on the supplied
finite local system, and applying the deck action twice is the identity.

### Boundary 12.8.2

Deck transport on only one occurrence leaves the diagonal. Its value differs
from the shared deck partner by \(\pm\pi i\), while all tested first tangents
agree. Locally constant branch data is invisible to first differentiation.
At the discriminant the relation remains algebraically meaningful while the
cover, lifted logarithm, EML chart, and first jet fail.

Branch transport is therefore a candidate coefficient/local-system
decoration for base change, not a consequence of Theorem 12.6.2.

## 9. Additive ETP proof repair

Work 210 adds one declared cell for the literal E46 Peiffer pair without
modifying the Work-126 inventory. On the four-boundary Work-197 basis, the
proof boundary matrix gains one unit column.

### Proposition 12.9.1 — one repair, one killed class

After adding the Peiffer constructor,

\[
\operatorname{coker}(\partial_{\rm proof})\cong\mathbb Z^2,
\tag{12.24}
\]

down from \(\mathbb Z^3\). The Peiffer class vanishes; the native square and
triangle remain independent basis classes, and the native patch class
`(-1,1)` remains nonzero.

The constructor checks path digests, traces, signatures, and orientation. It
is not an endpoint factory or a general interchange scheme.

This gives object-per-dimension a concrete proof-relevant instance: one
supplied 2-cell relates two 1-dimensional derivation paths and changes one
relative module class.

## 10. Factor and conormal information

Let

\[
p_f=x_Ly+x_Rz,
\qquad
I=(\delta),
\qquad
\delta=x_R-x_L.
\tag{12.25}
\]

### Proposition 12.10.1 — COPY normal direction

The COPY ideal is a coordinate prime and

\[
I/I^2\cong\mathbb Z[x,y,z]\,[\delta]
\tag{12.26}
\]

is free of rank one. The two projection errors have conormal classes

\[
[p_f-x_L(y+z)]=z[\delta],
\qquad
[p_f-x_R(y+z)]=-y[\delta].
\tag{12.27}
\]

Over \(\mathbb F_3\), their joint response recovers \((y,z)\) but not the
shared value \(x\). The factor subdivision fixes all of (12.25)–(12.27)
through its explicit boundary algebra map.

### Boundary 12.10.2

Coefficient-labelled Newton support modulo 3 separates both previous coarse
collisions. Adding modulo 5 refines it further. New exact collisions occur at
coefficients 7 and 31. A useful factor observer need not be complete, and
chain transport alone does not manufacture one.

## 11. Typed target-specific extraction

One guarded EML certificate represents the same value and first derivative
in displayed and shared resolutions. Their resource vectors are

\[
(3,0),\qquad(2,1)
\tag{12.28}
\]

for primitive cells and fanout materializations.

### Proposition 12.11.1 — interface before cost

A compute-dominant algebra chooses the shared resolution, while a
fanout-dominant algebra chooses the displayed resolution. Neither vector
Pareto-dominates the other. An occurrence-audit query rejects the shared
resolution before costing because it lacks the occurrence difference and
diamond fields.

Thus extraction has the order

\[
\boxed{
\text{exact semantic class}
\longrightarrow
\text{typed-interface filter}
\longrightarrow
\text{declared-cost minimization}.}
\tag{12.29}
\]

A bounded e-graph reaches the same scalar normal form but does not carry the
cellular kernel in that encoding. This is complementary evidence, not a
superiority result.

## 12. What has unified

The campaign reveals four precise relations.

### 12.1 Fold is the common morphism

Factor COPY, EML sharing, HDAG realization, and occurrence release all retain
more meaning when represented as typed maps than when represented only by
their quotient values. Kernels and cones then become relative to that map.

### 12.2 Resolution is a presentation layer

Geometric subdivision and algebraic basis splitting are different operations
on different carriers. Both become comparable because they preserve a fold
square with sufficient vertical data. This is the first theorem-level bridge
between factor and EML presentations.

### 12.3 Interaction is gluing, not repetition

The indexed family shows that local fold squares can share boundaries and
generate topology. Closure makes finite observation lawful. This connects
the chain theorem to the complex's incidence geometry rather than merely to
a family of independent examples.

### 12.4 Decorations measure different failures

Branch cocycles, proof cokernels, conormal modules, modular collisions, and
cost frontiers answer different transport questions. They can attach to one
square, but no one of them substitutes for another.

## 13. Object-per-dimension after base change

Object-per-dimension gains real traction in a revised form.

A 0-cell may carry a state or coefficient. A 1-cell may carry a transition,
rewrite, or chain generator. A 2-cell may carry a supplied relation among
boundary paths or maps: an occurrence diamond, a Peiffer constructor, a fold
square, or a homotopy witness. A 3-cell may carry coherence among such
relations. Rank skips and mixed polygonal cells remain admissible.

The governing distinction is

\[
\boxed{
\text{dimension}=\text{level of relation},
\qquad
\text{decoration}=\text{mathematical meaning}.}
\tag{12.30}
\]

The mapping-cone sign in (12.17) is particularly suggestive: arranging a
comparison as a higher relation changes the algebra through suspension and
orientation. Geometry is not merely a drawing of syntax; it controls how
relative data compose.

## 14. Consequences toward a global theory

Theory 12 advances the global program significantly in five ways.

First, the atlas now contains a generic theorem over all finite free integral
chain complexes, not only a shared pattern between examples.

Second, that theorem has two genuinely different witnesses. The common core
is therefore resolution transport, not a hidden preference for subdivision
or EML syntax.

Third, interaction is represented by literal shared incidence and can be
observed lazily. This joins symbolic scaling to topology without
materializing the ambient family.

Fourth, the theorem explains which data are structural. Forward and collapse
squares, explicit equivalences, fold-compatible homotopies, closure, and the
cone suspension sign are all load-bearing.

Fifth, the unpromoted lanes have become clearer rather than weaker. Branch
transport is affine and local-system valued; ETP repair is additive and
proof-relevant; factor information splits into global fingerprints and local
normal response; extraction is interface- and target-relative.

The remaining global gap is now coherence. Theory 12 transports relative
objects through strict squares and compatible retracts. It does not yet
transport every decoration through squares that commute only up to chosen
higher cells, nor compose those higher cells coherently.

## 15. Transfer to Work2 and HDAG fold theory

Theorem 12.6 supplies a direct template for the other project's fold
structures.

Given a discrete lineage complex and a transition-cell resolution of the same
HDAG fold, construct vertical chain maps and ask whether their fold square is
strict, homotopy-commutative, or obstructed. If it is strict with explicit
equivalence data, kernels and cones transport by Theorem 12.6. If it is only
homotopy-commutative, the square defect itself identifies the next required
2-cell.

This can clarify whether the previously observed rank-34 cone belongs to the
discrete resolution, survives transition cells, or maps to a separately
typed history obstruction. The theorem does not answer that question without
the comparison maps.

Conversely, HDAG lineage coherence suggests the correct next structure here:
comparison squares should have composable witnesses, and independent squares
should carry higher commutation cells rather than duplicated rewrite
sequences.

## 16. Highest-value successor campaign

The next campaign should study **coherent decorated base change**.

### 16.1 Homotopy-commuting square

Replace (12.8) by a specified degree-one map \(Q\) satisfying

\[
GR-SF=dQ+Qd.
\tag{12.31}
\]

Derive and test the corrected mapping-cone map with \(Q\) as an off-diagonal
block. Find the minimal conditions under which it is an equivalence.

### 16.2 Composition and higher coherence

Compose two corrected squares. Compare direct and composite corrections and
measure their difference by a 3-cell or secondary homotopy. Use an ETP
Peiffer cell and an HDAG lineage square as independent witnesses if possible.

### 16.3 Decorated coefficient transport

Test three orthogonal decorations:

* branch local systems and affine \(\pi i\) cocycles;
* COPY conormal modules and coefficient-residue factor data;
* proof-boundary modules and declared constructors.

The target is a typed transport condition for each, not one common coefficient
ontology.

### 16.4 Indexed descent

Compare overlapping closed observations, intersections, and unions. Test a
Beck–Chevalley or Fubini square and ask whether objectwise base change descends
to the symbolic family without ambient materialization.

### 16.5 Target-aware realization

Retain exact semantics and higher certificates while extracting under two
declared resource algebras. Test whether coherence information compresses
independent rewrites better than a bounded term-only baseline.

This campaign would directly probe whether higher-dimensional arrangement is
the computational and mathematical essence of the complex.

## 17. Retained nonclaims

Theory 12 does not assert:

* that semantic equality supplies a chain map or square;
* that terminal agreement supplies interface compatibility;
* that every quasi-isomorphism is an explicit deformation retract;
* that a commuting square transports cones without vertical hypotheses;
* that every homotopy-commuting square already has a corrected cone theorem;
* that kernels or cones are independent of a chosen fold presentation;
* that acyclic kernels preserve occurrence information;
* that the factor and EML semantic carriers are isomorphic;
* that the positivity guard or branch sheets can be erased;
* that first jets recover locally constant branch data;
* that the finite root model is a global analytic sheaf;
* that one Peiffer constructor supplies native square, triangle, or 3-cells;
* that proof cells follow from chain homotopies;
* that the COPY ideal follows from topology;
* that conormal response or modular Newton data determines factorization;
* that a target-specific extraction winner is canonical mathematics;
* that an e-graph and a cellular resolution subsume one another;
* that finite closed observation constructs a global indexed fibration;
* that arbitrary reindexing preserves cyclic incidence;
* that the Work2/HDAG complexes already satisfy the base-change hypotheses;
* that dimension globally names one operation;
* that every higher cell is a chain homotopy or proof constructor;
* that all decorations belong to one coefficient theory; or
* that Theory 12 is a final double category, stack, operad, compiler IR, or
  ontology.

Every excluded claim has a concrete failure or a named missing datum. None is
frozen as permanently impossible.

## 18. Final governing statement

Theory 11 found a common diagonal fold. Theory 12 finds the first general law
for changing its cellular presentation:

\[
\boxed{
\begin{array}{c}
\text{typed fold square}\\
+\text{ explicit vertical equivalence}\\
+\text{ compatible homotopy/closure data}
\end{array}
\Longrightarrow
\begin{array}{c}
\text{kernel transport}\\
+\text{ cone transport}\\
+\text{ lazy interacting instances}.
\end{array}}
\tag{12.32}
\]

The branch, proof, factor, observer, Work2, and HDAG lines now surround this
theorem as typed coefficient and coherence problems. That is stronger than
adjacency and safer than identification.

The next discovery should come from letting a higher comparison cell correct
a noncommuting square and then asking how those corrections compose. This is
where object-per-dimension, ETP, fold, topology, and resolution transport can
meet without losing their distinct meanings.
