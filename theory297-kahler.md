# Source-assisted reopening: Parseval incidence is not moment transport

Origin: frozen source questionQ4 retrieved `kcn-Parseval-rank-skip` in both
arms, and Q5 recovered Theory147's compression/Stinespring leakage. Main
then read `kahler-presentation-independence-sector.md` Theorem14,
`kahler-conjecture-5-8-verdict.md`, and
`theory147-Stinespring-defect-factor.md`. The source retrieval did not
construct the following operator-valued counterexample; it identified the
right older receiver to test manually.

The old scalar-frame presentation theorem remains unchanged: injective
constant frame T with T*WT=I, imposed linear dependency relations, fixed
quiver endpoints/weight and representation guards transports its moment
relation. In the Parseval case no metric repair is needed. This does not
license arbitrary noncentral operator-valued incidence coefficients.

For a loop operator a in a unital star algebra, define b_i=c_i a,
Phi(x)=sum_i c_i x c_i*, K=sum_i c_i* c_i. Direct expansion proves

 sum_i [b_i,b_i*]-[a,a*]
        = Phi(aa*)-aa* - a*(K-1)a.                    (1)

The RDIC coisometry condition sum_i c_i c_i*=1 says Phi is unital,
not Phi(aa*)=aa* or K=1. Even imposing both unitality and K=1 is
insufficient. In M2(Q), set

 X=[[0,1],[1,0]], Z=diag(1,-1), a=diag(1,0),
 c1=3X/5, c2=4Z/5.

Both sum_i ci ci*=1 and K=1 hold. The original moment[a,a*]=0,
while the new moment is diag(-9/25,9/25), nonzero with trace0.
Thus exact projection, equal trace, and even two-sided Parseval mass do
not supply a native Kähler moment comparison. The residue is an operator,
not a failure of dimension arithmetic.

A sufficient repair for this receiver is K=1 and Phi(aa*)=aa*.
Central scalar coefficients with sum|ci|^2=1 satisfy both. More generally
one can test the required family of positive operators in the fixed-point
space of Phi. To upgrade that test to an algebra map, the stronger
multiplicative-domain/intertwining conditions must be checked; a fixed
point of one aa* alone is not enough. Dependency relations and inverse
presentation maps are additional obligations even when (1) vanishes.

For the entire M_n(C) loop receiver, a unital trace-preserving channel
Phi preserves every loop moment iff Phi=id: taking a positive square root
of each positive x gives Phi(x)=x, and positive elements span M_n(C).
Conversely the identity channel plainly preserves them. This is a
universal receiver statement, not a theorem that every individual moment
test determines the channel. It sharply limits a wholesale noncentral
extension of the old scalar rank-skip rule.

The changed categorical-Kähler halo is therefore an exact new boundary
for the RDIC adapter, not a global Conjecture5.8 solution or counterexample.
Promising successor: classify noncentral coefficients fixing a specified
representation's moment family, with dependency-preserving inverse maps.
The broad benchmark obligations remain unchanged.
