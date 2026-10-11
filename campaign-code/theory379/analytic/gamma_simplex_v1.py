"""Exact fixed-partition Gamma coordinates; no stochastic or native atlas claim."""
from fractions import Fraction as Q
from pathlib import Path
import json,argparse

def q(x):
 if isinstance(x,bool) or not isinstance(x,(str,int)) or len(str(x))>200:raise ValueError('rational input')
 v=Q(x)
 if max(v.numerator.bit_length(),v.denominator.bit_length())>512:raise ValueError('rational budget')
 return v

def determinant(M):
 A=[r[:] for r in M];det=Q(1)
 for i in range(len(A)):
  j=next((j for j in range(i,len(A)) if A[j][i]),None)
  if j is None:return Q(0)
  if j!=i:A[j],A[i]=A[i],A[j];det=-det
  p=A[i][i];det*=p
  for j in range(i+1,len(A)):
   t=A[j][i]/p
   for k in range(i,len(A)):A[j][k]-=t*A[i][k]
 return det

def run(d):
 if not isinstance(d,dict) or d.get('schema')!='Theory379GammaSimplexInput-v1' or set(d)-{'schema','masses','shapes','rate','labels'}:raise ValueError('schema or fields')
 x=[q(z) for z in d['masses']];a=[q(z) for z in d['shapes']];b=q(d['rate']);n=len(x)
 if not 2<=n<=16 or len(a)!=n or min(x+a+[b])<=0:raise ValueError('positive masses/shapes/rate and matching dimensions 2..16 required')
 labels=d['labels']
 if not isinstance(labels,list) or len(labels)!=n or any(not isinstance(s,str) or len(s)>80 for s in labels) or len(set(labels))!=n:raise ValueError('distinct retained labels')
 s=sum(x);p=[t/s for t in x];A=sum(a)
 # Map (s,p_0,...,p_{n-2}) -> (s p_0,...,s p_{n-2},s(1-sum p)).
 J=[[p[i]]+[s*Q((1 if i==j else -1 if i==n-1 else 0)) for j in range(n-1)] for i in range(n)]
 euclid=[[sum(J[k][i]*J[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
 inverse_mass=[[sum(J[k][i]*J[k][j]/x[k] for k in range(n)) for j in range(n)] for i in range(n)]
 tangent=[[Q(1,p[-1])+(Q(1,p[i]) if i==j else 0) for j in range(n-1)] for i in range(n-1)]
 assert abs(determinant(J))==s**(n-1)
 assert determinant(euclid)==s**(2*(n-1))
 assert inverse_mass[0][0]==1/s and all(inverse_mass[0][j]==0 for j in range(1,n))
 assert all(inverse_mass[i+1][j+1]==s*tangent[i][j] for i in range(n-1) for j in range(n-1))
 return {'schema':'Theory379GammaSimplexOutput-v1','status':'checked','total':s,'simplex':p,'inverse_masses':[s*z for z in p],'labels':labels,'shape_total':A,'Gamma_common_rate':b,'absolute_Jacobian':s**(n-1),'Jacobian':J,'Euclidean_pullback_metric':euclid,'inverse_mass_pullback_metric':inverse_mass,'simplex_multinomial_metric':tangent,'simplex_mean':[z/A for z in a],'simplex_covariance':[[a[i]*(A-a[i])/(A*A*(A+1)) if i==j else -a[i]*a[j]/(A*A*(A+1)) for j in range(n)] for i in range(n)],'coarse_fibre_dimension':n-1,'inverse_requires_total_simplex_and_labels':True,'density_factorization':'Gamma(sum shapes, common rate) times Dirichlet(shapes), with respect to ds dp_0 ... dp_(n-2)','inverse_mass_metric_is_declared_not_Euclidean':True,'mathematical_fixed_partition_only':True,'native_ports':0,'automatic_promotions':0}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);args=ap.parse_args()
 try:o=run(json.loads(Path(args.input).read_text()))
 except (ValueError,TypeError,KeyError,ZeroDivisionError) as e:print(json.dumps({'status':'guard-rejected','reason':str(e),'automatic_promotions':0}));raise SystemExit(2)
 print(json.dumps(o,default=str,indent=2))
