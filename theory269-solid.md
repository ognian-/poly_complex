# Theory269 — upper-unbounded towers, local finiteness, and Roos obstructions

Advisory receiver-local proof packet. Only main-campaign adjudication admits
atlas or grammar changes; `automatic_promotions = 0`.
Baseline: `33ab367f6ba307a31ec868f85157ea780819ee3c`.
The companion JSON pins the inherited Theory266–268 proofs and the Theory268
atlas and grammar. No predecessor evidence is rewritten.

## 1. Fixed receiver, scope, and non-claims

Retain exactly

\[
B=\mathbb Z[t,(1+t)^{-1}],\quad \mathcal S=\operatorname{Mod}_{B_\bullet},
\quad K_n=\iota(B/t^n),\quad E=\operatorname{Rlim}_n K_n,
\]
\[
LM=E\otimes M,\qquad \Lambda M=\operatorname{Rlim}_n(K_n\otimes M),
\qquad D(M)=\operatorname{cofib}(LM\xrightarrow{\theta_M}\Lambda M).
\]

Every tensor and infinite product is in S. The discrete embedding is not
assumed to preserve infinite products, and Gamma is not assumed conservative.
The inputs actually used are: E compact/idempotent with its unit-compatible
reductions; K_n dualizable; Lambda preserves limits; D(M) E-local and
t-invertible; and the complete standard t-structure with exact filtered
colimits. Theory268 supplies the natural triangle

\[
O(M_\bullet)\longrightarrow D(\operatorname{Rlim}M_i)
 \longrightarrow\operatorname{Rlim}D(M_i)\longrightarrow O(M_\bullet)[1],
\quad
O=\operatorname{cofib}(L\operatorname{Rlim}M_i\to\operatorname{Rlim}LM_i).
\tag{1}
\]

The new scope is genuinely growing **positive cohomological amplitude**,
not a renaming of Theory268's negative-amplitude upper-bounded tower. We
prove a different sufficient exchange criterion, construct nonzero
upper-unbounded limits with nonzero stage defects but zero derived defect
limit, and give an exact unrestricted obstruction formula. We do not
construct a nonzero outer defect O or assert arbitrary tensor/limit
exchange. Perfectoid/descent realization and ComparisonNerve remain open.

## 2. The exact unrestricted Roos obstruction

For a countable tower with maps f_i:M_{i+1}->M_i set

\[
P=\prod_i M_i,\quad Q=\prod_i LM_i,\quad
\beta:LP\longrightarrow Q,\qquad F=\operatorname{cofib}(\beta).
\]

Let s_P and s_Q be the usual shifted bonding endomorphisms of these
products. The natural square beta composed with Ls_P equals s_Q composed
with beta induces s_F on its **functorial stable cofiber** F.

**Theorem 1 (all-object criterion).** There is a canonical equivalence

\[
O(M_\bullet)\simeq\operatorname{fib}(1-s_F:F\longrightarrow F). \tag{2}
\]

Consequently O vanishes if and only if 1-s_F is an equivalence. In the
standard complete t-structure this is equivalent to every
1-H^q(s_F) being an isomorphism. More explicitly,

\[
0\to\operatorname{coker}(1-H^{q-1}(s_F))\to H^q(O)
 \to\operatorname{ker}(1-H^q(s_F))\to0.                       \tag{3}
\]

**Proof.** The two Roos fibers are LX=fib(1-Ls_P:LP->LP) and
Y=fib(1-s_Q:Q->Q), since L is exact. Form the morphism of these two
fiber sequences given by beta twice. Finite fibers and finite cofibers
commute in a stable category; its vertical cofiber sequence is
O->F--(1-s_F)->F. This is (2), with the canonical comparison map and the
stated orientation. The long cohomology sequence gives (3), and
nondegeneracy makes the cohomology criterion sufficient. No amplitude
or source product lemma entered.

F itself, like O, is E-local and t-invertible: LP and Q are E-local;
dualizability of each K_n and K_n tensor E=K_n make K_n tensor beta an
equivalence. Thus the criterion does not replace the completion defect
by an ordinary denominator module. A nonzero F alone would not prove
O nonzero: the induced shift matters. Formula (2) is an exact criterion,
not a native decision procedure for an arbitrary solid object.

## 3. A locally finite route around the common-upper-bound hypothesis

