# Theory 37 — Identity modules, polynomial fillers, and computed 2-types

Status: promoted synthesis after Works 525–536. Date: 2026-08-31.

## 1. Campaign question

Theory 36 separated literal relation dependencies from universal Peiffer
coherence, but it did not produce a nonzero identity among relations after
the Peiffer quotient.  The next question was therefore:

> Can a nested typed complex carry a genuine spherical identity, transport
> its full fundamental-group action, and then record how an actual 3-cell
> changes the represented 2-type?

The answer is yes on the first nontrivial redundant presentation.  Moreover,
allowing the filler to carry a Laurent polynomial reveals a direct relation
between factorization, monodromy, proof ambiguity, and higher homotopy.

## 2. Candidate, law, and filler are different data

The additive v3 format separates three notions:

~~~text
identity candidate  a boundary-cancelling word in face generators on a 2-skeleton;
structural law      a Peiffer identity already imposed by crossed-module semantics;
three-cell filler   a cell actually attached along a candidate.
~~~

This is not presentation pedantry.  A candidate may be a nonzero element of
`pi2`.  A Peiffer word is zero in every crossed module.  A filler explicitly
quotients the candidate from `pi2`.  Finally, absence of a filler differs
from attaching a cell by a nullhomotopic map: the latter can create `H3`
without changing the 2-type.

Thus the refined object-per-dimension rule is

\[
\boxed{
\text{dimension records relation degree, while species and attachment state
record what is asserted at that degree}.}
\tag{37.1}
\]

## 3. The nested redundant-relator carrier

The source carrier has three objects, four invertible topological edges, and
two faces:

\[
u\xrightarrow f m\xrightarrow g r,
\qquad h:u\longrightarrow r,
\qquad x:r\longrightarrow r,
\tag{37.2}
\]

\[
\partial A=fgxg^{-1}f^{-1},
\qquad
\partial B=gxg^{-1}.
\tag{37.3}
\]

The forest is `(f,g)` and `h` is the alternate route.  The spherical
candidate at `u` is

\[
\Sigma=A({}^{f}B)^{-1}.
\tag{37.4}
\]

Its expanded based edge word freely reduces to the identity, while its face
linearization is

\[
[\Sigma]_{C_2}=(1,-1).
\tag{37.5}
\]

No 3-cell is present in the open carrier.  The ordinary source matrices have
ranks `(2,1)` and rational profile

\[
(H_2,H_1,H_0)=(1,1,1).
\tag{37.6}
\]

The `H2` direction is `Sigma`; the `H1` direction comes from the independent
alternate route.  A directed nonunit `n:m->r` is retained only as an
adjacent control and is not inverted into the CW groupoid.

## 4. Survival beyond the Peiffer quotient

Boundary cancellation alone does not prove that `Sigma` is nonzero in the
free crossed module.  A concrete target supplies the missing certificate.
Let

\[
\partial:\mathbb Z^2\longrightarrow\mathbb Z,
\qquad \partial(a,b)=a+b,
\tag{37.7}
\]

with trivial action, and map

\[
x\mapsto1,\quad z\mapsto0,
\quad A\mapsto(1,0),\quad B\mapsto(0,1).
\tag{37.8}
\]

This is a crossed module because both groups are abelian and the action is
trivial.  Universal Peiffer words map to zero, whereas

\[
\Sigma\mapsto(1,-1)\ne0.
\tag{37.9}
\]

Therefore `Sigma` is not in the Peiffer subgroup.  It is the campaign's
first genuine identity among relations surviving structural crossed-module
coherence.

## 5. Nested transport including deck action

Collapsing `f` first turns both face boundaries into `g x g^-1` and sends
`Sigma` to `A B^-1` at `m`.  Collapsing `g` then sends both boundaries to
`x` at `r`.  Direct collapse of `{f,g}` produces the same typed data before
free reduction:

\[
q_gq_f(\Sigma)=q_{fg}(\Sigma)=AB^{-1}.
\tag{37.10}
\]

The residual rooted generator is

\[
z=[g^{-1}f^{-1}h]_r,
\tag{37.11}
\]

represented by `h` after collapse.  Transport commutes with the entire deck
orbit:

\[
q_gq_f(z^k\Sigma)=q_{fg}(z^k\Sigma)=h^k(AB^{-1})
\qquad(k\in\mathbb Z).
\tag{37.12}
\]

Changing roots conjugates the section by the unique tree path.  Reversing
the residual orientation induces the semilinear involution

\[
z\longmapsto z^{-1}.
\tag{37.13}
\]

