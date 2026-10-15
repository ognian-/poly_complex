"""Changed k2 observer center and quantitative overlap from a verified Hessian."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=RealBallField(220);j=json.load(open('campaign-code/theory412/analytic/thorin-k2-output-v1.json'));J=matrix(R,[[R(x)for x in row]for row in j['jacobian']]);H=QQ(200000);N=QQ(16623);shift=QQ(6)/10**12;rho=QQ(8)/10**12
assert max(sum(abs(x)for x in row)for row in J.inverse().rows())<N
# Only k changes at the center: eachentry varies by <=H*shift, rownorm4Hshift.
center_q=4*N*H*shift;Nnew=N/(1-center_q);local_q=16*Nnew*H*rho
assert center_q<1 and local_q<QQ(1)/2
# Independent interval perturbation of every entry at changed center.
Jnew=J.apply_map(lambda x:x+R(0,H*shift));det=Jnew.det()
# Both full cubes are covered by the radius1/4 common Hessian domain.
assert shift+rho<QQ(1)/4;overlap_low=shift-rho;overlap_high=rho;assert overlap_low<overlap_high
out=dict(schema='Theory414K2ObserverOverlap-v1',status='PASS',coordinates=['logalpha','logb+gamma*r','k','r'],original_center=['log(5/2)','log(3/4)+2gamma','2','2'],changed_center_k=str(2+shift),other_center_coordinates_unchanged=True,changed_Jacobian_entry_balls=[[str(x)for x in row]for row in Jnew.rows()],naive_determinant_ball=str(det),naive_determinant_wraps_zero=bool(det.contains_zero()),invertibility_certificate='Neumann: ||J0^-1(Jnew-J0)||_infty<=center_q<1; directdeterminantinterval wraps and is not thecertificate.',changed_inverse_norm_bound=str(Nnew),center_perturbation_q=str(center_q),local_cube_radius=str(rho),preconditioned_local_q=str(local_q),inverse_Lipschitz_bound=str(2*Nnew),output_cube_radius=str(rho/(2*Nnew)),overlap_k_displacement_interval=[str(overlap_low),str(overlap_high)],chart_transition='Both parametercharts use the same fouractualLaplace observers and Euler-shearedcoordinates. On their nonempty overlap the inverse branches coincide by the common parameter-space injectivity argument. Their transition in parametercoordinates is the exact center translation by6e-12 in k.',Fisher_guard='No actual selected-density score L2 Gram has been supplied. J is a four-observer derivative; J^T J is an observer pullback metric, not automatically Fisher or geometriccup/polarization.',remaining='Usefullarger radii, a compactcover with effective selection, general k,r centers/globalinverse and actual Fisher/native-law maps.',automatic_promotions=0,native_composable=False)
(D/'observer-overlap-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS changedkcenter and overlap',local_q)
