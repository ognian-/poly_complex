# Theory 39 — Weak reflection, observer-relative coherence, and prime-switched thickness

Status: promoted synthesis after Works 552–564. Date: 2026-08-31.

## 1. The reflective threshold

Theory 38 supplied a cellular resolution language through dimension four.  It
could already distinguish objects, relations, syzygies, actual fillers,
transport, and lossy observers.  The successor campaign asked whether that
language was mature enough to organize parts of its own reasoning and thereby
find a relation not supplied in advance.

The answer is yes in a bounded, weak sense:

\[
\boxed{
\text{typed mathematical subjects}
\longrightarrow
\text{typed derivations and comparison cells}
\longrightarrow
\text{external exact certificates}.}
\tag{39.1}
\]

The object and meta languages can formulate claims, preserve provenance,
compare derivations, expose observer loss, and nominate proof obligations.
They do not certify themselves.  A small external kernel remains the trusted
mathematical boundary.

This separation is the governing reflective theorem.  It is stronger than a
proof log and weaker than self-hosting.  The gain is that proof architecture
itself becomes a complex on which higher cells and observers can act.

## 2. Reflective proof-complex formats

The additive r1 envelope has seven disjoint species:

\[
\begin{array}{c|l}
\text{subject}&\text{a typed mathematical or meta-level payload}\cr
\text{assertion}&\text{a predicate with an explicit proof obligation}\cr
\text{derivation}&\text{a typed arrow between proof states}\cr
\text{comparison cell}&\text{two parallel composable derivation paths}\cr
\text{observer}&\text{a map with retention and loss contracts}\cr
\text{obligation}&\text{a whitelisted exact checker request}\cr
\text{certificate}&\text{an externally issued result record.}
\end{array}
\tag{39.2}
\]

R1 validates typing, incidence, path composability, and provenance shape.  It
does not establish theoremhood.  Additive r2 binds each certificate result
digest to the obligation's expected digest and requires its artifact to occur
in a SHA-pinned trusted-root table.  The external runner, not the portable
archive, verifies those bytes and authenticates the trust decision.

Neither format is carrier v5, and neither reinterprets carrier formats v1–v4.

## 3. Old proofs become higher objects

The Work 542 contraction theorem now has a literal proof complex.  The paths

\[
f;g;\iota_{fg},\qquad
g;f;\iota_{gf},\qquad
\{f,g\};\iota_{\mathrm{dir}}
\tag{39.3}
\]

have common boundaries, and the two staged/direct comparisons are (2)-cells.
Their obligations retain the ordered identity basis, Laurent matrix,
syzygy, actual (4)-cell, deck translates, residual sections, and orientation
involution.  They are not comparisons of terminal scalar values.

The principal and mixed resolutions acquire a second pair of proof cells.  For
a presentation matrix \(P\), direct coefficient cancellation and cellular
composition are parallel routes

\[
P\xrightarrow{Ps}0,
\qquad
P\xrightarrow{BP,s}0.
\tag{39.4}
\]

Their comparison does not identify the coefficient syzygy \(s\) with an
actual topological (4)-cell.  Reification therefore preserves rather than
flattens the object-per-dimension hierarchy.

## 4. A finite virtual discovery substrate

The campaign fixed a grammar before it fixed a question.  It consists of
connected, generically rank-two \(2\times3\) matrices with exactly four
nonzero entries from

\[
\{1,2,3,q\},\qquad q=z-1,
\tag{39.5}
\]

and zeros elsewhere.  Row and column permutations are quotiented; signs,
orientation, and general \(GL\)-equivalence are not.

There are 3,072 admissible matrices and 296 quotient classes.  Each class
carries:

- its signed maximal minors;
- the Smith shadow after \(q=0\);
- every matrix rank over \(\mathbb F_2,\mathbb F_3,\mathbb F_5\) at every
  field value of \(q\).

The frozen census contains no candidate score and no preferred pair.  It is a
small example of a virtual complex: a finite grammar and symmetry action stand
for thousands of concrete cells without committing to one future observer.

## 5. The unseeded collision

After the census was sealed, a tournament grouped classes by the ordinary
Smith shadow and bounded field-rank profile.  It then sought reciprocal
dual-number separations and scored prime exchange, ordinary torsion,
arithmetic diversity, and monodromy incidence.  No matrix identity appeared
in the rule.

The unique winner, absent from the input fixtures, is equivalent under the
declared row/column quotient to

\[
H_{2,3}=
\begin{pmatrix}2&q&0\\0&3&q\end{pmatrix},
\qquad
H_{3,2}=
\begin{pmatrix}3&q&0\\0&2&q\end{pmatrix}.
\tag{39.6}
\]

