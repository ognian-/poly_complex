# Theory348 integral top lattice, actual completion and quantitative transport

This packet extends the receiver mathematics pinned at baseline
`4a6c622c89bf83ec4c8e1172121af56cefdd0141`. The blind halo was already
semantically frozen before this constructor ran. The root task proposed the
omitted-root basis and a possible completed lifting constant; those suggestions
are disclosed hypotheses, not first-origin discoveries. The question/proposal/
probe/feedback entries in [theory348-integral-evidence.json](theory348-integral-evidence.json)
preserve that distinction. No new mirrored source was needed for these local
derivations; the inherited filling mechanism and its source authority remain
in Theory347. Dependencies are pinned by actual SHA256 digests in the evidence.

The two receivers have separate public names and actual cell inventories:

| Receiver | Chain ranks | Integral homology ranks | Attached four-cells |
|---|---|---|---|
| `retained-3-skeleton` | 81,324,486,324 | 1,4,6,84 | 0 |
| `completed-4-torus` | 81,324,486,324,81 | 1,4,6,4,1 | 81 |

The completed receiver is a new comparison target. Nothing changes the old
source's differential, top homology, or four-cell inventory. All degrees zero
through three keep exactly Theory345's historical lexicographic vertex order,
axis-subset order and increasing-axis orientation. Four-cell address `v` is
the same lexicographic vertex index, with axes `(0,1,2,3)` and orientation +1.
The evidence stores every actual signed four-cell boundary and its 24 signed
Freudenthal four-simplices, every basis cycle and dual, every comparison column,
every map column and every correction coefficient. It is not a digest-only
construction. `automatic_promotions=0`; there is no formal verification claim.

## Primitive retained top lattice and its integral dual

Write (i,p,H) for the tensor-circle coordinate inclusion, seam projection and
integral contraction in the explicitly completed receiver. Its tensor formula
gives

\[
 1-ip=\partial H+H\partial,\qquad pi=1,
 \tag{1}
\]

in all degrees zero through four, with (H_4=0). This extends the already
retained lower-degree identity, using actual newly attached four-cells in the
completed receiver. The executable certificate checks (1) on all 1,296
completed cell columns, all minimal basis inclusions and every differential
composition. The independently reconstructed signed incidences give ranks
80,240,240,80 over \(\mathbb F_3\), and rank80 for the last incidence over
\(\mathbb F_2\). These rank checks are controls; the integral splitting and
dual pairing supply the lattice proof.

Let (e_v) be the 81 four-cell basis elements in that new receiver and put

\[
 U=\sum_{v=0}^{80}e_v,\qquad B_v=\partial_4e_v.
 \tag{2}
\]

Each (B_v) is an actual eight-face integral cycle already present in the
retained source. It has norm \(\|B_v\|_1=8\), and is not a boundary there.
At a three-cell with missing axis (j), the coefficient of
\(\partial_4\sum x_ve_v\) is

\[
 (-1)^j\bigl(x_{v-e_j}-x_v\bigr).
 \tag{3}
\]

Consequently the kernel of \(\partial_4\) consists exactly of constant
integer potentials, because the periodic cubical dual graph is connected.
Thus \(\ker\partial_4=\mathbb ZU\), and \(\sum B_v=0\) is the only
integer relation among the 81 cycles. For any omitted root (r), the 80 cycles
\(B_v\), (v\ne r\), form an integral basis of this image.

For every retained top cycle (z), the completed identity (1) gives the
actual integral equality

\[
 z=\partial_4H_3z+i_3p_3z.
 \tag{4}
\]

The four coordinate tori (i_3(I)), for increasing three-axis sets (I), have
27 positively oriented cells, (p_3i_3=1), and (p_3\partial_4=0).
Equation (4) therefore proves the direct integral decomposition

\[
 H_3(C_{\mathrm{ret}};\mathbb Z)=\ker\partial_3
 =\bigoplus_{v\ne r}\mathbb Z B_v
 \ \oplus\!\!\bigoplus_{|I|=3}\mathbb Z i_3(I).
 \tag{5}
\]

This is a primitive 84-dimensional lattice, with no torsion or nonprimitive
period rescaling. It is not a scalar-rank substitution.

The promised integral dual is constructive. Define retained three-cochains

