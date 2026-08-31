# Theory 36 — nested relative and Peiffer coherence

Status: Work 524 theorem synthesis. Date: 2026-08-31.

## 1. The advance over Theory 35

Theory 35 showed that one acyclic fold may cross a based relator and one
literal 3-shell.  Theory 36 establishes two further layers:

\[
\boxed{
\text{relative coherence composes across nested folds}}
\tag{36.1}
\]

and

\[
\boxed{
\text{rooted presentation morphisms transport Peiffer action}.}
\tag{36.2}
\]

These are complementary.  The first is an interchange theorem for supplied
relations and their chain shadows.  The second is a functorial theorem in the
free pre-crossed/crossed-module layer.  Their common mechanism is preservation
of based product, inverse, boundary, whiskering and action.

The ordinary chain complex does not contain enough information to state the
second theorem.  This failure is observed exactly: a valid Peiffer word and
an invalid naïve face commutator can have the same zero ordinary column.

## 2. The minimal carrier

Use three objects and two ordered forest edges

\[
u\xrightarrow{f}m\xrightarrow{g}r.
\tag{36.3}
\]

Loops \(a,b,x\) are based at \(u,m,r\), and \(t,z\) are based at the root.
The seven face relators are

\[
\begin{aligned}
A&=a,&B&=b,&X&=x,&T&=t^2,\\
R&=fbf^{-1}a^{-1},&
S&=gxg^{-1}b^{-1},&
D&=fgxg^{-1}f^{-1}a^{-1}.
\end{aligned}
\tag{36.4}
\]

Three literal 3-cells have shells

\[
\begin{aligned}
C_{ab}&=R A(fBf^{-1})^{-1},\\
C_{bx}&=S B(gXg^{-1})^{-1},\\
C_{\mathrm{composite}}&=D R^{-1}(fSf^{-1})^{-1}.
\end{aligned}
\tag{36.5}
\]

Every expanded shell freely reduces at its recorded base.  The first two
encode adjacent relation transport; the third compares their composite with
the direct relation \(D\).

A fourth 3-cell uses

\[
P=R,
\qquad Q={}^{f}S
\tag{36.6}
\]

to record the Peiffer word

\[
\langle P,Q\rangle
=PQP^{-1}({}^{\partial P}Q)^{-1}.
\tag{36.7}
\]

The finite carrier has

\[
(|K_0|,|K_1|,|K_2|,|K_3|)=(3,7,7,4).
\tag{36.8}
\]

Its surviving presentation is

\[
\pi_1K
\cong\langle t,z\mid t^2\rangle
\cong\mathbb Z/2*\mathbb Z.
\tag{36.9}
\]

## 3. Two species of dimension-three evidence

The additive v2 format makes a strict distinction.

### Literal shell

An ordered signed collection \((F_i,\epsilon_i,w_i)\) is literal when

\[
\prod_i w_i(\partial F_i)^{\epsilon_i}w_i^{-1}
\tag{36.10}
\]

freely reduces to the empty based edge word.

### Peiffer certificate

Two positive based relation occurrences determine the four tokens in
(36.7).  The validator requires:

1. nonempty free normal form in the alphabet of based face occurrences;
2. empty boundary in the based free edge group;
3. zero ordinary face linearization; and
4. the frozen left-action/free-pre-crossed-module quotient convention.

The four face tokens in (36.7) remain irreducible.  They become empty only
after the defining rewrite

\[
PQP^{-1}\longmapsto{}^{\partial P}Q
\tag{36.11}
\]

in the Peiffer quotient, followed by free cancellation.

Thus object-per-dimension has acquired a real internal stratification:

~~~text
dimension 3, literal     supplied fixture-specific dependency;
dimension 3, Peiffer     universal action coherence of relation generators.
~~~

Dimension records relation degree.  Decoration records the kind of relation.
Neither alone replaces the other.

## 4. Nested rooted quotient

Let \(q_f\) collapse \(f\), \(q_g\) collapse the remaining \(g\), and
\(q_{fg}\) collapse the full forest directly.  After canonical root
identification,

\[
\boxed{q_gq_f=q_{fg}}
\tag{36.12}
\]

on every path, face word, literal shell and Peiffer token before reduction.

At the middle stage,

\[
R=ba^{-1},\qquad
S=gxg^{-1}b^{-1},\qquad
D=gxg^{-1}a^{-1}.
\tag{36.13}
\]

At the root,

\[
R=ba^{-1},\qquad S=xb^{-1},\qquad D=xa^{-1}.
\tag{36.14}
\]

At all three stages, \(D\) is the reduced product of the properly whiskered
\(S\) followed by \(R\).

The root section is

\[
\begin{aligned}
a&\mapsto g^{-1}f^{-1}afg,&
b&\mapsto g^{-1}bg,\\
t&\mapsto t,&x&\mapsto x,&z&\mapsto z.
\end{aligned}
\tag{36.15}
\]

