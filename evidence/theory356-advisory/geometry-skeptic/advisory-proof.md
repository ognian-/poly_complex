# Theory356 independent geometry skeptic packet

Advisory reconstruction only. `automatic_promotions=0`. No authoritative repository file was edited. The construction reviewed is bounded to the literal Theory329 receiver and its q1 residual; neither agent agreement nor source import is a promotion boundary.

## Pins, checks, and adjudication

Repository baseline observed: `9982cc20a3544dde6f7e84f5b74e48cdcbd57c6c`.
Receiver: `theory329-scroll-receiver.json`, SHA256 `52136f8d117b00f4398deafb2b879514986c0532301fab64cec8e523fe8aebaf`.
Reviewed inputs: `/tmp/theory356-cubic/producer-proof.md`, `residual_scroll.py`, `residual-scroll-evidence.json`, and `producer-contract.json`; the literal receiver, original Theory329 scroll proof, SETUP.md, and current Theory356 scope.

**Scoped result:** the additional scroll R is an actual smooth, irreducible, saturated, proper surface on this exact cubic. The residual scheme is S union R with coefficient one, and the integral Chow identity `[R]=2h²−[S]` follows. The negative S.R is a refined intersection number of surfaces sharing a curve. There is no rank growth or Hodge exhaustion conclusion.

Independent execution used the current `sage` wrapper, consistent with the producer's observed Sage10.9 environment rather than silently treating SETUP.md's historical10.7 as current. `independent_exact.py` uses a five-variable lex ring rather than the producer's six-variable degrevlex ring, independently computes both colons, the intersection, explicit saturation, and the toric parametrization kernel by elimination. Every assertion passed; see `independent-exact-receipt.json`.

**Correction/guard:** the producer's characteristic3 coordinate guard is sufficient for its linear automorphism alone. It is not sufficient for the reduced two-component intersection-curve claims: characteristic2 gives `D=u(s+t)²`. Restrict the complete geometric packet to QQ/C. Any positive-characteristic extension needs separate smoothness and curve guards, including 2 and3 invertible for this discriminant12 argument.

## Literal inclusion and standard scroll, independently reconstructed

In x5=0 write a=x0,b=x1,c=x2,d=x3,e=x4 and

`q=ac−b²`, `q2=ae−bd`, `q3=be−cd`,

`l1=a+2c−e`, `l2=−b−2c+d−2e`, `l3=a−2b+2c−2d+e`,

`A=a l2+b l3`, `B=b l2+c l3`.

Reparsing the complete receiver coefficient string and specializing x5=0 gives literally `F0=l1 q+e A−d B`. The full receiver's x5 coefficients give `F=l1 q+e A−d B+x5(q+2q2−q3+Q)`. Thus `(x5,q,A,B)` contains F scheme-theoretically, with no family/generic substitution.

Set y=(a,b,c,−l3,l2). Its matrix determinant is −3, so over QQ and C it is a P4 automorphism. The three quadrics become exactly

`y0y2−y1²`, `y0y4−y1y3`, `y1y4−y2y3`.

Their quotient on D(y0) is QQ[y0,y0^-1,y1,y3], since y2=y1²/y0 and y4=y1y3/y0. On D(y2), solve y0=y1²/y2 and y3=y1y4/y2. On D(y3), solve y1=y0y4/y3 and y2=y0y4²/y3². On D(y4), solve y1=y2y3/y4 and y0=y2y3²/y4². These four smooth three-dimensional cone charts cover Proj: their simultaneous vanishing forces y1=0. They contain the directrix boundary. They are irreducible and have common nonempty overlaps (all y_i=1 is a point in all four), so their union is irreducible. Proj is a smooth surface.