\[
 \lambda_v(z)=(H_3z)_v-(H_3z)_r\quad(v\ne r),
 \qquad \mu_I(z)=(p_3z)_I.
 \tag{6}
\]

Here (H_3) occurs only as the completed comparison used to compute integer
cochain rows. It does not expose any retained degree-four filling. Indeed,
public retained `contraction(3,...)` is zero. To verify (6), the degree-four
identity and (p_4(e_w)=1_{w=80}\) give

\[
 H_3\partial_4e_w=e_w-1_{w=80}U.
 \tag{7}
\]

Subtracting its (v) and (r) rows yields
\(\lambda_v(B_w)=\delta_{vw}\) for (w\ne r\). The tensor formula also
gives (H_3i_3=0), while the four seam rows satisfy
\(\mu_I(i_3(J))=\delta_{IJ}\) and \(\mu_I(B_w)=0\).
The evidence retains the full 84 by 84 identity pairing matrix and actual
integral cochains. This identity is an integral dual certificate, not merely
an independence assertion over a field.

For arbitrary three-chains, use the rows (6) as the retained top projection
\(P_3^{\mathrm{ret}}\), and use (5) as its inclusion. The retained homotopy
is the old (H_0,H_1,H_2\), with (H_3^{\mathrm{ret}}=0\). Then

\[
 1-I^{\mathrm{ret}}P^{\mathrm{ret}}
 =\partial H^{\mathrm{ret}}+H^{\mathrm{ret}}\partial.
 \tag{8}
\]

The top equality is (1) with the completed term \(\partial_4H_3\) absorbed
into the 80 retained basis cycles. All 1,215 retained columns and all 95
minimal basis generators are checked. The 84 coordinates therefore work on
the original source as an actual integral homology splitting.

## Root transport and a new bounded norm improvement

The root is a choice, not a canonical selector. If the boundary coordinates
at root (r) are (a_v\), extend them by (a_r=0\). Changing to root (s\)
gives

\[
 a'_v=a_v-a_s\quad(v\ne s),\qquad b'_I=b_I.
 \tag{9}
\]

This is an integral unimodular change of basis: its inverse swaps the roots.
It preserves every represented cycle because adding a constant to all 81
potential coefficients multiplies the zero relation \(\sum B_v=0\).
For distinct roots its boundary-coordinate \(\ell^1\) operator norm is 80
and its \(\ell^\infty\) operator norm is 2. Both are attained: the column
at the target root has 80 entries of absolute value one, while a row using
two distinct nonroot coordinates can take values (1\) and (-1\).
The evidence stores complete integral transport columns for the root changes
0→79,79→80,80→0.

The fixed existing marked tensor contraction permits a useful adaptive
choice. Exhausting all 81 omitted-root choices shows:

| Omitted root | Maximum boundary-dual row \(\ell^1\) norm | Full retained top projection \(\ell^1\) operator norm |
|---|---:|---:|
| 0 | 14 | 80 |
| 79, vertex (2,2,2,1) | 7 | 28 |
| 80 | 8 | 55 |

Root79 uniquely minimizes both quantities **within this fixed 81-root
family**. All boundary dual rows have \(\ell^\infty\) norm one, and the
four seam rows have \(\ell^1\) norm three. For root79, the maximum boundary
row is attained at (v=0\) and (v=2\), and the full projection column
maximum28 occurs at three-cell addresses316 and320. The complete81-row
norm table is retained. This is an exact finite combinatorial optimum for the
chosen contraction and cell marking; there is no claim of optimum over other
integral bases, all splittings or all metrics.

The retained homological lifting volume has the honest bounds

\[
 \frac1{16}\leq L_3^F(C_{\mathrm{ret}})\leq\frac12
 \quad(F\subset\mathbb R\text{ a subfield}).
 \tag{10}
\]

For the lower bound, the cochain (B_0/16\), viewed by its signed cell
coefficients, pairs to (1/2\) on the primitive eight-cell cycle (B_0\).
Every lift of the same class modulo integral periods pairs to

\(1/2+n\), (n\in\mathbb Z\), there, forcing norm at least1/16.
For the upper bound, every retained three-cochain is closed; center every
cell coefficient modulo integers to obtain a representative of norm at most
1/2. The exact retained homological lifting volume remains open. The sharp
**coefficient correction** bound is separately1/2, because coordinate rounding
keeps its zero outgoing coboundary and an entered coefficient1/2 forces error
at least1/2 for every integral corrected cochain. These two invariants are not
identified.