Both have ordinary Smith shadow \((1,6)\), and all bounded field-rank
observers agree.  Their first-jet dimensions at characteristics \(2,3,5\)
are

\[
(2,1,0),\qquad(1,2,0),
\tag{39.7}
\]

up to the ordering of the displayed pair.  This computational collision was
only a conjecture generator; the following Laurent argument is the theorem.

## 6. Exact prime-switched pair theorem

For positive integers \(a,b\), write

\[
H_{a,b}=\begin{pmatrix}a&q&0\\0&b&q\end{pmatrix}.
\tag{39.8}
\]

When \((a,b)=(2,3)\) or \((3,2)\), primality of \(q\) and its coprimality
with nonzero integers give

\[
\ker H_{a,b}=R(q^2,-a q,ab),
\qquad R=\mathbb Z[z,z^{-1}].
\tag{RT-1}
\]

The signed maximal minors give

\[
\operatorname{Fitt}_0(\operatorname{coker}H_{a,b})
=(ab,a q,q^2).
\tag{RT-2}
\]

Hence

\[
I_{2,3}=(6,2q,q^2),
\qquad
I_{3,2}=(6,3q,q^2).
\tag{39.11}
\]

They are incomparable.  Under

\[
R\longrightarrow D_2=
\mathbb F_2[\varepsilon]/(\varepsilon^2),
\qquad z\longmapsto1+\varepsilon,
\tag{39.12}
\]

\(I_{2,3}\) vanishes while \(3q\in I_{3,2}\) maps to
\(\varepsilon\ne0\).  Characteristic three reverses the argument.  Since
Fitting ideals are module-isomorphism invariants,

\[
\boxed{
\operatorname{coker}H_{2,3}\not\cong
\operatorname{coker}H_{3,2}.}
\tag{RT-3}
\]

These are therefore nonisomorphic Laurent \(\pi_2\)-modules on the frozen
carrier.

## 7. Everything that field points miss

Despite RT-3,

\[
\sqrt{I_{2,3}}=sqrt{I_{3,2}}=(6,q),
\tag{RT-4}
\]

and the common reduced support is

\[
V(2,q)\cup V(3,q).
\tag{39.15}
\]

At every residue field, both cokernels have dimension zero off this support
and dimension one on it.  Thus their complete residue-dimension functions
agree, not merely the three finite fields used in discovery.

After \(q=0\), attach the corresponding specialized (4)-cell along
\((0,0,6)\).  Both chain complexes have

\[
H_2\cong\mathbb Z/6,
\qquad H_3\cong\mathbb Z/6,
\qquad H_4=0.
\tag{RT-5}
\]

Ordinary homology, every field point, and reduced support therefore fail to
reflect the integral module.

## 8. First jets recover the placement of thickness

Let

\[
D_p=\mathbb F_p[\varepsilon]/(\varepsilon^2),
\qquad z=1+\varepsilon.
\tag{39.17}
\]

If \(p\mid a\) and \(p\nmid b\), elementary elimination gives

\[
\operatorname{coker}(H_{a,b})\otimes_R D_p\cong D_p.
\tag{39.18}
\]

If \(p\mid b\) and \(p\nmid a\), it gives

\[
\operatorname{coker}(H_{a,b})\otimes_R D_p
\cong D_p/(\varepsilon)\cong\mathbb F_p.
\tag{39.19}
\]

The local dimensions and Fitting lengths are consequently

\[
\begin{array}{c|cc}
&p=2&p=3\\ \hline
H_{2,3}&2&1\\
H_{3,2}&1&2.
\end{array}
\tag{RT-6}
\]

In action language these are nilpotent monodromy Jordan types \([2]\) and
\([1]\).  In scheme language they are a doubled and a reduced point.  The
factor swap preserves the reduced divisor and transports which arithmetic
prime carries the tangent thickness.

## 9. The distinct-prime family

The proof is parameter-free except for coprimality and squarefreeness.  In the
promoted scope, let \(r,s\) be distinct primes.  Then

\[
\ker H_{r,s}=R(q^2,-r q,rs),
\qquad
I_{r,s}=(rs,rq,q^2).
\tag{39.21}
\]

The pair \(H_{r,s},H_{s,r}\) has equal ordinary homology, equal reduced
support, and equal residue-dimension functions.  The quotient \(D_r\)
annihilates \(I_{r,s}\) but detects \(sq\in I_{s,r}\); \(D_s\) reverses the
roles.  Therefore

\[
\boxed{
r\ne s\text{ prime}
\Longrightarrow
\operatorname{coker}H_{r,s}\not\cong
\operatorname{coker}H_{s,r}.}
\tag{RT-7}
\]

Attacks indicate a stronger coprime-squarefree block theorem.  It remains a
constructive reopening because that statement was not part of the promoted
scope when the theorem archive was frozen.