Call a sequence N_k **lower-escaping** if, for every integer r, all but
finitely many N_k lie in S^{>=r}. Exact filtered colimits ensure that
coproducts preserve a common lower bound; products preserve it by the
t-structure axioms. The standard t-structure is separated.

**Lemma 2.** For a lower-escaping sequence the canonical map
coprod_k N_k -> prod_k N_k is an equivalence.

**Proof.** Fix r and remove a finite initial head so that every tail
object lies in S^{>=r}. Both the product and coproduct of that tail lie
there. On the finite head the map is an equivalence; the cone of the
tail comparison lies in S^{>=r-1}. Hence the cone of the full comparison
lies in S^{>=r-1} for every r and is zero by separatedness. This is an
object-level proof; Gamma is not involved.

**Theorem 3 (two-sided lower-escape guard).** If both N_k and LN_k are
lower-escaping, then the canonical map

\[
L\prod_k N_k\longrightarrow\prod_k LN_k                     \tag{4}
\]

is an equivalence. In particular the finite partial-sum projection tower
M_m=sum_{0<=k<m}N_k has O=0, and

\[
D(\operatorname{Rlim}_mM_m)\simeq\prod_k D(N_k).              \tag{5}
\]

**Proof.** Apply Lemma 2 to the input and output families and use
coproduct preservation by L. The resulting comparison is canonical
because its composites with every projection are the original maps.
The partial-sum inverse limit is the product, by coordinatewise eventual
constancy. Lambda preserves arbitrary products and products preserve
finite cofibers, giving (5); equivalently use (1).

The guard is on both families; no unproved uniform Tor-amplitude property
of E tensor - is smuggled into it. E has a finite cohomological bound
[-1,1], directly from Theory266's three-term Roos complex of solid
products of B: the product of its two-term resolutions lies in [-1,0]
by the source's t-exact products, and the fiber of its endomorphism
lies in [-1,1]. This coarse bound suffices; no assertion that E is a
discrete degree-zero object is needed. A bound on E itself is not a
uniform bound on E tensor arbitrary objects.

For the inherited ordinary localization

\[
C=B[(1+(m+1)t)^{-1}:m\ge1],\qquad N_k=\iota(C)[-k],          \tag{6}
\]

N_k lies in degree k, while LN_k=E[-k] lies in [k-1,k+1].
Both families are lower-escaping. The inherited comparison for C from
Theory267 gives D(N_k)=0. Thus

\[
X=\operatorname{Rlim}_m\bigoplus_{k<m}\iota(C)[-k]
 =\prod_k\iota(C)[-k]\simeq\bigoplus_k\iota(C)[-k],
\]
\[
LX\simeq\Lambda X\simeq\prod_k E[-k]\simeq\bigoplus_k E[-k]. \tag{7}
\]

The stages have amplitude [0,m-1] and no eventual common upper bound;
the limit has nonzero cohomology in arbitrarily high degrees. This
**discharges the exact positive-shift family previously left unresolved
by Theory268's sufficient test**, without extending that test's theorem
or asserting its hypothesis necessary. The gauged version with bonds
q_m^{-1} times projection also follows from the same all-index gauge
h_m=product_{r<m}q_r^{-1}; orientation h_m f_m=r_m h_{m+1} is unchanged.

## 4. Nonzero stage defects can die without any uniform nilpotence bound

Let U=iota(B[1/p]) for a rational prime p. Theory267 supplies the
nonzero object V=D(U), with the explicit missing series
sum_{j>=0}p^{-j}t^j in Gamma(Lambda U) outside Gamma(LU).
Its nonzeroness needs only failure detected by Gamma, not conservativity.
Let J_n:U^n->U^n send (x_1,...,x_n) to (x_2,...,x_n,0).
Use the same integer matrix on V^n, LU^n, and all scalar extensions.

Define the strict tower, for stages m>=1,

\[
M_m=\bigoplus_{0\le k<m}\left(\iota(C)\oplus U^{k+1}\right)[-k],
\qquad
f_m=\bigoplus_{k<m}(1_C\oplus J_{k+1})[-k]
\quad\text{after dropping the last block}.                  \tag{8}
\]

Every long bond is the literal product of these matrices. Its amplitude
is [0,m-1]. Every stage has the nonzero defect

\[
D(M_m)=\bigoplus_{k<m}V^{k+1}[-k].                           \tag{9}
\]

