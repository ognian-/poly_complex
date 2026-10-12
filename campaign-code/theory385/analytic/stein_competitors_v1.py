"""Directed explicit atomic competitors for changed finite damped feature sets."""
from common_v1 import *
from sage.all import matrix,vector
import numpy as np
from scipy.optimize import linprog

def exact_k(c):
 a=(B(3)*B(ri(c))/4).sqrt();z=C(0,a);return -B(3)/4*(z.exp()*z.exp_integral_e(1)).imag()/a

def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','feature_count'} or d['schema']!='Theory385SteinCompetitors-v1':raise ValueError('schema')
 m=integer(d['feature_count'],2,6);cs=[Q(1)+Q(1,j+1) for j in range(1,m+1)];ks=[exact_k(c) for c in cs];nodes=[Q(j,16) for j in range(129)]+[Q(12),Q(16),Q(32)]
 def feature(x,c,k):return (B(ri(x))-k)*(-B(ri(c*x))).exp()
 rows=[[B(1) for x in nodes]]+[[feature(x,c,k) for x in nodes] for c,k in zip(cs,ks)];AA=np.array([[float(v.center()) for v in row] for row in rows]);target=[1]+[0]*m
 opt=linprog(np.array([float(x*x) for x in nodes]),A_eq=AA,b_eq=target,bounds=(0,None),method='highs')
 if not opt.success:return dict(status='bounded-competitor-search-failed',reason=opt.message,unbounded_absence_claim=False)
 inds=[i for i,w in enumerate(opt.x) if w>1e-8]
 if len(inds)!=m+1:return dict(status='bounded-rank-partial',support_count=len(inds),unbounded_absence_claim=False)
 MM=matrix(B,[[row[i] for i in inds] for row in rows]);weights=MM.inverse()*vector(B,target)
 if not all(w.lower()>0 for w in weights):raise ValueError('directed positive competitor weights not certified')
 return dict(status='certified-positive-atomic-competitor',features=list(map(str,cs)),nodes=[str(nodes[i])for i in inds],weights=[enc(w) for w in weights],feature_k=[enc(k) for k in ks],exact_definition='weights are the inverse of the displayed exact original-feature matrix times(1,0,...,0); directed balls certify positivity, not rounded equality',matrix_determinant=enc(MM.det()),original_target_is_continuous=True,finite_feature_identifies=False)
if __name__=='__main__':cli(run)
