# Theory 105 -- integral effectivity, Witt carries, and strategy topology

Status: scoped unified theory for Works 2297--2339. Date: 2026-09-09.

## 1. The new carrier

Theory 104 made local valued-apartment reconstruction descend through a
Cech--incidence bicomplex.  Theory 105 adds the data needed to tell whether
such descent is integral, effective, metrically flat, additively
reconstructible, and discoverable without destroying its alternatives.  The
finite carrier is

\[
\mathfrak W=(T,\kappa,\epsilon;
 p,q,h_{\rm SNF},E_r;
 G,H,\widehat r;
 n,\chi,c_H;
 SM(\Gamma),\mathcal P).                    \tag{105.1}
\]

Here `epsilon` is effectivity rather than cocycle closure, `h_SNF` is an
integral obstruction class, `E_r` remembers its spectral page, `G` is a
transported metric tensor, `H` loop holonomy, `r-hat` a completion receipt,
`n` Witt precision, `chi` angular data, `c_H` a Hensel correction, and
`SM(Gamma)` the topology of reduction strategies.  These are independent
ranks of one typed object, not entries of one scalar invariant.

## 2. Nonabelian coherence stops before effectivity

The central extension

\[
 1\longrightarrow C_2\longrightarrow Q_8\longrightarrow V_4
 \longrightarrow1                                      \tag{105.2}
\]

is non-split for the chosen section `s(0,a,b,a+b)=(1,i,j,k)`.  Its section
defect

\[
 \kappa(a,b)=s(a)s(b)s(a+b)^{-1}\in C_2              \tag{105.3}
\]

is normalized and nontrivial.  All 64 triple instances satisfy the central
2-cocycle law, and all 256 fourfold bracketings close from that same law.
Thus no independent fourfold residual appears in this strict finite 2-group
panel.

That coherence is not effectivity.  A finite presheaf on a two-member cover
has compatible singleton local sections and an empty global fibre.  The
groupoid nerve still fills every tested 2- and compatible 3-horn.  Therefore

\[
 \boxed{\text{coherence},\quad\text{invertibility/Kan},\quad
        \text{global realization}}
                                                               \tag{105.4}
\]

are three separate coordinates.  Action groupoids repair quotient
composition; stack hypotheses, not horn filling alone, supply effectivity.

## 3. Integral totalization has page-sensitive torsion

Smith invariant factors strictly refine rational rank.  The map
`Z --2--> Z` rationally fills `1` but has cokernel `Z/2`; changing
coefficients to `F_2`, `F_3`, or `Z/4` changes both kernel and cokernel.

The signed `2 x 2` Cech--incidence square

\[
 d_0=\binom 23,\qquad d_1=(3,-2),\qquad d_1d_0=0       \tag{105.5}
\]

is an exact integral totalization.  A second four-generator bicomplex has

\[
 d_ha=2c=d_vb,\qquad d_hb=2d,                         \tag{105.6}
\]

so the vertical-first differential is

\[
 d_2:\mathbb Z[a]\xrightarrow{2}\mathbb Z[d].        \tag{105.7}
\]

The total boundary has Smith factors `(2,2)` and total
`H_2=(Z/2)^2`.  The horizontal-first filtration sees the same two classes
earlier.  Spectral page is therefore provenance for an obstruction, not
decorative metadata.

The resulting sieve is sound only in one direction: a nonzero integral
class rejects a proposed filler; zero still requires a native semantic cell.

## 4. Partial apartments carry holonomy and a covariant defect

Four proper unimodular cones cover the rational coordinate fan.  Their unit
link has nerve `C4` and a separated unit-edge path metric with two geodesics
between opposite chambers.  Four quarter-rotation transitions are flat, but
the locally orthogonal word `(R,R,R,I)` has nonidentity holonomy `R^3`.
Local isometry does not imply path-independent gluing.

The open rational ray with `x_n=1-2^{-n}` shows why completeness needs its
own rank: every finite prefix is complete, while the directed union misses
the endpoint `1`.

The Euclidean split defect from Theory 104 is no longer a frame-bound scalar.
Writing

\[
 R=\begin{pmatrix}0&1\\1&0\end{pmatrix},              \tag{105.8}
\]

a chart change `x'=Ax` transports it by

\[
 R'=A^{-T}RA^{-1}.                                    \tag{105.9}
\]

For a shear, keeping `R` fixed gives the wrong value; `R'-R` is the exact
connection-like correction.  This is tensor covariance, not a canonical
global connection.  Coxeter chambers and HN slope sorting both observe the
fan, but sorting loses ordered-chamber/Busemann sign.

## 5. Witt addition realizes the missing coefficient fold

