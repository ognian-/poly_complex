"""Independent period normalization and changed-parameter source review."""
from sage.all import QQ, PolynomialRing, matrix, diagonal_matrix
import importlib.util
from pathlib import Path
import json
ROOT=Path(__file__).resolve().parents[3]
R=PolynomialRing(QQ,names=('t','s'));t,s=R.gens()
real=matrix(QQ,[[QQ(1)/3,0],[QQ(1)/3,1]])
complex=matrix(R,[[t,-t],[0,s]])
D=diagonal_matrix(QQ,[1,3]);coordinates=2*D*real.inverse()
tau=D*real.inverse()*complex
expected=matrix(R,[[3*t,-3*t],[-3*t,3*(t+s)]])
assert tau==expected and tau==tau.transpose()
assert coordinates==matrix(QQ,[[6,0],[-6,6]])
assert coordinates*real==2*D and coordinates*complex==2*tau
assert tau.det()==9*t*s  # same polynomial on imaginary parts for positivity
prime=diagonal_matrix(QQ,[QQ(1)/2,QQ(1)/6])*tau*diagonal_matrix(QQ,[1,QQ(1)/3])
assert prime==matrix(R,[[QQ(3)/2*t,-t/2],[-t/2,(t+s)/6]])
p=ROOT/'campaign-code/theory441/k3-source/polarization_theta_adapter_v1.py'
spec=importlib.util.spec_from_file_location('review441actualsource',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
valid=m.polarization('5/2');assert valid['polarization_type']==[1,3]
rep=m.theta_representation();assert rep['inversion_dimensions']=={'even':8,'odd':4}
# These are validation observations, not mathematical failures.
loose=[]
for key,kw in [('float-order',{'n':3.0}),('boolean-projection',{'kernel_second':True})]:
 try:m.polarization('5/2',**kw)
 except ValueError:pass
 else:loose.append(key)
print(json.dumps({'schema':'Theory441IndependentMarkedPeriodReview-v1','symbolic_period_identity':True,'coordinate_matrix':[[int(x)for x in row]for row in coordinates.rows()],'positive_cone_determinant':'9 Im(t) Im(s)','theta_prime_identity':True,'changed_actual_parameter':valid,'finite_theta_source_actions':rep['Heisenberg_projective_generator_checks'],'pre_publication_type_guard_observations':loose,'authority':'Exact finite/symbolic receiver identities; analytic embedding uses cited HNS source hypotheses.','automatic_promotions':0},indent=2))
