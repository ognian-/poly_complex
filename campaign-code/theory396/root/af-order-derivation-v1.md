# Actual six-copy order classification

This is root research awaiting independent review and atlas admission. The
fixed input is the actual path-labelled395 A/B interleaving, including its
nontracial PF density in B_n and equal weights on each of the six copied
summands. A permutation of these copies is an explicit changed choice on this
receiver. It is not a dimension-based identification of A3 with a tensor tower.

Write coordinates i=3a+r with a in{0,1} and r in{0,1,2}. For a chosen copy
permutation pi, set ell(i)=floor(pi(i)/v), where v=6/d and d is the actual
number of endpoints in the stable component. The original endpoint algebra
has state-preserving expectation A(E_ij)=1_{ell(i)=ell(j)}E_ij. The changed
binary algebra M2 tensor I3 has the PF-preserving expectation

    R(E_(3a+r,3b+s)) = 1_(r=s)/3 sum_q E_(3a+q,3b+q).

The identity on the B_n factor is implicit. Both maps preserve its actual
possibly nontracial density, since the copied factor has the uniform state.

When r differs from s, AR and RA both vanish. On diagonal units a=b they
agree. For a=0,b=1,r=s, equality of AR and RA is precisely constancy in q of
the three indicators c_q=1_{ell(q)=ell(q+3)}. The reversed units give the same
condition. Thus the complete necessary and sufficient criterion is

    [A,R]=0 iff (c_0,c_1,c_2) is (0,0,0) or (1,1,1).

This is proved on a full matrix-unit basis. The independent-of-formula probe
composes both sparse expectations on every unit for all720 permutations and
all four actual endpoint types:103680 exact rational comparisons. It matches
this criterion in every case and retains the previous changed-order defect.

## Counts and a new commuting class

For d=1 the pinching is identity; for d=6 it is diagonal pinching. All720
orders commute in either case. For d=2, the endpoints partition six copies
into two triples. All c_q=1 is impossible because each triple would be a
union of pairs. All c_q=0 says each triple picks exactly one element from
each of three prescribed pairs. There are2^3/2=4 unordered partitions out
of10. Each has2!(3!)^2=72 labelled orders, giving288 commuting and432
noncommuting orders.

For d=3, endpoint blocks form a perfect matching. The all-one case is the
single prescribed matching{03,14,25}. The all-zero case avoids its three
edges. Inclusion-exclusion gives15-3*3+3*1-1=8 such matchings. Each endpoint
partition has3!(2!)^3=48 orders. Hence432 orders commute (48 all-one and384
all-zero), and288 do not. These combinatorial counts reconstruct the probe
without enumerating superoperators.

Let V=A_(n+1) minus B_n and U=B_(n+1) minus A_(n+1). If the projections
commute, put h=dim(range A intersect range R), equal to4 in the all-one
case and2 in the all-zero case. The joint detail ranks in the six-copy
factor are

    (V_binary,V_ternary,U_binary,U_ternary)
       = (h-1,36/d-h,4-h,36-36/d-4+h).

The d=3 all-one choice is a new class with ranks(3,8,0,24), unlike the
retained order's(1,10,2,22). One literal permutation is(0,2,4,1,3,5).
Here the whole binary subalgebra lies in the endpoint algebra. The other
classes reproduce the supplied395 joint dimensions. These dimensions are
multiplied by the actual component's dim(B_n), not by an invented common
matrix size.

The actual nine components have endpoint-type multiplicities1,2,2,4 for
d=1,2,3,6 respectively. Independent labelled choices at one refinement
therefore admit720^5*288^2*432^2 commuting tuples out of720^9, fraction36/625.
For independently selected orders at N successive refinements the fraction
is(36/625)^N. This finite counting statement uses the uniform distribution
on declared choices, not the PF state or a probability law on infinite
geometric objects.

## Infinite operators and retained guards

The actual interleaving makes all other A/source stage pairs nested. Thus
the criterion at every chosen six-copy refinement is sufficient for all
expectations, hence the martingale generators' spectral projections, to
commute strongly. The converse holds for commutation of all expectations.
No separate necessity claim for arbitrary combinations of generators is
needed. The general two-nested-comparison form/domain proof remains valid
even for noncommuting choices.

For globally commuting choices, the sharp global fractional comparison
constants stay1/9 and23/15. Every actual d=2 or d=6 component necessarily
has a two-dimensional U-binary sector, attaining b_0/6^2=4/36. Every type
has positive V-ternary rank, so t_n/6^(n+1) approaches23/15 from below.
The new d=3 class can remove its own U-binary sector but cannot remove the
actual d=2/d=6 components. Upper sharpness remains a limiting supremum.

Exchanging coordinates1 and3 gives endpoint blocks{03,12,45}. The exact
defect on E03 is -(E14+E25)/3. This is a successful negative mathematical
case, not an invalid input. A future checker must separately reject a
nonpermutation, altered PF copied state or wrong original carrier. The
classification covers permutations of the declared six copies; general
unitaries, unequal weights, geometric core maps, physical dynamics and
graph/Cstar realization are separate questions. No parent or benchmark gate
closes, and no native service has yet been admitted.
