"""Keep all correlated coordinates through the actual reciprocal-cubic overlap."""
from common_v1 import *
import sympy as S

def run(d):
 strict(d,'schema probability y original_force','Theory388RuledCorrelated-v1');p=rational(d['probability']);yy=list(map(rational,d['y']))
 if not 0<p<1 or len(yy)!=3 or min(yy)<=0 or d['original_force']!='not-supplied':raise ValueError('attainable common event, retained full source coordinate and honest force boundary')
 y=S.symbols('y1:4',positive=True);z=y[0]/8;W=y[1]+z*z;q=W+z**3;F=S.Matrix([z,1/q,y[2]]);J=F.jacobian(y);a11,a12,a13,a22,a23,a33=S.symbols('a11 a12 a13 a22 a23 a33');A=S.Matrix([[a11,a12,a13],[a12,a22,a23],[a13,a23,a33]]);b=S.Matrix(S.symbols('b1:4'));sym=S.simplify(J*A*J.T);drift=S.simplify(J*b+S.Matrix([sum(A[i,j]*S.diff(f,y[i],y[j])for i in range(3)for j in range(3))for f in F]));det=S.factor(J.det());assert S.simplify(det+1/(8*q*q))==0
 sub=dict(zip(y,[S.Rational(str(v))for v in yy]));return dict(status='checked-full-correlated-Ito-overlap',event_mass=str(p*(1-p)),map=[str(f)for f in F],all_three_source_coordinates_retained=True,Jacobian_determinant=str(det),symbol=[[str(v)for v in row]for row in sym.tolist()],drift=[str(v)for v in drift],density_transform='pi_chart=8q²*pi_Y; q=W+z³; orientation negative, mass uses absolute Jacobian',declared_y=list(map(str,yy)),q_at_declared_y=str(q.subs(sub)),source_correlated_metric_receipt='correlated-output-v1.json',original_recorder_deterministic_symbol=0,source_metric_symbol_rank=3,original_Psi_equal_to_local_diffusion=False,original_force_supplied=False,matching_rule='coordinate change of the new metric diffusion only; no original object/force identification from the overlap',separating_test='quadratic core f_i f_j gives full nonzero A_ij whereas deterministic recorder derivation has zero carré')
if __name__=='__main__':cli(run)