Sectioning every quotient face gives its source relator conjugated from its
recorded base to the root by the unique forest path.

## 5. Peiffer transport theorem

Let \(q\) be a morphism of based presentations which preserves relation
generators, boundary and left base-group action.  Then

\[
\begin{aligned}
q(\langle P,Q\rangle)
&=q(P)q(Q)q(P)^{-1}
  q({}^{\partial P}Q)^{-1}\\
&=q(P)q(Q)q(P)^{-1}
  ({}^{\partial q(P)}q(Q))^{-1}\\
&=\langle q(P),q(Q)\rangle.
\end{aligned}
\tag{36.16}
\]

Therefore \(q\) descends from the free pre-crossed modules to their Peiffer
quotients.  Acting simultaneously by a base-group element acts on the entire
Peiffer word, so the construction is base-action equivariant.

This theorem is more general than the finite fixture.  It is also carefully
bounded: it does not assert that the fixture is a complete crossed resolution
or that (36.7) represents a nonzero \(\pi_2\) class.  Peiffer elements are the
structural elements killed when passing to a crossed module.

## 6. Integral relation module

In edge order `a,b,f,g,t,x,z`, face order `A,B,D,R,S,T,X`, and 3-cell order
`C_ab,C_bx,C_composite,P_RS`,

\[
\operatorname{rank}(d_1,d_2,d_3)=(2,4,3),
\qquad d_1d_2=d_2d_3=0.
\tag{36.17}
\]

The three literal columns are

\[
A-B+R,qquad B+S-X,qquad D-R-S.
\tag{36.18}
\]

They are independent and span all of \(\ker d_2\).  Their sum is

\[
A+D-X,
\tag{36.19}
\]

the boundary of the derived direct shell

\[
D A((fg)X(fg)^{-1})^{-1}.
\tag{36.20}
\]

The Peiffer column is zero.  The rational profile is

\[
(H_3,H_2,H_1,H_0)=(1,0,1,1).
\tag{36.21}
\]

Smith invariants `(1,1,1,2)` give

\[
H_1\cong\mathbb Z\oplus\mathbb Z/2,
\quad H_2=0,
\quad H_3\cong\mathbb Z
\tag{36.22}
\]

for the typed ordinary shadow.  The \(H_3\) generator records a zero-column
3-cell, not its Peiffer pair or action.

Deleting the composite literal cell reopens one rational \(H_2\) direction.
Deleting the Peiffer cell instead removes \(H_3\) without changing \(H_2\).
Over \(\mathbb F_2\), the torsion face vanishes and the profile becomes
`(1,1,2,1)`.

## 7. Composable contractions

The ordinary quotient maps admit special contractions through degree three.
With

\[
1-iq=dh+hd,
\tag{36.23}
\]

the nonzero homotopies are

\[
h_f(u)=-f,qquad
h_g(m)=-g,qquad
h_{fg}(u)=-f-g,qquad
h_{fg}(m)=-g.
\tag{36.24}
\]

They compose exactly:

\[
\boxed{h_{fg}=h_f+i_fh_gq_f.}
\tag{36.25}
\]

Thus staged/direct equivalence is a chain-homotopy theorem, not only equality
of reduced words.

## 8. Nested right-Fox composition

Use column fibers, left path action and the right suffix Fox derivative.  Let
\(F\) and \(G\) be the transports along \(f\) and \(g\).  Pulling the rooted
Fox complex back through the composed tree frames gives

\[
\begin{array}{c|ccc}
C_{ab}&A&B&R\\[-2mm]
&I&-F&I
\end{array},
\qquad
\begin{array}{c|ccc}
C_{bx}&B&S&X\\[-2mm]
&I&I&-G
\end{array},
\tag{36.26}
\]

and

\[
\begin{array}{c|ccc}
C_{\mathrm{composite}}&D&R&S\\[-2mm]
&I&-I&-F.
\end{array}
\tag{36.27}
\]

The middle-based cell must be transported to the leaf input fiber.  The
twisted interchange formula is

\[
\boxed{
C_{\mathrm{direct}}
=C_{ab}+C_{bx}\circ F+C_{\mathrm{composite}}.}
\tag{36.28}
\]

All intermediate blocks cancel, leaving

\[
C_{\mathrm{direct}}=(A:I,D:I,X:-GF).
\tag{36.29}
\]

For noncommuting \(F,G\), substituting \(-FG\) breaks \(d_2d_3=0\).  An
inverse Peiffer whisker likewise breaks the chain law.  Omitting the middle
\(F\) reveals a subtler limit: the resulting untyped combination can remain a
cycle while differing from (36.29).  Chain closure is therefore necessary
but not sufficient for typed composability.

All stagewise/direct chain maps compose.  Fold-frame, face-base and
orientation changes are exact changes of basis.  Raw matrices are
presentation data; ordered path multiplication remains invariantly
constrained.

