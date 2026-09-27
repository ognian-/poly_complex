# Theory284 — necessary inherited H3 input and support refinement

Frozen before the new finite character/weight checks. This is an explicit
outcome-informed mathematical design refinement, not a blind prediction.
No earlier design/evidence is overwritten. `automatic_promotions=0`.

Reading the necessary inherited global equivariant Thom--Sebastiani input
`theory278-hodge.md:105-126` suggests a stronger statement. The actual
G element (B,D,Q,H)=(1,7,0,0) belongs to the stabilizer from Theory279,
fixes a,q,h and swaps the two components b^4-d^4=+1,-1. Its action on
Htilde^0(F_g) is -1. Therefore it acts as -1 on the whole inherited
H^3(X)=Htilde^2(F_f) tensor Htilde^0(F_g), so H^3(X)^G=0 and eH^3(X)=0.

If the equivariance and group membership checks hold, localization makes
eH_D^4(Ytilde)->eH^4(Ytilde) injective, identifying I_e with the full
projected support group. Since the target is pure weight4, this support
group is pure. Its SNC lowest-weight presentation then gives

    I_e = coker[e sum_(i<j) H^0(D_i intersect D_j)(-2)
                    -> e sum_i H^2(D_i)(-1)].

The arrow is the alternating pushforward of each intersection's fundamental
class into the two divisors. All components, exceptional divisors and
intersections remain. This is a categorical presentation with uncomputed
geometric entries, not an evaluated matrix. It additionally predicts that
the projected weight5 and weight6 boundary-descent kernels vanish globally;
the reason is affine H3/localization, not a local singularity count.

Check in the companion: group membership and component swap; optionally
all49 factor characters against all512 elements as a reconstruction; total
degree-four SNC terms and the signed pair-intersection relation. Do not
replay any old H4 pairing or claim the finite list proves TS/MHS geometry.

Necessary old evidence pins:
- `theory278-hodge.md`:
  `61f5cbdc30ca2d23f33da5300179bd2df0eb4e984041377a45696c994e6313dc`.
- `theory278-main-integration.md`:
  `4d7d12482b57aa3fd85e11ebb0670557b8b3f3e4a79c2eaee82050d8446d98f9`.
- `theory279-hodge.md`:
  `45752163e48363ee4e48b4b42d42bedb511032ebb97c7aa567b8a70c8bbb56e5`.

Source-local reconstruction will use strictness of weight morphisms and
polarizable splitting, plus Lefschetz (1,1); none is inferred from a
numerical weight table. The main agent must independently review this
sharper conclusion before admitting any projected Hodge-cycle surjectivity.