The parametrization `y=(v s²,v st,v t²,u s,u t)` is weighted by the bundle P(O(2) direct-sum O(1)), hence gives F1. It is not an unweighted map from P1 times P1. I independently eliminated u,v,s,t from the five parametrization equations in a nine-variable lex polynomial ring. The elimination kernel equals exactly the displayed minor ideal. Because the target polynomial ring is a domain, this kernel is prime. This is a direct prime certificate independent of a Cohen–Macaulay-to-reduced inference. A homogeneous prime distinct from the irrelevant ideal is saturated; direct ideal saturation also passed. The quotient Hilbert polynomial is `3t²/2+5t/2+1`, so degree3.

For completeness the two Hilbert–Burch columns are `(y4,−y2,y1)` and `(y3,−y1,y0)`. Their minors recover the quadrics up to the necessary signs, and height2 gives the resolution `0→P(−3)^2→P(−2)^3→P→P/I→0`. Thus there is no embedded cone-origin component. The exact parametrization kernel already settles primeness without assuming this last step.

The two points in the reviewed packet independently distinguish the surfaces: `[3:0:0:2:1:0]` lies on R and has q2=3, while `[0:0:1:0:0:0]` lies on S and has B=2. Projectivity gives properness over QQ and C. Smoothness of the containing literal X and the original Gram are inherited written, receiver-pinned geometric inputs; this reconstruction did not unnecessarily replay the old gradient certificate.

## Complete intersection and multiplicities

q=ac−b² is irreducible in QQ[a,b,c,d,e]. For example it is primitive linear in a over QQ[b,c,d,e], and an attempted factor forces c to divide b², which it does not. At `[a:b:c:d:e]=[1:0:0:0:1]`, q=0 and F0=−2. Therefore F0 is nonzero modulo q and `(q,F0)` is a regular sequence. Its quotient is Cohen–Macaulay, dimension3 on the affine cone and degree2 times3=6.

It contains distinct prime surface components S and R, both of degree3. The degree is the sum of positive generic lengths times the component degrees. The two known components already require degree at least6. Thus both generic lengths are1 and no further top-dimensional component exists. Cohen–Macaulayness/unmixedness excludes embedded components, and generic reduction together with S1 implies reduction. This proves the complete intersection is exactly the reduced union. The cone's Cohen–Macaulay quotient of dimension3 also excludes irrelevant torsion, so the argument is an equality of homogeneous schemes, not merely support equality in Proj.

Independent exact arithmetic confirms `I_Y=I_S intersection I_R`, `I_Y:I_S=I_R`, and `I_Y:I_R=I_S`. Hilbert polynomials are `3t²/2+5t/2+1` for each scroll and `3t²+2` for Y. No multiplicity, saturation, or reduced-support replacement is omitted.

## Integral cycle relation and excess curve

Inside the smooth fourfold X, x5=0 is a Cartier hyperplane of class h. Its quadric section q=0 has class2h and cuts properly: Y has dimension2. Therefore its intersection cycle is `2h²=[Y]`. The multiplicity-one proof gives `[Y]=[S]+[R]`, hence `[R]=2h²−[S]` already in integral CH²(X).

With the inherited receiver-local Gram `[[3,3],[3,7]]`, this yields h².R=3, S.R=−1, R²=7. There is also an independent self-intersection derivation. On F1, H=e+2f and K=−2e−3f, with H²=3, HK=−5, K²=8, c2(TF1)=4. From the two smooth normal sequences,

`c2(N(R/X))=6H²+3HK+K²−c2(TR)=18−15+8−4=7`.

The complex orientation fixes the topological self-intersection sign. R−h² is the opposite primitive direction to S−h², not an additional direction.

On S's original weighted parametrization, direct substitution gives A=v s D and B=v t D where

`D=u(s²−4st+t²)+2v t²(t−2s)`.

Since s,t have no common zero on P1, the scheme intersection ideal on S is locally `(vD)`. v=0 is the directrix e. The two fibre-linear coefficient polynomials of D have no common base zero over C: t=0 and t=2s are the only zeros of the second, and the first is respectively s² and −3s². Thus D=0 is a section C isomorphic to P1, with class e+3f and degree4. Its meeting with e is at the two distinct roots of s²−4st+t², discriminant12, over QQ(sqrt(3)); the intersection is transverse there. Hence e+C is a reduced nodal anticanonical divisor `2e+3f=−K_S`, degree5 and arithmetic genus1. Its polynomial is5t, agreeing with `P_S+P_R−P_Y`.

