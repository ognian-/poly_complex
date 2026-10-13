"""Actual singular Witt Frobenius-kernel tapes and a Verschiebung coefficient hostile."""
from pathlib import Path
import json
D=Path(__file__).parent
# On I=(e^4) in F3[e]/e^10, I^3=0. The additive Witt carry polynomials
# have total degree>=3, so W_n(I) is coordinatewise additive, Frobenius zero.
rows=[]
for n in [2,3,5]:
 basis=[(k,e)for k in range(n)for e in range(4,10)]
 F=[None for _ in basis];V=[(k+1,e)if k+1<n else None for k,e in basis]
 assert len(basis)==6*n and all(3*e>=10 for k,e in basis)
 rows.append({'Witt_length':n,'kernel_basis_coordinate_exponents':basis,'Frobenius_zero':True,'Verschiebung_shift':V,'additive_dimension_F3':6*n,'multiplication_by3_zero':True,'finite_V_endpoint_kernel_dimension':6})
# Actual Teichmuller coefficient multiplication acts as [a] (x0,x1,..)=(a*x0,a^3*x1,..).
host=[]
for a in [2,3]:
 left=a+4;right=3*a+4
 assert left<10 and right>=10
 host.append({'coefficient':'[e^'+str(a)+']','input':'[e^4]','V_coefficient_times_input':'V([e^'+str(left)+']) !=0 inW2','coefficient_times_V_input':'V([e^'+str(right)+'])=0','V_does_not_commute_with_original_coefficient':True})
out={'schema':'Theory401SingularWittMemorySector-v1','tests':[26,27,48],'rows':rows,'full_Witt_argument':'For R=F3[e]/e10, F_W acts coordinatewise cubing on W(R). K=kerF_W has allWittcoordinates inI=(e4); FV=VF=3 yields3K=0 and V(K)subsetK. FullV is injective; finite truncation has its named endpointkernel.','bilateral_operators':'On the additivebilateral tape, F_seq x_h=F_W(x_(h+1)), V_seq x_h=V_W(x_(h-1)). They satisfyFV=VF=3 withoutinverseFrobenius. Restrictionh>=0 hasVdefect V_W(x_-1) at0.','new_nonzero_sector':'Tapes supportedh>=0 withcoefficientsinK form anonzeroF/V-invariant subspace, becauseF_seq=0 andV_seq shiftsright. Bothrestrictionrelationshold andFV=VF=3=0 there. Teich(e4) atcoordinate0 is anexplicitnonzero witness. Thus theperfect3-torsion-freeno-subspaceresult doesnotextendto thissingular3-torsionsector.','coefficient_hostiles':host,'original_transition_guard':'Thisdoesnot repairtheactualnonconstantmatrixtransitionT_h. AlreadyTeich(e²)andTeich(e³)fail tocommutewithVonthewitness, exactlythepowersappearingintheoriginalshiftedmatrix. A validfullmap mustsupplyWittsemilinearcoefficientcovariance andallboundaryhistory, notjustFV.','completed_comparison':'Theactual9negativecotangentclasses, bothkernelandcokernel oftheoriginalcomparison, Galoisdescentandcompleted/solidtensor topologyremain. FullF/Vrelations here concernadditivegroups; W(R)-linearityisnotasserted.','next':'Use the newW2one-formFrobenius lifts fromintegral-history as a separateformdegreeproducer, thenconstruct compatiblematrix-transition/cotangentdifferentials acrossdegrees andevaluate thecompletedcomparison cone.','automatic_promotions':0,'native_ports':0}
(D/'singular-memory-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('singular torsion dimensions',[r['additive_dimension_F3']for r in rows],'coefficient hostiles',len(host))