At five finite levels, exhaustive tables give

\[
 W_n(\mathbf F_2)\cong\mathbf Z/2^n.                  \tag{105.10}
\]

The Teichmuller section is multiplicative, but addition is not digitwise:
`1 XOR 1=0` while the Witt sum is `2`.  One carry bit at each precision rank
reconstructs all 256 sums in `W_4(F_2)`.

The truncated ghost polynomials respect addition and multiplication modulo
`2,4,8`.  Their characteristic-two shadow identifies `1` and `3`; ghost
precision and ghost injectivity cannot be conflated.

For `f(x)=x^2+x+2`, the root beginning at zero lifts uniquely through eight
stages because `f'(x)=2x+1` is a unit.  Each new root is the old root plus one
addressed precision-bit correction.  Similarly, for equal-valuation terms

\[
 v_2(2^vu+2^vw)=v+v_2(u+w),                           \tag{105.11}
\]

and angular residues modulo `2^k` recover the cancellation depth until the
sum vanishes at that precision, when they return the honest lower bound
`>=k`.  Addition has therefore become a native **relative fold over the
angular precision tower**.

This also creates an exact finite bridge among poly, factorization, ETP, and
fold: in `W_4(F_2)`, the expanded and factorized presentations of
`x^2-1` agree at all values, while their value, factor tree, carry receipts,
and ETP relation cell remain separately available.

## 6. Strong Morse theory supplies topology of strategies

Knudson and Owens--White's construction changes the reflective layer's
object of study.  For a finite compatibility nerve `K_Gamma`, define

\[
 \mathcal S_\Gamma=SM(K_\Gamma).                      \tag{105.12}
\]

Its vertices are elementary Hasse reduction pairs and its faces are
collections lying in the downward closure generated by strong filtration
matchings.  A face need not itself be a filtration-generated matching.  This
is exactly the distinction between a formal partial strategy and an
executable strong schedule.

Fifteen independent path, cycle, star, simplex, boundary, and complete-graph
controls match the new source.  The `P4` control gives the most important
project-level lesson:

\[
 H_1(SM(P_4);\mathbf F_2)=\mathbf F_2,
 \qquad H_{>0}(SM_{pure}(P_4);\mathbf F_2)=0.          \tag{105.13}
\]

The only loop depends on a lower-dimensional maximal facet.  Hence

\[
 \boxed{\text{retain maximal discovery routes, not only maximum-rank ones}.}
                                                               \tag{105.14}
\]

For the six-rule cyclic compatibility nerve, `SM(K_Gamma)` has five
`H_2` classes.  They tell search to diversify among strategy shells; they do
not certify five identities.  Object homology and strategy homology must
therefore carry a further **carrier-level rank**.

The independent enumerator gives a `C4` profile different from the new
paper's table.  That comparison remains an explicit residual, excluded from
all promoted rules until independently resolved.

## 7. Reflective and global consequences

Twenty-eight questions were frozen before search.  The grammar explored
1,960 routes across 22 carriers, 14 operations, five lenses, and four
strategy profiles.  After deleting all scores, independent reconstruction
promoted 18 bounded rules, rejected ten false upgrades, retained every
route, and declared no broad question solved.

The persistent grammar now has 1,284 productions.  The atlas has 1,902
nodes, 3,075 edges, 3,043 higher cells, 43,743 proof routes, and 1,532
residual signatures.  Fifty-one Lean theorems formalize the stable finite
algebra.

Strong-Morse topology makes reflection self-catalytic in a controlled sense:
new grammar rules change the compatibility nerve; its strategy topology can
then reveal missing components or shells and allocate the next search.  The
external checker remains the source of theorem authority.

## 8. Global ports and open frontier

The finite six-stage `Z/2^n` tower has 64 inverse-limit tuples and a
surjective finite difference map, hence zero finite `lim^1` cokernel.  This
does not calculate the infinite derived limit.  A first 2-adic EML probe is
valid only on `v_2(x)>1` and `v_2(y-1)>0`; boundary controls fail.

The exact finite core reaches perfectoid, condensed, Work2, and Kahler
receivers only through typed ports.  Additive tilting, infinite `Rlim`,
solidification, hypercompletion, a native Work2 bracket, Kahler conjectures,
arbitrary stack effectivity, arbitrary-incidence strong Morse theory, and a
canonical global metric connection remain open.

Theory 105 thus advances the global theory not by declaring a universal
carrier, but by identifying two further universal-looking *roles*:

\[
\boxed{
\begin{array}{l}
\text{residuals measure what a representation change forgets;}\\
\text{strategy complexes measure how certified changes can be arranged.}
\end{array}}
                                                               \tag{105.15}
\]

