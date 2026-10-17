"""Fractional Gamma-survival source mechanism on the actual Thorin law."""
from sage.all import *
from pathlib import Path
import importlib.util
from service_common_v1 import run,rational
spec=importlib.util.spec_from_file_location('old427normalizer',Path('campaign-code/theory427/analytic/selected_normalizer_v1.py'));old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
R=old.R;C=old.C;laplace=old.laplace
def selected(s,alpha,a,U):
 p=a.numerator();q=a.denominator();cc=R.pi().__mul__(a).sin()/R.pi()
 def f(u,analytic):return q*u**(q-p-1)*laplace(C(s)+1+u**q,alpha,analytic)/(1+u**q)
 val=sum((C.integral(f,j,j+1,abs_tol=QQ(1)/10**29,rel_tol=QQ(1)/10**27,eval_limit=80000,depth_limit=40).real()for j in range(U)),R(0))
 if not val.is_finite():raise ValueError('certified quadrature budget exhausted')
 tail=cc*q/p*laplace(C(s+1+U**q),alpha).real()/U**p
 out=laplace(C(s),alpha).real()-cc*val-R(tail.upper()/2,tail.upper()/2)
 return out,tail
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','alpha','selection_shape','s','cutoff','difference_step'}or z['schema']!='Theory428SelectedFractionalRequest-v1'or z['receiver']!='original-k1-r2-b3over4-Gamma-Thorin-selected':raise ValueError('exact actual selected law required')
 alpha=rational(z['alpha'],QQ,QQ(1)/2,4);a=rational(z['selection_shape'],QQ,QQ(1)/8,QQ(7)/8);s=rational(z['s'],QQ,QQ(1)/4,4);h=rational(z['difference_step'],QQ,QQ(1)/1024,QQ(1)/16);U=z['cutoff']
 if a.denominator()>8 or type(U)is not int or not 8<=U<=64 or h>=s/2:raise ValueError('rational shape denominator<=8, cutoff8..64 and step<s/2 required')
 n0,t0=selected(QQ(0),alpha,a,U);ns,ts=selected(s,alpha,a,U);nm,tm=selected(s-h,alpha,a,U);np,tp=selected(s+h,alpha,a,U)
 if min(n0.lower(),ns.lower(),nm.lower(),np.lower())<=0:raise ValueError('budget insufficient for positive selected numerator/denominator')
 d=(np-nm)/(2*h);dd=(np-2*ns+nm)/(h*h);e3=R(h*h)/6*(3/(R(1).exp()*(s-h)))**3;e4=R(h*h)/12*(4/(R(1).exp()*(s-h)))**4
 d+=R(0,e3.upper());dd+=R(0,e4.upper());score=-d/ns;variance=dd/ns-score*score
 if score.lower()<=0 or variance.lower()<=0:raise ValueError('budget insufficient for positive tilted mean/variance')
 assert (1-laplace(C(1),alpha).real()).lower()>0
 return dict(schema='Theory428SelectedFractionalOutput-v1',status='PASS',request=z,normalizer=str(n0),normalizer_interval=[str(QQ(n0.lower())),str(QQ(n0.upper()))],normalized_transform=str(ns/n0),selected_tilt_mean=str(score),selected_tilt_variance=str(variance),first_transform_derivative=str(d),second_transform_derivative=str(dd),tail_bounds=list(map(str,[t0,ts,tm,tp])),finite_difference_error_bounds=list(map(str,[e3,e4])),identity='N_a(s)=L(s)-sin(pi*a)/pi*integral_1^infinity L(s+v)*(v-1)^(-a)/v dv, 0<a<1. For a=p/q substitute v=1+u^q.',tail_proof='Tail<=sin(pi*a)/pi*(q/p)*U^(-p)*L(s+1+U^q)=O(U^(-p-q*alpha)); positive omitted mass is subtracted with its sign.',source='DLMF8.6.4 after t=x(v-1), Euler reflection, and positive Tonelli on the literal original law',derivative_guard='These are exponential-tilt mean and variance of the selected scalar law, not its x-density score, original81 Fisher/RKHS or geometric observer.',remaining='Other shapes>=1 use inherited general adapters; whole complex/Fox-H continuation, original81 inverse chart and physical/native clock remain.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
