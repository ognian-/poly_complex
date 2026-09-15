# Theory 159 -- arithmetic incidence, cyclic residuals, and response spectra

Claim 159.139.  Theory 159 is the 140-work successor to Theory 158.  It tests
whether the typed complex can absorb prime-factorization incidence and two
deferred spectral lineages without flattening them into analogies.  It does:
the resulting maps strengthen the global atlas and produce one unexpected
arithmetic bridge, while exposing exact limits for the major benchmarks.

## Factorization as a typed fibration

Finite-set corollas make arity into geometry.  Disjoint union realizes
addition, uniform substitution realizes multiplication, and the distributive
and unit squares commute before cardinality is taken.  Quotienting by port
permutations retains symmetric isotropy.  For a fixed product \(n\), this
gives three levels:

1. addressed nested block flags;
2. ordered nonunit factor words with adjacent merger;
3. the open-divisor nerve \(\mathcal F(n)\).

Their folds are explicit and lossy.  In particular, the proper refinement
category has nerve the barycentric subdivision of \(\mathcal F(n)\), whereas
adjoining the terminal one-block word makes the completed merge category
contractible.  They are not the same category.

The augmented divisor-chain complex satisfies \(\partial^2=0\).  Its finite
theorems are

\[
\widetilde H_{-1}(\mathcal F(n))\ne0\iff n\text{ is prime},
\qquad
\widetilde\chi(\mathcal F(n))=\mu(n),
\]

and

\[
\mathcal F(n)\simeq
\begin{cases}
S^{\omega(n)-2},&n\text{ squarefree},\\
*,&p^2\mid n\text{ for some }p.
\end{cases}
\]

The ordered-factor \(f\)-vector recovers the multiset of exponents.  It still
forgets prime labels; \(12\) and \(18\) have the same unweighted complex.
Log-labelled weights, local lengths, or addresses separate them.  Catalan
bracketings sit over a factor word as a discrete fibre; the associahedron is
their contractible coherence carrier.

## The cyclic filtration--extension theorem

For a factor word \((a_1,\ldots,a_r)\), prefix products define a descending
filtration of \(C_n=\mathbb Z/n\) whose successive quotient orders are the
\(a_i\).  Mixed-radix addresses identify its cosets with the nested blocks and
make adjacent merger strict.  This is a canonical arithmetic section of the
larger addressed-block groupoid.

For a binary cut \(n=ab\), flattening is measured by

\[
0\longrightarrow C_b\xrightarrow{x\mapsto ax} C_{ab}
\longrightarrow C_a\longrightarrow0.
\]

Under \(\operatorname{Ext}^1_{\mathbb Z}(C_a,C_b)\cong
C_{\gcd(a,b)}\), its class is one.  It splits iff \(a,b\) are coprime.
Consequently, every proper binary factor extension splits iff \(n\) is
squarefree.  This exactly matches the sphere/contractible boundary above,
though the topology and extension calculations remain two independent proof
routes.  Tensor-triangular support sees primes dividing \(\gcd(a,b)\);
Fitting/local length sees their multiplicities.

The maps \(d\mapsto d\) and \(d\mapsto md\) from the divisor complex of
\(n\) to that of \(mn\) admit an explicit natural prism homotopy.  It records
where the new multiplication layer crosses the old factor word even though
the induced homology maps agree.  Weighted finite pushforward composes and
obeys Beck--Chevalley; under the multiplication map it is Dirichlet
convolution.  These facts do not yet establish a decomposition space, Hall
algebra, Bost--Connes system, or prime asymptotic law.

## Work2, Chow, and the missing receiver

The reversed Work2 \(q=7\) response profile is

\[
(1,14,63,90,35,8,1),
\]

with differential ranks \((1,6,43,26,8,0)\).  A noncanonical top-pair chain
map reaches the Koszul complex on \((h_4,h_5)\) for
\(A^*(\operatorname{Gr}(2,5))\).  Because
\(\delta_4:W^4\to W^5\) is surjective, every chain map from this portion to a
zero-differential target vanishes in degree five.  Compatibility with the
minimal-line Lefschetz map \(L^4=[5]\) then forces the degree-one component
to vanish over a torsion-free target.  The residual cokernel is
\(\mathbb Z/5\) integrally and disappears rationally.

Both \(h_4\) and \(h_5\) vanish under the ordinary minimal-line receiver, and
the current EML receiver stops at second jets.  Presentation jets first see
both relations at order five.  This makes a derived conormal/fifth-jet object
the precise next target; it does not supply that object or prove categorical
Kähler Conjecture 5.8 or classic Hodge.

## Ramification and building response

The minimal Weil--Deligne client has

\[
\Phi=\begin{pmatrix}2&0\\0&1\end{pmatrix},\qquad
N=\begin{pmatrix}0&1\\0&0\end{pmatrix},\qquad
\Phi N\Phi^{-1}=2N.
\]

The face \(N=0\) is unramified and proves directly that forgetting monodromy
is nonfaithful.  The family \(I+tN\) gives a natural residual-cone comparison
under \(t\mapsto2t\), with a homology jump at \(t=0\).

For the \(q=2\), radius-two regular-tree ball, the full operator has ten
vertices and the radial fold three states.  Its normalized radial
characteristic polynomial is \(x(x^2-5/2)\).  Full boundary leakage has rank
six; radial leakage rank one.  The finite root moments agree with the sourced
infinite recurrence through degree five and differ in degree six:

\[
87/8-75/8=3/2.
\]

Algebra, positivity, state, spectral measure, fold, and leakage are therefore
separate fields.  A rank-one shadow shared with cyclic Ext is a useful search
bridge, not an identity of carriers and not local Langlands.

## Signed reflection and publication

The campaign's mixed local chart has 10 typed nodes, 15 signed edges, and 6
higher faces.  Its matrices obey \(B_1B_2=0\) and its Betti vector is
\((1,0,0)\).  Removing the faces preserves \(L_0\) but changes the middle
Betti number to six.  Connection curvature, Hodge/heat response,
Schur--Feshbach elimination, and weight-sensitive traces enrich the same
incidence without replacing it.

Prospectively masked searches recovered all six held-out relations under the
multiscale lens, while degree-only search recovered none uniquely.  Spectral
shortlists also included nonlocal and doubled candidates, so external
mathematical adjudication remained essential and automatic promotion stayed
zero.

An independent standard-library reconstruction passes 955 checks across
factor topology, cyclic extension, cross-integer homotopy, weighted base
change, Weil--Deligne matrices, tree response, Work2/Lefschetz, and the signed
chart.  Lean checks 109 warning-free theorem shadows, including 23 explicit
scope stops.  All 89 hostile controls pass.

The append-only grammar grows from 8,880 to 9,302 productions.  The atlas adds
826 records and reaches 9,103 nodes, 10,465 edges, 4,695 higher cells, 153,641
proof routes, and 2,527 residual signatures--180,431 unique records.  The
zero-copy federation exposes every new record through a lazy handle, alongside
fifteen type lenses and the common proposal-only search driver.

Classic Hodge, categorical Kähler Conjecture 5.8, higher-rank discrete-Lie
rigidity, global Langlands/Fargues--Scholze, and prime asymptotics remain open.
Theory 159 makes their missing maps more precise; it does not weaken their
quantifiers.

> **Freeze evidence, not ontology.**