An attack also showed that contracting `g` before `f` gives the same bare
typed quotient, provided path order is retained.  This is evidence for a
future order-independent forest theorem; coefficient composition must still
be treated pathwise rather than commuted.

## 6. Fox chains and the full identity module

At the root the presentation is

\[
P=\langle x,z\mid A:x,\ B:x\rangle,
\tag{37.14}
\]

so

\[
\pi_1P=\langle z\rangle\cong\mathbb Z,
\qquad R=\mathbb Z[z,z^{-1}].
\tag{37.15}
\]

Evaluated Fox differentiation gives

\[
d_1=\begin{pmatrix}0&z-1\end{pmatrix},
\qquad
d_2=\begin{pmatrix}1&1\\0&0\end{pmatrix}.
\tag{37.16}
\]

Since `R` is a domain,

\[
\ker d_2=R(1,-1)=R\Sigma,
\qquad
H_1(\widetilde X)=0.
\tag{37.17}
\]

The universal cover is simply connected, so Hurewicz identifies

\[
\boxed{\pi_2(X)=R\Sigma.}
\tag{37.18}
\]

At deck level `k`, the lifted faces `A_k` and `B_k` meet the same lifted
`x_k` edge, and `A_k-B_k` is the sphere `z^k Sigma`.  This makes the Laurent
module geometric rather than merely formal.

## 7. Open and unit-filled homotopy types

A unimodular 2-cell basis change replaces `B` by `Sigma=A-B`.  The pair
`(x,A)` then cancels, leaving

\[
X_{open}\simeq S^1\vee S^2.
\tag{37.19}
\]

Attaching one 3-cell along `Sigma` gives

\[
d_3=\binom{1}{-1}.
\tag{37.20}
\]

The remaining `(Sigma,C_Sigma)` pair cancels, and hence

\[
X_{filled}\simeq S^1.
\tag{37.21}
\]

The change is a computed algebraic 2-type change:

\[
(\pi_1,\pi_2,k)_{open}=(\mathbb Z,R,0),
\qquad
(\pi_1,\pi_2,k)_{filled}=(\mathbb Z,0,0).
\tag{37.22}
\]

The Postnikov class vanishes because the infinite cyclic group has
cohomological dimension one.

## 8. Polynomial fillers

The higher cell need not attach along one translate.  Let

\[
p(z)=\sum_k p_kz^k\in R
\tag{37.23}
\]

and attach along `p(z) Sigma`.  In the universal cover,

\[
d_3(q)=\binom{p q}{-p q}.
\tag{37.24}
\]

Therefore

\[
\boxed{
\pi_2(X_p)=R/(p),
\qquad
H_3(\widetilde X_p)=\operatorname{ann}_R(p),
\qquad
\pi_1(X_p)=\mathbb Z.}
\tag{37.25}
\]

For nonzero `p`, the cover `H3` vanishes.  Laurent units `+/-z^k` kill
`pi2`.  Nonunits retain structured alternatives:

\[
\begin{array}{c|c}
p&\pi_2(X_p)\\ \hline
2&R/(2)\\
z-1&R/(z-1)\cong\mathbb Z\text{ with trivial }z\text{-action}\\
z+1&R/(z+1)\cong\mathbb Z\text{ with sign }z\text{-action}\\
(z-1)^2&R/(z-1)^2\text{ with first-order unipotent depth}.
\end{array}
\tag{37.26}
\]

This is the first direct factorization-to-2-type law in the project:
prime factors and their multiplicities control the support and depth of the
remaining higher identity module.

An explicit null filler is a separate analytical control.  For `p=0`, it
leaves `pi2=R` but adds `H3=R`; the open carrier has no `C3` and no such
`H3`.  V3 deliberately rejects an empty attachment polynomial, so a later
format must add a typed null-filler state rather than conflate it with
absence.

## 9. Flat coefficient specialization

Let a finite-dimensional flat local system over a field send `z` to an
invertible operator `T`.  The chain complex specializes to

\[
d_1=\begin{pmatrix}0&T-I\end{pmatrix},
\quad
d_2=\begin{pmatrix}I&I\\0&0\end{pmatrix},
\quad
d_3=\binom{p(T)}{-p(T)}.
\tag{37.27}
\]

Consequently

\[
\boxed{
H_3=\ker p(T),\quad
H_2=\operatorname{coker}p(T),\quad
H_1=\ker(T-I),\quad
H_0=\operatorname{coker}(T-I).}
\tag{37.28}
\]