The shared curve makes the surfaces' meeting nonproper in X. S.R=−1 is their refined intersection pairing; it is not a negative count of isolated points. Because e+C is nodal, one should also avoid claiming a single everywhere-clean excess line-bundle formula without checking its clean-intersection hypotheses. The Chow relation is the rigorous calculation used here.

## Original-poly affine cube cover

Let `Xaff={1+sum_{i=1}^4 z_i³=0} inside (C*)^4`, `Yaff={1+sum_{i=1}^4 w_i=0} inside (C*)^4`, and p(z)=(z_i³).

Both are smooth complex dimension3: the defining derivatives are respectively 3z_i² and1, all nonzero in the torus. The coordinate cube map on (C*)^4 is finite étale with degree3^4=81 and deck group mu3^4. Algebraically, its base change to Yaff is the monic algebra

`B[z1,z2,z3,z4]/(z_i³−w_i)` over `B=C[w_i,w_i^-1]/(1+sum w_i)`.

The 81 monomials with each exponent in{0,1,2} form a B-basis; z_i are automatically invertible. The relative derivatives 3z_i² are units, so the base change p:Xaff→Yaff is finite étale of rank81. This proves the actual receiver property, not only a topological candidate.

Eliminating w4 identifies Yaff with C³ minus the four affine hyperplanes w1=0,w2=0,w3=0,1+w1+w2+w3=0. Every k≤3 of them meets in codimension k: all triples have independent normals, and their intersection points are respectively (0,0,0),(0,0,−1),(0,−1,0),(−1,0,0). All four have empty intersection. Thus this is exactly a general-position arrangement, rather than an unchecked genericity claim.

Define positive meridians by winding one w_i positively once. Such loops can be made explicit: keep two other coordinates1, take w_i=epsilon exp(2pi it), and choose the remaining coordinate −3−w_i, with 0<epsilon<3. The compensating coordinate has zero winding and stays nonzero. Paths to a common basepoint only conjugate loops and do not alter winding. These loops' cube-cover monodromies multiply exactly the respective z_i by exp(2pi i/3). They generate all mu3^4. The regular cover is therefore connected: the monodromy action is transitive on every fibre. Connectedness here is elementary and does not require Hattori.

For the fundamental-group identification, import only Hattori's general-position homotopy theorem as explicitly stated in Papadima–Suciu, section1.1, printed page2, [arXiv math/0002251v4](https://arxiv.org/pdf/math/0002251v4). The inspected statement gives the complement the homotopy type of the three-skeleton of the minimal four-torus and pi1=Z4. It is a source-scoped imported theorem, not a new proof or a proof of an arbitrary arrangement assertion. The original Hattori repository landing page was located at https://repository.dl.itc.u-tokyo.ac.jp/records/39761 but returned429; I did not claim to read its original proof.

Since pi1(Yaff) is abelian free rank4, the winding homomorphism to Z4, which sends the explicit four meridians to the standard basis, is an isomorphism. With this marking, p_*pi1(Xaff) is exactly the kernel of reduction modulo3, namely3Z4. This statement retains positive orientations and the coordinate deck generators. It is stronger than saying the abstract groups of both spaces happen to be Z4.

## What the imported model yields, and what remains open

Let K=(R4/Z4)^(3), with the minimal product-circle cubulation, and let K3 be its pullback to R4/(3Z4). Cover classification lifts a suitable meridian-marked homotopy equivalence Yaff≃K to a deck-marked equivalence Xaff≃K3. At the level of existence, any unwanted GL4(Z) marking can be corrected: K is homotopy equivalent to a punctured four-torus, and a linear torus automorphism preserving the puncture realizes the required GL4(Z) change. This is an existence argument; it is not an implemented affine/native chain map or a retained unique choice.

