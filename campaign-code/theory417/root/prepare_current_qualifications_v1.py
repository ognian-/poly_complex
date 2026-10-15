"""Root's current receiver qualifications, awaiting final reviewed selection."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory417/';H=D+'root/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
Q=[]
def q(name,ns,done,left,ev):
 Q.append(dict(id='t417-current-'+name,consumer_test_ordinals=ns,completed_input=done,qualification=done,remaining_boundary=left,evidence=[pin(D+p)for p in ev],full_parent_closed=False,automatic_promotions=0))
q('full-principal-and-product',[23,24,29,32,33,76,78,80,81,82,86,87,88],
 'All174 integral relations of the actual192-divisor catalog have exact rational-function recipes. All312 original relations on the fixed352 product receiver have actual rational-equivalence witnesses, using156 functions on two fixed supports. Earlier missing60 and missing312 subclauses are completed inputs; currentv2 services preserve this qualification.',
 'General Chow/correspondence composition, moving supports, family descent, analytic precision and height bounds, non-complete-intersection reconstruction and original marking comparisons remain.',
 ['root/marking/principal174-compilation-v1.json','root/marking/product312-compilation-v1.json','root/marking/current-product312-guard-qualification-v1.json','review-marking/advisory-packet-v1.json'])
q('marked-conic',[23,24,29,32,33,76,78,80,81,82,86,88],
 'The actual marked residual C0+C3-C116 is reconstructed as a smooth split prime conic of multiplicity one; full normalized residue equality and two transverse I2 fibers are verified. The cubic annihilator has TOTAL dimension4 and quotient dimension1 by q times linear forms. The exact-input inverse criterion specializes existing complete-intersection period reconstruction; it is not claimed as a new general theorem.',
 'Find the remaining singular fibers and generic Jacobian/torsor equations; construct approximate-to-exact bounds and a non-complete-intersection improvement. The28 monomials span the relevant residue piece, not28 independent cohomology coordinates.',
 ['root/marking/residual-period-inverse-v2.json','root/marking/residual-fiber-intersection-v1.json','review-marking/advisory-packet-v1.json'])
q('coefficient-cover',[1,3,23,24,29,38,39,52,53,76,78,80,82,83,84,85,89],
 'The ordered pair of actual anti-conic coefficient equations supplies the selected degree144 NS marking cover; the Jacobian is432 Res(A,B)^2 and the compact normalization has genus49. Entire divisor classes continue through conic degeneracies inside the smooth K3 base: all96 branches are NOT claimed to remain smooth prime conics.',
 'Expanded prime component ideal, normalized boundary charts, degree16 quotient functions, function-level descent, transcendentalrank4 and original relative18/special84/integral134 comparisons remain.',
 ['root/marking/marking-cover-pair-v1.json','review-marking/advisory-packet-v1.json'])
q('Q8-twisted',[4,25,28,38,39,52,58,60,66,67,73,83,84,85],
 'The actual Q8 module has H2=(Z/2)^4; its literal central lift is identity on N but minus identity on the torsion-free module, so equivariant Hom(N_ab,M) and the twisted transgression domain vanish. H1 of the restricted preimage is(C2)^4 and this H2 injects. These are completed inputs, compatible with the new degree0..2 cellular-to-bar map and1984 face identities.',
 'Full preimage H2, full120 representation, coefficient-one nonsplitting detection, chain homotopy inverse, higher tracks and original geometric/cup/deRham marking remain.',
 ['root/marking/q8-bar-H2-v2.json','root/marking/q8-transgression-guard-v1.json','integral/q8-bar-comparison-v1.json.gz','integral/q8-face-chains-v1.json.gz','review-marking/advisory-packet-v1.json'])
q('mixed-quotient-gluing',[3,17,22,23,29,31,38,39,43,47,52,53,68,69,76,78,80,82,83,84,85],
 'The64 normal affine invariant charts already glue by actual overlap substitutions to the smooth abelian quotient. Each chart has rank128 over its polynomial base; descended4Theta has type(1,4,4) and h0=16. The earlier generic affine-gluing debt is completed.',
 'Explicit projective embedding/global sections, expanded saturated projective ideal, polarized dual maps and original marked comparisons remain. The original coupled fivefold polarization(1,1,2,6,24) is a distinct receiver.',
 ['geometry/mixed-normal-charts-output-v1.json','geometry/geometry-derivations-v1.md'])
q('same-W-sign',[20,21,24,31,32,33,50,80,81,86],
 'Actual opposite nonzero ramified summands have crossHom0 and crossExt1=Ext2=(N/B)^2. The computed local cocycle A_x=-partial_x d is the NEGATIVE of the pinned Lepri-Manetti source convention; negate it before inserting into source semiregularity formulas. Its local closedness and graded gauge homotopies are valid in this convention.',
 'Global Cech overlaps, exceptional charts, triple coherence, global Ext differential, reduced semiregularity and the original nonzero cycle remain to be combined on the same object.',
 ['geometry/same-W-cross-Atiyah-output-v1.json','geometry/geometry-derivations-v1.md'])
q('AS3-integral',[15,22,26,27,31,42,43,48,51,68],
 'The six actual AS3 second-kind forms have integral polar primitives and unit cup determinant1/100, so they give the full integral deRham lattice. All six affine/infinity Frobenius overlap corrections are constructed modulo9; omitting them fails. The original affine order-three deck lift remains obstructed.',
 'Reduce the glued Frobenius onto this full basis, then construct V, integral adjunction, actual quotient markings and positive-length/derived comparisons. This AS3 rank6 lattice is distinct from A5 rank4 and J7 rank6.',
 ['integral/as3-polar-basis-v1.json','integral/as3-integral-gluing-v1.json'])
q('normal-entropy',[9,10,12,30,34,35,45,56,59,62,64,65,70,71,74,75],
 'The existing normal CP floor gives finite-window entropy contraction with arbitrary normal spatial ancillary von Neumann algebra, by joint convexity and data processing. No ancillary approximation hypothesis is needed for this receiver. Retaining classical corner labels and both corner states still loses actual same-grade quantum cross-corner coherence.',
 'No instantaneous MLSI, optimal constant, singular-state or algebraic-tensor extension follows. Original full action, state/clock maps and entropy-production domains remain.',
 ['analytic/normal-ancillary-entropy-output-v1.json','analytic/af-retained-coherence-output-v2.json','analytic/primary-proofs-v1.md'])
q('heat-and-clock',[1,3,7,9,10,12,28,37,38,53,54,55,56,59,61,64,65,71,75,83],
 'Every entry of the original B81 heat is positive for every real t>=1/10. The actual B81 and unequal-PF generator have characteristic-polynomial gcd x; every same-time linear intertwiner has rank at most1. A unital map is the state reset, so a faithful same-time comparison on these exact receivers is obstructed.',
 'The sharp positivity onset, generator/time rescaling, weaker information comparison, physical clock and different actual L2 carrier remain open. The original cable nonclosability result is retained.',
 ['analytic/bidomain-continuous-output-v1.json','analytic/state-clock-intertwiner-output-v1.json'])
q('signed-uniform-top',[5,39],
 'Integral signed strands18/19 have H4=H5=H6=0. The -2 identity block on the free PBW module proves H6=0 uniformly in all internal degrees.',
 'Uniform lower H4/H5, signed F3/F3d and actual original geometric/cochain comparison remain.',
 ['integral/signed-higher-strands-v1.json.gz','integral/derivations-v1.md'])
q('quadratic-y',[6,7,11,14,36,40,44,53,56,63,65,72,75],
 'The complete time-dependent quadratic-y ansatz, including its irrational radial modes and time mode, forces A(t)=0 by the unique resonant logarithmic coefficient. It is a full obstruction for this specified ansatz, not merely the old stationary special case.',
 'Higher-y, nonpolynomial and unrestricted flows, all original twelve initialized endpoints, boundaries and a common physical clock remain.',
 ['integral/physical-quadratic-resonance-v1.json','integral/derivations-v1.md'])
q('octic-direction',[29,76,77,79],
 'The original restricted length-eight mark has u=aI+N and flat connection partial_a+N in the u basis. Coordinate pullback is T(+delta_a); coefficient-horizontal transport is T(-delta_a). The rank-one Cartier normal cone is relative to v=0; the full smooth-chart ideal((u-a)^8,v) has rank-two conormal.',
 'Original24 global residue/cycle columns, unrestricted ambient transitions and family comparison remain. trace(m_u)/8 recovers a only with8 invertible.',
 ['integral/octic-marked-jet-v1.json','integral/derivations-v1.md'])
q('W1-absolute',[15,22,26,27,31,42,43,48,51,68],
 'The full absolute W1 coefficient/dt complexes over F3[t^3] have H ranks4/7/3 and9/18/9, with actual map ranks3/3/0. These are completed ordinary deRham inputs. Positive-length basic-Witt coefficient formulas force additional dt terms.',
 'Full positive-length quotient with coefficients, polynomial multiplication, F/V/R comparison cone, negative cotangent maps, PD/Nygaard and solid limits remain. Coincidental rank7 does not identify different cohomological degrees.',
 ['analytic/witt-base-dt-output-v1.json','analytic/primary-proofs-v1.md'])
q('coupled-B0',[2,16,38,39,46,60,73,83],
 'The coupled three-component commutator has homological Bogomolov quotient H2/M0=Z^3; its Q/Z-dual is(Q/Z)^3. Each single-coordinate quotient has zero such obstruction. These conventions must remain distinct.',
 'This explicit torsion-free nilpotent group and torus bundle are new receivers, not an identification with the original geometric fundamental group or a Hodge-type claim.',
 ['integral/derivations-v1.md'])
q('cubic-third-order',[17,18,19,68],
 'All120 mixed cubic obstruction coefficients vanish for the actual eight tangent directions after the retained quadratic corrections; all their combinations extend through order3.',
 'All-order effectivity, global deformation and a new nonzero cycle beyond the existing carrier are not established.',
 ['geometry/cubic-third-order-output-v1.json'])
q('elliptic-integral',[15,21,22,23,31,52,53,68,83,84,85,86],
 'The actual Eplus cover has a declared cut marking adapted to its covering character. Transfer and Prym are primitive, have cups2J and combine with index4 gluing(C2)^2; division by2 trace is not an integral splitting.',
 'The declared cut basis is not the original Work2, NS18 or integral134 marking; actual marked comparison and global same-W assembly remain.',
 ['analytic/eplus-integral-gluing-output-v2.json','analytic/primary-proofs-v1.md'])
p=R/H/'current-qualification-proposals-v1.json';out=dict(schema='Theory417RootQualificationProposals-v1',automatic_promotions=0,root_adjudicated=False,authority='Explicit root integration proposals; final mathematical selection must pin all relevant independent reviews and adopt these qualifications.',qualifications=Q)
b=(json.dumps(out,indent=2,ensure_ascii=False)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);print({'qualifications':len(Q)})
