# Coefficiented incidence shadows from independently based arrows

Status: native scoped theorem with a source-guarded cyclotomic boundary.
Date: 2026-09-11.

## 1. The carrier has two ports

Let (R=\mathbb Q[t]_{(t)}) and let (D:U\to V) be a map of finite free
(R)-modules.  A change of presentation is a commuting square

\[
\begin{array}{ccc}
U&\xrightarrow{D}&V\\
\downarrow a&&\downarrow b\\
U'&\xrightarrow{D'}&V',
\end{array}
\qquad D'a=bD,
\tag{118.1}
\]

where (a) and (b) are independent isomorphisms.  The intrinsic graph
packet is

\[
\operatorname{Lace}(D)=
(U,V,\Gamma_D,p_U,p_V,Q_D,q_D),
\quad
\Gamma_D=\{(u,Du):u\in U\},
\quad Q_D=\operatorname{coker}D.                         \tag{118.2}
\]

The name `Lace` in (118.2) denotes this finite algebraic packet; it is not an
asserted equivalence with the infinity-category of laced stable categories.
The two projections are ordered ports.  Forgetting either their order or the
ambient decomposition (U\oplus V) forgets which map the graph presents.

The map (a\oplus b) sends ((u,Du)) to
((au,D'au)), so it restricts to an isomorphism

\[
\Gamma_D\xrightarrow{\sim}\Gamma_{D'}.                  \tag{118.3}
\]

It also makes both projection squares commute and induces

\[
\bar b:Q_D\xrightarrow{\sim}Q_{D'},\qquad
[v]\longmapsto[bv].                                      \tag{118.4}
\]

Thus graph, ports, quotient, and quotient map descend together through the
native `GL(U) x GL(V)` presentation groupoid.  No identification (U=V) is
used.

## 2. Graph, quotient, square-zero, and categorical lace are distinct

Four adjacent carriers must not be conflated:

1. the ported graph packet (118.2) remembers the presenting arrow;
2. the cokernel (Q_D) remembers the selected finite torsion module but not
   the particular free presentation;
3. the split square-zero algebra

   \[
   \operatorname{Sq}(Q_D)=R\oplus Q_D,
   \quad(r,m)(s,n)=(rs,rn+sm),                             \tag{118.5}
   \]

   remembers (Q_D) as its augmentation ideal;
4. a source-native laced stable category is a pair
   ((\mathcal C,M)) with a categorical bimodule and has its own morphisms.

There are functorial arrows

\[
\operatorname{Lace}(D)\longrightarrow Q_D
\longrightarrow\operatorname{Sq}(Q_D),                  \tag{118.6}
\]

but not equivalences of these carriers.  The first forgets the presentation;
the second changes type from module to augmented algebra.  Harpaz--Nikolaus--
Saunier license laced and square-zero constructions in their stable setting,
but do not turn the finite packet (118.2) into a cyclotomic equivalence by
terminology.

## 3. Derived coefficient words

Because every finite-length (R)-module is perfect, define the ordered
length-(n) word

\[
W_n(Q)=Q^{\otimes_R^{\mathbb L}n}.                         \tag{118.7}
\]

For cyclically composable perfect bimodules, Ponto--Shulman shadow cyclicity
licenses rotation; in this commutative one-object laboratory the same map is
the Koszul-signed symmetry

\[
W_n(Q)\xrightarrow{\sim}W_n(Q)
\quad(q_1,\ldots,q_n)\mapsto(q_2,\ldots,q_n,q_1).          \tag{118.8}
\]

If (Q_{\mathbf a}=\bigoplus_iR/(t^{a_i})), an ordered block word
((a_{i_1},\ldots,a_{i_n})) has

\[
H_k\!left(\bigotimes_{j=1}^n{}^{\mathbb L}
R/(t^{a_{i_j}})\right)
\cong
\left(R/(t^m)\right)^{\binom{n-1}{k}},
\quad m=\min_j a_{i_j},                                  \tag{118.9}
\]

for (0\le k\le n-1).  Indeed, the tensor product of the two-term free
resolutions is the Koszul complex on
((t^{a_{i_1}},\ldots,t^{a_{i_n}})).  An invertible change of Koszul
generators over the PID sends this row to ((t^m,0,\ldots,0)), yielding
(118.9).  This is an actual coefficient object before scalar trace.

## 4. Hostile pair and the exact loss ladder

For

\[
Q_{13}=R/(t)\oplus R/(t^3),\qquad
Q_{22}=R/(t^2)\oplus R/(t^2),                             \tag{118.10}
\]

the length-two word has elementary divisors, in each of degrees zero and one,

\[
W_2(Q_{13}):(1,1,1,3),\qquad
W_2(Q_{22}):(2,2,2,2).                                   \tag{118.11}
\]

At length three the degree-zero and degree-two lists are respectively

\[
(1,1,1,1,1,1,1,3),\qquad(2,2,2,2,2,2,2,2),              \tag{118.12}
\]

and degree one contains two copies of each list.  Cyclic orbit packets also
separate: the three binary block-word orbits have minima
((1,1,3)) versus ((2,2,2)).

The resolution ladder is therefore:

| resolution | verdict on (118.10) |
|---|---|
| ported graph | separates and retains presentation action |
| cokernel module | separates intrinsically |
| square-zero augmentation ideal | separates intrinsically |
| filtered relative `HH_0` | separates by layers `(2,1,1)` / `(2,2)` |
| derived words (W_2,W_3) | separate by elementary divisors |
| ordinary traces of the intrinsic nilpotent action | collide: all positive powers have trace zero |
| Euler length of any (W_n, n\ge2) | collides: \((1-1)^{n-1}=0\) |

Hence cyclic symmetry is compatible with Smith memory, but scalarization is
not automatically conservative.  A shadow can rotate a coefficient word
without its final scalar trace retaining that word.

## 5. Descent cocycle and why graph alone is insufficient

Composition of presentation changes is strict:

\[
(a_2\oplus b_2)(a_1\oplus b_1)
=(a_2a_1)\oplus(b_2b_1),                                 \tag{118.13}
\]

and the induced quotient maps obey
(\overline{b_2}\,\overline{b_1}=\overline{b_2b_1}).
Thus the descent cocycle is trivial for the *ported* packet.

By contrast, an abstract submodule isomorphic to (U) does not determine
which of two complementary ports was the target, and treating (D) as an
endomorphism requires a trivialization (V\simeq U).  The graph repair works
because it retains ordered incidence, not because every graph-shaped object
canonically becomes an endomorphism.

## 6. Shadow and cyclotomic gates

Ponto--Shulman provide bicategorical shadows and sliding for cyclically
composable 1-cells.  Hess--Rasekh and Campbell--Ponto provide coefficiented
Hochschild/THH settings.  These source facts justify the typed candidate

\[
D\mapsto Q_D\mapsto W_n(Q_D)\mapsto
\operatorname{Shadow}(W_n(Q_D)).                          \tag{118.14}
\]

They do not prove that the last observer is conservative.  More sharply, a
cyclotomic promotion requires coherent Frobenius maps relating word lengths
and Tate fixed-point data.  The present construction supplies rotation but no
such Frobenius.  The laced-category source explicitly postpones its genuine
cyclotomic construction.  Therefore the lift fibre currently contains no
constructed point:

\[
\operatorname{Lift}_{\mathrm{cyc}\to\mathrm{cyclo}}
(W_\bullet(Q_D))=\text{not constructed}.                  \tag{118.15}
\]

This is a missing structure, not a negative theorem saying no lift exists.

## Theorem 118.A -- ported graph descent and coefficient-word separation

For finite free lattice arrows over (R=\mathbb Q[t]_{(t)}):

1. the ported graph packet and cokernel are functorial under independent
   source and target basis changes;
2. passage to the cokernel, split square-zero algebra, and derived words is
   presentation-invariant, although these carriers are not equivalent;
3. cyclic rotation of perfect derived coefficient words is canonical;
4. the length-two and length-three word packets separate (Q_{13}) from
   (Q_{22}), while ordinary nilpotent traces and Euler-totalized word
   lengths collide; and
5. no pointed cyclotomic Smith-recovery theorem follows without a separately
   constructed Frobenius-compatible coefficiented shadow.

The first loss is now located: it occurs under nonconservative scalarization,
not during graph descent or cyclic rotation.

> **Freeze evidence, not ontology.**