The attachment is now a spectral filter.  `z-1` detects fixed directions,
`z+1` sign directions, and `z^2+1` quarter-rotation directions.  Repeated
factors detect generalized eigenspaces: for a size-two Jordan block at one,
`ker(T-I)` has dimension one while `ker(T-I)^2` has dimension two.

Gauge and orientation covariance are exact:

\[
p(S^{-1}TS)=S^{-1}p(T)S,
\tag{37.29}
\]

and under `z'=z^{-1}`, `T'=T^{-1}`, the polynomial must transform as
`p'(z')=p(z'^{-1})`.  Merely substituting `T^{-1}` without involuting `p`
can change rank.

## 10. Coefficient base change is not homology reflection

For `p=z-1`, the Laurent map (37.24) is injective, so cover `H3=0`.
Augmentation sends `z` to one and turns the ordinary `d3` column into zero,
giving ordinary `H3=Z`.  Thus

\[
H_3(C_\bullet\otimes_R\mathbb Z)
\not\cong
H_3(C_\bullet)\otimes_R\mathbb Z.
\tag{37.30}
\]

This is not a defect.  It is a precise warning that coefficient change can
create kernel through nonexact tensoring.  The exact symbolic carrier must
remain the semantic anchor for its specialized observers.

## 11. Consequences for the unified lineages

The campaign strengthens the individual lines as follows.

### Poly complex

The carrier no longer merely evaluates incidence.  Its cells present
`pi1`, an acted `pi2`, and explicit quotient instructions.  Polynomial data
can decorate higher attachment maps, not only vertex values.

### Fold

Fold is functorial on a Laurent identity module and its deck action.
Presentation change transports higher homotopy generators semilinearly,
including basepoint conjugacy and orientation involution.

### ETP

The duplicate relators can be read as two proof witnesses with the same
boundary.  `Sigma` measures their higher ambiguity; a filler is a proof of
their identification.  Polynomial fillers identify selected orbits of that
ambiguity under proof transport.

### EML/action

The formal action adapter advances from character counts to polynomial
resonance.  `p(T)` classifies stable, periodic, sign, rotation, and
generalized modes of the chosen action.  This does not make analytic EML
identical to linear dynamics; it supplies a precise shared adapter.

### Factorization and roots

The ideal `(p)` is the annihilator of residual `pi2`.  Factor multiplicity
controls generalized depth after specialization.  Root sets locate spectral
support but forget multiplicity; even root multisets do not by themselves
recover integral lattices or Jordan extensions.

### Object per dimension

Dimension two carries equation generators and their unfilled spherical
identity.  Dimension three carries an actual quotient of that identity.
Structural Peiffer laws remain a distinct species from topological fillers.
With multiple fillers, their syzygies naturally appear one degree higher.

These readings share comparison maps but not a common coefficient ontology.

## 12. Five promoted theorems

The campaign promotes:

1. **IM2-1:** redundant-relator identity-module theorem;
2. **IM2-2:** nested identity-module transport theorem;
3. **IM2-3:** polynomial 3-cell 2-type theorem;
4. **IM2-4:** flat specialization theorem;
5. **IM2-5:** attachment-state separation theorem.

Eighteen proof obligations are discharged.  Fifty-seven constructive attacks
find no failure inside their hypotheses.  Sixty-six decisive results are
independently reconstructed from nine sealed archives with the Python
standard library and no campaign imports.

## 13. Boundary and next frontier

The present theorem is principal: one free rank-one identity module and one
polynomial filler.  It does not yet cover:

- several independent identity generators;
- several dependent fillers and their higher syzygies;
- noncommutative group rings from multiple residual cycles;
- cyclic fold sets rather than a forest plus residual holonomy;
- singular directed transports as local systems;
- a complete crossed resolution.

The most valuable successor is a **multiple-filler presentation-matrix and
free-resolution campaign**.  Even the pair `(Sigma,z Sigma)` produces

\[
R^2\xrightarrow{(1\;z)}R\Sigma
\tag{37.31}
\]

with kernel generated by `(-z,1)`.  More generally, fillers
`p_1 Sigma,...,p_n Sigma` give

\[
\pi_2\cong R/(p_1,\ldots,p_n),
\qquad
H_3\cong\operatorname{Syz}(p_1,\ldots,p_n).
\tag{37.32}
\]

The next campaign should combine this with a rank-two identity module from
three duplicate relators, compute presentation matrices and Fitting ideals,
transport them through arbitrary contraction orders of the same forest, and
test whether a fourth-dimensional filler resolves a nontrivial `H3` class.
That is the shortest path from one computed 2-type toward a genuine finite
higher resolution.

> **Freeze evidence, not ontology.**
