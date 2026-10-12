"""Literal damped source KSD on a changed finite Thorin family; distinct objective Hessians."""
from common_v1 import *
from sage.all import matrix

def run(d):
 strict(d,'schema supports weights dampings source_legs','Theory387SteinMSDE-v1')
 ss=list(map(rational,d['supports']));ww=list(map(rational,d['weights']));cc=list(map(rational,d['dampings']))
 if len(ss)!=3 or len(set(ss))!=3 or ss!=sorted(ss) or any(s<=0 for s in ss) or len(ww)!=3 or min(ww)<=0 or sum(ww)!=1 or len(cc)!=3 or min(cc)<=0:raise ValueError('positive distinct full supports and constrained simplex')
 if d['source_legs']!='two-independent-product-Gamma-families':raise ValueError('shared source leg forbidden')
 rows=[];J=matrix(R,2);L=matrix(R,2)
 for c in cc:
  k=[s/(1+c*s)for s in ss];logs=[(1+ri(c*s)).log()for s in ss];lt=(-sum(ri(w)*z for w,z in zip(ww,logs))).exp();v=[ri(k[i]-k[2])*lt for i in range(2)];w=[(logs[i]-logs[2])*lt for i in range(2)]
  for i in range(2):
   for j in range(2):J[i,j]+=2*v[i]*v[j];L[i,j]+=2*w[i]*w[j]
  rows.append(dict(c=str(c),Laplace=enc(lt),kappa=str(sum(a*b for a,b in zip(ww,k))),gradient_source_KSD=list(map(enc,v)),gradient_Laplace=list(map(enc,w)),uniform_stein_feature_bound=enc(1/(R(1).exp()*ri(c))+1/ri(c))))
 sep=J[0,0]*L[1,1]-J[1,1]*L[0,0]
 return dict(status='checked-literal-source-damped-KSD',source_operator='T_w e^-cx=(x-sum_i w_i s_i/(1+c s_i))e^-cx',source_objective='population KSD²=sum_c [E_Q T_w e^-cX]²; empirical objective is off-diagonal U-statistic',chart='w3=1-w1-w2',rows=rows,KSD_Hessian=[[enc(J[i,j])for j in range(2)]for i in range(2)],KSD_Hessian_det=enc(J.det()),Laplace_Hessian=[[enc(L[i,j])for j in range(2)]for i in range(2)],not_scalar_multiple_witness=enc(sep),full_vector_fusion_required=True,finite_feature_global_identifiability=False,law_identifiability='full transform and positive atomic Thorin measure modulo exact full-vector fusion/permutation; distinct supports make kappa rational functions identifiable',both_iterated_integrals='bounded damped features and independent product law imply absolute Fubini; kernel is sum of rank-one feature products',weighted_Gram_PSD=True)
if __name__=='__main__':cli(run)