The abstract K3 has cell counts (81,324,486,324). `abstract_cover_exact.py` independently reconstructs its oriented cubical matrices, checks d²=0, and computes ranks (80,240,240). Thus its Betti numbers, and by homotopy those of Xaff, are(1,4,6,84), Euler characteristic−81. Integral torsion-freeness follows separately from the pair (full covering torus,K3): C4 of the pair is Z81, all other relative groups are zero, and the injection H4(T4cover)=Z sends the orientation class to the primitive vector(1,...,1). The resulting exact sequence is

`0→Z80→H3(K3;Z)→Z4→0`.

It splits as abelian groups but the splitting is not canonical. H1 and H2 are Z4 and Z6. The 81 ambient four-cells are used only to explain these extra80 top-homology classes. They are not cells in K3 or a newly supplied native C4. Adding them would change H3 from rank84 to4 and Euler characteristic from−81 to0.

The abstract projection K3→K has integral homology images3Z4,9Z6,27Z4 in degrees1,2,3, respectively. This follows from the coordinate threefold circle covers and the exterior powers of H1 on the full torus; H3(K3) surjects onto full-cover-torus H3, while the extra80 ambient-boundary classes map to zero. The exact script checks the cellular projection commutes with boundaries; these integral image claims use the written subtorus argument, not rational ranks alone.

A sharper marked integral warning is available. Write D=(Z/3)^4 and N=sum_{g in D} g. As D-modules the extra80 classes are Z[D]/ZN, in an exact sequence

`0→Z[D]/ZN→H3(K3;Z)→Z4→0`.

This sequence does not split D-equivariantly over Z: an invariant 3-cycle must have equal coefficients on all 81 cells for a fixed missing coordinate, and maps to three times the corresponding full-cover-torus 3-class. Thus the invariants map to3Z4, not all Z4. A rational eigenspace split must not be cast as an integral marked split.

The actual logarithmic forms do yield a limited period statement independent of a chain adapter: `p^*dlog(w_i)=3dlog(z_i)`. With normalization by2pi i, their degree1 periods record the retained meridians; on a lifted triple meridian the z_i-form has period1. Their wedge products provide the analogous coordinate cohomology scaling. This does not construct all general top-degree period representatives, a bounding chain for arbitrary cycles, an integral native cellular map, a metric comparison, or distortion/norm estimates. The affine variety is noncompact; the Hattori equivalence is homotopical, not an algebraic isomorphism, isometry, deformation model with specified norms, or identification with the pinned cubic fourfold.

## Cheapest hostile controls and remaining frontier

1. Retain the literal wrong-A-sign and changed-F point checks already supplied; their values2 and27 reject those proposed inclusions.
2. Reject independent-rank promotion: (1,0),(0,1),(2,−1) have rank2.
3. Reject characteristic2 curve transfer even though3 is invertible: D=u(s+t)².
4. Reject degree27 for the cube cover: four independently cubed coordinates give degree81.
5. Reject abstract-unmarked group equality as the cover comparison: the winding marking must send the image subgroup to3Z4, and coordinate generator orientation must remain explicit.
6. Reject a full-torus C4 insertion into the affine skeletal receiver: b3 would become4 instead of84 and chi0 instead of−81.
7. Reject integral D-equivariant splitting from character diagonalization: the invariant-image calculation above is a direct obstruction.
8. Reject smooth/topological transport as algebraic, metric, or general period transport without the missing port.

Residual producer debt is a class outside the already proved V on the exact cubic, or separate exact target-membership inputs; this single q1 construction provides no all-producers obstruction. Affine comparison debt is a concrete retained-choice native integral chain equivalence, with appropriate metric/norm and general-period ports where requested. The verified cover and abstract model give actual inputs to that successor task; they do not close it by ontology or by source proximity.