## Actual attachment, fold and transfer through degree four

The map from the retained source to the completed receiver is the identity
on its actual cell addresses. On its primitive top basis it sends
\(B_v\mapsto0\), filled by the actual new cell (e_v\), and
\(i_3(I)\mapsto i_3(I)\). Thus it kills precisely the primitive rank80
summand, preserves the four coordinate tori and has no effect on homology
below degree three. The completed fundamental class is the primitive actual
81-cell cycle (U\), whose seam projection is1.

The cellular quotient has ranks1,4,6,4,1 and zero differentials. The fold
\(q\) sums coefficients of equally addressed axis types. The transfer
\(T\) takes a quotient axis cell to all81 source cells of that type. Their
actual cell-level identity in every attached degree is

\[
 qT=81\,1.
 \tag{11}
\]

The fold on primitive completed homology multiplies in degrees0,1,2,3,4 by
1,3,9,27,81. The corresponding transfer multipliers are81,27,9,3,1.
In degree three on the retained source, (p_3T=3\) retains the four minimal
coordinates, but the full retained top transfer is

\[
 T_I=3i_3(I)+R_I,\qquad
 R_I\ne0,\quad p_3R_I=qR_I=0.
 \tag{12}
\]

Each (R_I\) has 54 nonzero retained boundary coordinates. It is a nonzero
source class, and the new completed receiver fills it. The evidence stores
the actual transfer, coordinate torus, correction, retained coordinates and
four-cell filler for all four (I\); all lower and top degree fold/transfer
columns are also retained. There is no division by81 integral cell map.

Missing a four-cell leaves boundary \(-B_v\) on the proposed all-one
fundamental chain; reversing one declared cell orientation while retaining
the all-one coefficients leaves \(-2B_v\). These detect the entered-cell
and orientation guards. An orientation change with appropriately changed
fundamental coefficients is a different marked presentation, not a homology
obstruction; deleting one cube need not restore a missing rank80 top class,
but it does eliminate this four-dimensional fundamental cycle.

## Complete top filler fibre and exact norm minima

For any integral retained cycle (R\) with (p_3R=0\), the completed receiver
has the actual filler (h=H_3R\). Equation (3) proves that **every** integral
completed filler is exactly

\[
 h+nU,\qquad n\in\mathbb Z.
 \tag{13}
\]

This is the complete choice fibre, not a bounded list of sampled fillers.
The source root-normalized potential from (6) is another member of that same
fibre. Root transport (9) consequently changes only its constant gauge.

Let (m\) be the median of the81 integer coefficients of (h\), including
zeros. Then (h-mU\) minimizes the integral \(\ell^1\) norm over (13), with
minimum \(\sum_v|h_v-m|\). This follows by the usual median inequality:
moving an integer center past a coefficient changes the slope by2; with81
coefficients the unique median value has at least41 coefficients on each side.
If (l=\min h_v\), (u=\max h_v\), then an integer midpoint minimizes
\(\ell^\infty\), with exact minimum
\(\lceil(u-l)/2\rceil\). The interval endpoints give the lower bound and
rounding their midpoint gives the upper bound. The executable
`top_filler_fibre` retains these actual two minimizers, their shifts, complete
coefficient histogram, root-normalized filler and full affine-family law.

For every top transfer correction (R_I\), its inherited tensor filler has
three coefficient values0,±1,±2, each repeated27 times. It has
\(\ell^1\) norm81. Median recentering gives an actual signed four-cell
filler with coefficients (-1,0,1\), each repeated27 times, proving

\[
 \min_{\partial_4h=R_I}\|h\|_1=54,
 \qquad \min_{\partial_4h=R_I}\|h\|_\infty=1.
 \tag{14}
\]

Both minima are taken over the **entire integral fibre**. This sharp improvement
is new receiver-local norm information beyond the rank and covering counts.
For the fixed four-simplex subdivision, its top simplex supports are disjoint
and every cube has24 simplices, so the associated minimum simplicial
\(\ell^1\) norm among these cubical subdivided fillers is1296; no claim is
made about arbitrary simplicial fillers outside that cubical image.

## Sharp completed degree-three lift and explicit correction

In the completed receiver only, the four primitive degree-three periods give

