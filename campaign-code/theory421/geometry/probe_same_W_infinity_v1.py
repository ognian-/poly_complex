from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(QQ,names=('q','V'));q,V=R.gens();ell=V*V-(1+2*q)*(1-3*q*q+QQ(10)/3*q**3);A=QQ(3)/2*(1-3*q*q+(1-q)*V)+5*q**3;B=4*A-4*q**3;Ac=A(V=-V);Bc=B(V=-V);assert (B*Bc-16*q**6).reduce([ell])==0
# On+infinityB isunit andminusconjugateS=1+4q³/B,N=16q³/B.
assert (Ac*B-(B+4*q**3)*q**3).reduce([ell])==0
Sminus=1+4*q**3/B;Nminus=16*q**3/B
# Exact localmodels: baseq=r²; V²=...; coefficientsA,B regularatV+1.
P=PolynomialRing(QQ,names=('r','V','u'));r,v,u=P.gens();ar=A(r*r,v);br=B(r*r,v);plus=u**4-ar*u*u+r**6*br;minus=r**6*br*u**4-(br+4*r**6)*u*u+16
assert plus(r=0,V=1)==u*u*(u*u-3);assert minus(r=0,V=1)==-12*u*u+16
# Finiteunramifiedbranches: plus q³t4−At²+B, minus B t4−(B+4q³)t²+16q³.
out=dict(schema='Theory421SameWInfinityHenselCharts-v1',status='PASS',base_chart='q=1/T,V=Z/T²,V²=(1+2q)(1−3q²+10q³/3)',plus_A=str(A),plus_B=str(B),norm_identity='B(V)B(-V)=16q^6; equivalentlyN(T,Z)N(T,-Z)=16',affine_N_is_unit=True,minus_regular_form={'S':'1+4q³/B(q,Vplus)','N':'16q³/B(q,Vplus)'},ramified_charts=[dict(base='q=r²,Vnear+1',original_t='u/r³',equation=str(plus),u0='±sqrt3',unit_derivative='±6sqrt3'),dict(base='q=r²,Vminus=-Vplus',original_t='r³u',equation=str(minus),u0='±2/sqrt3',unit_derivative='∓16sqrt3')],unramified_branches=[dict(base='q,Vnear+1',t0='±2',equation='q³t4−At²+B',unit_derivative='∓12'),dict(base='q,Vminus=-Vplus',t0='±1',equation='Bt4−(B+4q³)t²+16q³',unit_derivative='±24')],normalization_guard='Each uroot chosen above is simple ontheramifiedbase. r→−r exchanges signedu charts for the sameactualdegree2ramifiedpoint; do not count both asdifferentnormalizationpoints.',hostiles=['Thequadraticncover cannotbeetaleat eitherinfinity becausev(N)=±3.','Thetamelyramifiedcharts identifylocalbranches butdo notsupplyambientresolutionmaps/globalCechHom.'],remaining='Glue theseactualDnormalizationcharts toallsixnonfreeWstalksandcollision/eightdoublepointambientchains;computeCechHom,d2,reducedsemiregularity.',automatic_promotions=0)
(D/'same-W-infinity-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS exactaffineunit andbothinfinitynormalizationcharts')