**Theorem 4.** The actual derived limits are

\[
\operatorname{Rlim}_m M_m=\prod_k\iota(C)[-k]=X,
\quad \operatorname{Rlim}_m LM_m=\prod_k E[-k],
\quad \operatorname{Rlim}_m D(M_m)=0.                        \tag{10}
\]

The comparison alpha is an equivalence, theta_X is an equivalence, and
X is nonzero and genuinely upper-unbounded. There is **no global bound**
on the nilpotence exponents of the disappearing summands.

**Proof.** Present each stage as a product over all k, putting zero in
coordinates not yet born. Limits commute with products; for a fixed k,
discard the finite prefix. The C coordinate is constant identity.
For the U^{k+1} coordinate the Roos shift S_k has S_k^{k+1}=0, so

\[
(1-S_k)^{-1}=1+S_k+\cdots+S_k^k.                             \tag{11}
\]

This proves zero *derived* limit, including lim1, not just absence of
compatible vectors. The same finite inverse works after L and on D.
Commuting limits gives (10). Theorem 3 and its canonical projection
identifications prove alpha and theta_X are equivalences. For any
proposed exponent N choose k>=N; J_{k+1}^N is nonzero (apply it to the
last basis vector), so there is no nilpotence bound independent of k.
The global blockwise Roos inverse nevertheless exists: its kth output
uses a finite sum depending on k, which defines a map into the product.
It is not an infinite unproved geometric series.

This is stronger than the old zero-bond example: the actual limit is
nonzero and upper-unbounded; maps on arbitrarily large disappearing
blocks have arbitrarily long nonzero composites. It also shows that
the condition “for each target stage, sufficiently long composites
vanish” on the defect tower is enough here (each target has finitely
many nilpotent blocks), without a uniform exponent over target stages.
No classification of arbitrary pro-zero objects from cohomology alone
is claimed.

**Hostile control.** Choose h>=0 and replace J_{h+1} in (8) by the
identity at every bond where that block exists. Now the three limits
are respectively

\[
X\oplus U^{h+1}[-h],\qquad LX\oplus(LU)^{h+1}[-h],
\qquad V^{h+1}[-h].                                         \tag{12}
\]

Alpha is still an equivalence by (7) and finite exactness, but theta on
the actual limit fails since V is nonzero. Every mod-t^n observation
kills this surviving defect, since V is t-invertible. Thus finite
t-adic tests and the success of alpha do not decide the distinct theta
comparison. Nilpotence versus persistence of the *actual defect bonds*
is mathematically decisive.

## 5. Native checks, authority, and residual

After the parent's blind freeze, the full 163-line mirrored source
`general_solid.tex` of Brav–Konovalov, *Beilinson–Parshin adeles via solid
algebraic geometry*, arXiv:2403.08472v3, was read without modification.
Its SHA256 is
`ddf7a53a80bd6ad7e0a808908d12f9a57c11bb8dd5cbefd5f0de05a2b376527c`.
The separate source review gives exact anchors and source/local-proof
boundaries. In particular the upper-bounded source tensor lemma is not
applied to the upper-unbounded towers (6) or (8).

The native file uses exact rational matrices, rejects floats and Boolean
integers, checks Jordan nilpotence/minimality and both inverse identities,
checks the growing-bound falsifier, and checks kernel/cokernel degrees
of the Roos-fiber criterion on finite rational shadows. Periodic temporal
coordinates are used for nilpotent checks: no terminal truncation can
manufacture nilpotence of a bad identity bond. The identity hostile has
a genuine fixed vector. These finite shadows are not a solid evaluator
and do not establish an infinite theorem by sampling.

Source statements, new object-level proofs, symbolic closed-family
classifications, and finite arithmetic are separate authority classes.
All companion receipts are one mathematical lineage, not independent
training examples. No Lean proof, unrestricted product theorem, native
perfectoid object, descent proof, or benchmark discharge is asserted.

The strongest remaining frontier is an explicit family with nonzero
F and noninvertible 1-s_F, hence nonzero O, in this exact B/E receiver;
or a theorem excluding such a family under a substantially larger
independently proved guard. Failure of a common upper bound alone is
neither such a counterexample nor evidence of nonexistence. Formula (2)
names precisely the extra map that must be constructed and evaluated.
