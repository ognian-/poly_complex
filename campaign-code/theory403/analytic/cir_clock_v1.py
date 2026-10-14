"""Actual b=0,A=3/2 stopped CIR: conditional physical duration and radius clock.
Zero refers here to the Laplace/BVP parameter, not to an invented zero shape.
"""
from sage.all import QQ,SR,var,diff,log,RealIntervalField
from pathlib import Path
import json
D=Path(__file__).parent;R=RealIntervalField(200)
z,B,a=var('z B a');u=((B-a)**2-(B-z)**2)/6
v=4*((B+z)/(B-z)*log(z/B)-(B+a)/(B-a)*log(a/B))
assert (diff(u,z,2)-2/(B-z)*diff(u,z)+1).simplify_full()==0
assert (diff(v,z,2)-2/(B-z)*diff(v,z)+4/z**2).simplify_full()==0
rows=[]
enc=lambda x:[str(R(x).lower().exact_rational()),str(R(x).upper().exact_rational())]
for aa in [QQ(1)/2,QQ(1)/4,QQ(1)/16,QQ(1)/256]:
 zz=QQ(1);bb=QQ(2);h=aa*(bb-zz)/(zz*(bb-aa));duration=((bb-aa)**2-(bb-zz)**2)/6
 clock=4*((R(bb)+zz)/(bb-zz)*(R(zz)/bb).log()-(R(bb)+aa)/(bb-aa)*(R(aa)/bb).log())
 assert clock.lower()>0
 rows.append(dict(lower_stop=str(aa),start_z=str(zz),upper_stop=str(bb),actual_lower_exit_probability=str(h),
  conditional_mean_physical_duration=str(duration),conditional_mean_inverse_radius_clock=enc(clock),
  independent_product_event_mass_if_declared=str(QQ(20)/81*h)))
out=dict(schema='Theory403ActualCIRConditionalClock-v1',
 receiver='Original b=0,A=3/2 radialCIR L=x dxx+(3/2)dx, z=2sqrt(x), generator dzz+(2/z)dz, fixed0<a<z<B; lower-exitconditioning h=a(B-z)/(z(B-a)).',
 conditioned_generator='dzz-2/(B-z)dz; a absorbing, B entrance/nonattainable under this conditioning.',
 duration='E_z[tau_a | tau_a<tau_B]=((B-a)^2-(B-z)^2)/6.',
 inverse_radius_clock='E_z[integral_0^tau_a dt/X_t | lowerexit]=4[(B+z)/(B-z)log(z/B)-(B+a)/(B-a)log(a/B)].',
 zero_parameter_interface='These are derivatives of the stopped joint Laplace transform at zero duration and inverse-radius parameters; verified by the inhomogeneous generator equations and fixed endpoint regularity.',
 changed_checks=rows,
 zero_boundary='Asa->0 the conditional mean physical duration has finite limit(B²-(B-z)²)/6, while the mean inverse-radius clock diverges like4log(1/a). Hence finite physicaltime cannot be replaced by the angular clock at this endpoint.',
 source_event_guard='The corrected polynomial20/81 event is now executable on literal finite source tapes. Its product with lower-exitmass is valid only on a declared independent path/history product. No original physical initialization or retained-tail semiconjugacy is inferred.',automatic_promotions=0,native_ports=0)
(D/'cir-clock-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('StoppedCIR physical duration and inverse-radius clock at four lower boundaries')