## 9. Adapter consequences

The root presentation is unchanged from Theory 35, but the raw source now has
two tree gauges.  For any group \(\Gamma\),

\[
\operatorname{Flat}_{\Gamma}(K)/\operatorname{Gauge}
\cong\{(Z,T):T^2=1\}/\Gamma.
\tag{36.30}
\]

The `S2,S3,S4` orbit counts remain `(4,7,23)`.  Raw source flat assignments
gain a factor \(|\Gamma|^2\) from the two tree transports.

For additive \(A\),

\[
\operatorname{Hom}(\pi_1K,A)\cong A\times A[2].
\tag{36.31}
\]

For \(A=\mathbb Z/n\), character counts are `(4,3,8,5,12)` for
`n=2,...,6`; raw source cocycle counts are `(16,27,128,125,432)`.

The exact adapter readings are:

- ETP and ordered roots admit a flat transitive nonabelian \(S_3\) action;
- EML/action periods retain `z`, while the `f,g` periods are vertex-exact;
- rational factor units may use \(F=5,G=7,t=-1,z=2\);
- \(v_2(z)=1\) survives, while valuations forget the torsion sign;
- factor products forget slots, and symmetric polynomials forget root order;
- the crossed module detects the acted Peiffer word which ordinary and flat
  twisted zero columns cannot certify.

These form an observer poset with incomparable branches, not a single
decategorification ladder.

## 10. The four promoted theorems

The campaign promotes:

1. **NRC-1:** two-stage relative coherence transport;
2. **NRC-2:** adjacent-shell interchange;
3. **NRC-3:** Peiffer transport through rooted presentation morphisms;
4. **NRC-4:** nested right-Fox shell composition.

NRC-1 and NRC-3 are structural.  NRC-2 and NRC-4 require the adjacent
`R,S,D` pattern and, for NRC-4, a flat invertible coefficient system in the
frozen convention.

## 11. The emerging unified relation

The lineages now meet through a relation tower:

~~~text
poly complex         stores the full typed incidence and provenance;
fold                 changes rooted presentation functorially;
factorization        instantiates unit transport and nonfaithful observers;
ETP                  reads invertible proof transport and supplied coherence;
EML/action           reads additive/deck characters of surviving loops;
object-per-dimension records relation degree;
crossed modules      supply the nonabelian action law at relation degree two;
right-Fox chains     linearize the tower in a chosen local system.
~~~

The unifying essence is not a common scalar or a common coefficient object.
It is the preservation of typed boundary and action under changes of rooted
presentation:

\[
\boxed{
\text{presentation morphism}
+\text{ based relation tower}
+\text{ typed observers}.}
\tag{36.32}
\]

This makes each lineage stronger in isolation.  Fold gains higher-relation
functoriality; the poly complex gains an algebraic 2-type layer; ETP gains a
distinction between supplied proof coherence and structural action; EML and
factor/root systems inherit nested gauge normalization; object-per-dimension
gains two observed species in dimension three.

## 12. Boundary of maturity

Fifty attacks found no failure inside the promoted hypotheses.  The most
important retained boundaries are:

- cycles require maximal forest plus residual holonomy;
- nonunits require directed relations or spans;
- nonflat systems require curvature/defect data;
- disconnected carriers require componentwise roots;
- a zero chain column does not certify a Peiffer law;
- a chain cycle does not determine its typed domain map;
- coefficient base change can reveal torsion absent rationally;
- no complete crossed resolution or nonzero homotopy group is yet computed.

Thirty-eight decisive claims were independently reconstructed from sealed
JSON using the standard library and no campaign modules.

## 13. Preferred successor frontier

The strongest next probe is an **identity-module and 2-type campaign**.
Theory 36 certifies the universal Peiffer laws which are killed in forming a
crossed module.  It has not yet exhibited a nonzero element of

\[
\ker\bigl(\partial_2:C(R)\to F(X)\bigr)
\tag{36.33}
\]

after imposing those laws.

The smallest promising seed is a redundant presentation such as

\[
\langle x\mid A:x,\ B:x\rangle,
\tag{36.34}
\]

whose presentation complex contains a spherical identity represented by
\(AB^{-1}\).  A high-value campaign should:

1. place the duplicate relators at different objects and transport them
   through a nested forest;
2. distinguish the nonzero identity-module class from universal Peiffer
   elements and from a merely zero ordinary column;
3. compute its Fox/universal-cover and crossed-module images;
4. attach or omit the corresponding 3-cell and measure the actual change of
   the 2-type;
5. test whether staged/direct transport continues one level higher;
6. retain a residual fold cycle and a nonunit arrow only as adjacent controls.

That campaign would move from structural coherence laws to a genuine
identity among relations which survives in the crossed module.  It is the
shortest route from the current unified theorem toward a computed algebraic
2-type.

> **Freeze evidence, not ontology.**