## 10. Observer-relative coherence

The pair supports certified comparison cells after ordinary specialization
and after taking all residue dimensions.  It does not support an equality
after the prime-indexed first-jet observer.  This yields the principle

\[
\boxed{
\text{coherence is relative to the typed observer through which it is asserted}.}
\tag{RT-8}
\]

The information ladder is

\[
\begin{array}{ccl}
\text{ordinary homology}&=&\text{equal}\cr
\text{all residue dimensions}&=&\text{equal}\cr
\text{reduced Fitting support}&=&\text{equal}\cr
\text{prime-indexed jets/local lengths}&=&\text{different}\cr
\text{full Laurent module}&=&\text{different}.
\end{array}
\tag{39.24}
\]

Even total jet length agrees.  The prime-indexed placement, not a symmetric
aggregate, is the first separating observer.

## 11. Consequences across the unified lineages

The discovery supplies eight adjacent but nonidentical readings.

1. **Poly.**  A matrix retains which factor is incident to which relation
   column; the commutative product \(rs\) forgets that placement.
2. **Fold.**  Resolution and jet data transport semilinearly.  Orientation
   gives
   \[
   z^{-1}-1=-z^{-1}(z-1),
   \tag{39.25}
   \]
   and hence \(\varepsilon\mapsto-\varepsilon\) to first order, preserving
   local length.
3. **Work2 topology.**  The residual holonomy \(z\) now has a linearized
   neighborhood at the trivial representation; this sees more than its value.
4. **ETP.**  Higher comparison cells carry observer types, and a finer
   observer produces a lifting obstruction.
5. **EML/action.**  Dual numbers provide the same finite first-order carrier
   used by Jacobian propagation, while EML syntax and analytic branches remain
   separate.
6. **Factorization/prime/root.**  Radical support records the root locus;
   Fitting thickness records its prime-labelled infinitesimal multiplicity.
7. **Object-per-dimension.**  Cell degree and coefficient order form the
   bigrading
   \[
   (\text{topological relation degree},\text{ infinitesimal coefficient order}).
   \tag{RT-9}
   \]
8. **Systems of equations.**  The attachment matrix is a local constraint
   system; its cokernel is residual response and its jet is first-order
   sensitivity.

None of these adapters reflects the whole typed object.

## 12. Reflective feedback

The discovered pair, its coarse comparison cells, reciprocal separation
routes, and distinct-prime lift were encoded as an r2 proof complex.  During
that encoding, the obligation/certificate distinction exposed that r1 did not
bind a certificate's result digest to the expected digest.  R2 additively
closes this seam and leaves r1 untouched.

Thus the campaign reached the promised maturity milestone:

\[
\boxed{
\text{the framework used its own typed distinctions to find both a new
mathematical family and a defect in its own meta-format}.}
\tag{RT-10}
\]

This remains weak reflection.  The external exact kernel checks the archive,
and the portable format does not authenticate its own trust roots.

## 13. Attacks and independent reconstruction

Fifty attacks in seventeen categories preserve the ten promoted parts.  They
confirm the census quotient, novelty boundary, exact ideals, specialization,
orientation, certificate binding, and all nonclaims.

Three reopenings are especially productive:

- positive `reflects=true` declarations should acquire certified obligations
  in a future r3;
- RT-7 should be tested for coprime squarefree blocks and then primary
  multiplicities;
- the formal observer should be extended to higher jets, since
  \(R/(2,q^2)\) and \(R/(2,q^3)\) agree to first order but separate at the
  next neighborhood.

A standard-library clean room independently re-enumerates all 3,072 matrices
and 296 quotient classes, reselects the winner among five candidates,
recomputes its exact and infinitesimal certificates, verifies trusted-root
bytes, resolves the theorem ledger, and confirms all fifty attacks without
importing or executing campaign modules.

## 14. Boundary and next frontier

The campaign does not claim:

- full self-hosting or self-certification;
- a complete EML, ETP, or rewrite semantics;
- classification of all Laurent presentations;
- reflection by Fitting ideals or first jets;
- completion of component-aware carrier v5;
- a computation of \(\Gamma(\operatorname{coker}H_{r,s})\).

The highest-value successor is now a two-axis formal-homotopy probe:

\[
\boxed{
\text{higher }q\text{-adic jet tower}
\quad\times\quad
\Gamma(\pi_2)\text{ / Whitehead products}.}
\tag{39.29}
\]

It should ask whether prime-switched thickness persists, disappears, or
transmutes under the quadratic functor, while treating positive observer
reflection as a certified theorem obligation.  Coprime squarefree blocks and
component-aware v5 remain orthogonal, additive lanes rather than prerequisites.

> **Freeze evidence, not ontology.**