\[
 L_3^F(C_{\mathrm{full}})=\frac1{54}.
 \tag{15}
\]

For a closed cochain (z\), center its periods
\(\beta_I=z(i_3(I))\) as (c_I\in[-1/2,1/2)\), with
\(\beta_I-c_I=n_I\in\mathbb Z\). Assign the flat cochain (g\) the value
\(c_I/27\) on every addressed (I\)-cell. Opposite face values agree, so
\(\delta_3g=0\); its period is (c_I\), and its norm is at most1/54.
The integral seam cochain (p_3^*n\) gives a closed zero-period cochain
\(w=z-g-p_3^*n\). Dualizing the completed identity (1) gives
\(w=\delta_2H_2^*w\). Hence (g\) represents the same class modulo
integral periods. For the lower bound, take a half period on a primitive
27-cell coordinate torus: every representative has period (1/2+n\), so
its norm is at least1/54. The construction works over every real subfield;
the executable inputs are exact rational cochains.

Given an actual integral witness (f'\) for \(\delta_3f\), put (z=f-f'\),
construct (g,w\) as above, and let

\[
 h=-H_2^*w,\quad \widetilde h=\operatorname{center}(h),\quad
 \widetilde f=f-g+\delta_2\widetilde h.
 \tag{16}
\]

Because \(\delta_2h=-w\), the uncentered expression equals
\(f'+p_3^*n\) and is integral. Centering changes it by an integral
coboundary. The actual \(\delta_3\) remains unchanged and every
\(\partial_3\) column has six signed faces, giving

\[
 \|\widetilde f-f\|_\infty
 \leq\frac1{54}+\frac{6}{2}=\frac{163}{54}.
 \tag{17}
\]

This is a proved fixed-basis bound, not a sharp universal correction constant.
The positive fixture retains nonzero actual coboundary on77 four-cell
addresses. Its observed error is exactly1522/1053. All actual input cochains,
periods, windings, lifts, primitives, centered primitives and output integral
coefficients are retained.

The retained half-period cochain (B_0/16\) is not closed in the completed
receiver: its actual \(\delta_3\) is recorded. It therefore falsifies the
use of the four completed periods to discard the80 retained classes. A wrong
integral witness is rejected against the actual marked differential; integral
values alone never establish membership in the integral coboundary image.

## Executable validation, authority and successor

The public module [apoly/theory348_integral.py](apoly/theory348_integral.py)
exports `INPUT_SORT`, `OUTPUT_SORT`, `MODES`, `fixture(mode)`,
`receive_packet(packet)` and `certificate()`. Its three modes are retained
top lattice, actual completed four-cells and completed degree-three correction.
Public chain maps accept explicit `receiver` and exact literal integer chains;
`delta` accepts integers or `Fraction` coefficients. Retained degree-four
requests fail. Retained `delta(3,...)` is zero by its own attached chain
inventory. The correction interface permits varying actual rational inputs
and actual integral witnesses, but pins the coefficient, receiver, period,
orientation, degree and authority recipe. Floats, booleans, noncanonical
rational strings, false root labels, changed orientations and changed
covering periods are rejected.

Validation:

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly:tests python3 -m unittest test_theory348_integral -v
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=apoly python3 apoly/theory348_integral.py --output theory348-integral-evidence.json
```

Eight tests pass in the bounded native environment. They independently rebuild
all signed incidences, reconstruct ranks over two prime fields, check the
integral basis/dual matrix and split identities, reject a doubled nonprimitive
lattice substitution, exercise root changes and all quotient multiplicities,
test deleted/reversed cells, verify balanced fillers, and reject the receiver
and coefficient guards. The generated evidence is about3.2MB, below100MB.
No older mathematical file, corpus mirror, atlas, grammar or source file is
mutated. Root adjudication and recurrent halo/corpus/trajectory publication
remain the campaign root's responsibility.

Remaining mathematical debt is the exact retained top **homological** lifting
volume, optimization beyond the fixed omitted-root contraction family, and
arbitrary geometric realization or unrestricted polynomial pairing invariance.
The strongest successor is a typed min-congestion/period producer for the
84-dimensional retained quotient, comparing the sharp completed degree-three
lift with the primitive additional top periods and its actual cell norm.
The standing benchmark clients acquire no theorem promotion from this packet.
