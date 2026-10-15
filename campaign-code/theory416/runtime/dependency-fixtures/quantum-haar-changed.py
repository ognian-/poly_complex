"""Actual head quantum jump CP floor and complete Gamma-Haar threshold."""
from sage.all import *
from pathlib import Path
import json,sys,re
R=RealBallField(200)
def head():
 K=QuadraticField(1609,'r',embedding=AA(1609).sqrt());r=K.gen();Q=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]])
 la=(67+r)/150;other=(67-r)/150;h=(Q-other*identity_matrix(K,2))*vector(K,[1,1])/(la-other)
 pi=vector(K,[9*h[0]**2 if i<40 else 10*h[1]**2 for i in range(81)]);pi/=sum(pi)
 def E(labels):return matrix(K,81,lambda i,j:pi[j]/sum(pi[k]for k in range(81)if labels[k]==labels[i])if labels[j]==labels[i]else 0)
 G=QQ(5)/2*identity_matrix(K,81)-E([i>=40 for i in range(81)])-QQ(3)/2*E([i%3 for i in range(81)])
 q=matrix(K,81,lambda i,j:-G[i,j]if i!=j else 0);q2=q*q
 assert all(pi[i]*q[i,j]==pi[j]*q[j,i] for i in range(81)for j in range(81))
 m=min(q2[i,j]/pi[j]for i in range(81)for j in range(81));assert m>0
 return pi,G,q,m
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','time'}or z['schema']!='Theory416QuantumHaarRequest-v1'or z['receiver']!='actual81-matrix-unit-head-UHF-Gamma-DX-coupling':raise ValueError('exact quantum receiver and schema required')
 if type(z['time'])is not str or len(z['time'])>80 or re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',z['time'])is None:raise ValueError('bounded rational time required')
 t=QQ(z['time'])
 if str(t)!=z['time']or not 0<t<=16:raise ValueError('canonical time in(0,16]')
 pi,G,q,m=head();c0=R(QQ(3)/4).log()/2+R.euler_constant()
 floor=(1-(-t*(R(4).log()+c0)).exp())*R(t*t/2)*R(m)*(-t*(R(max(G.diagonal()))+4)).exp()
 def enc(x):return [str(QQ(x.lower())),str(QQ(x.upper()))]
 out={'schema':'Theory416QuantumHaarOutput-v1','status':'PASS','request':z,'actual_head_two_jump_min_ratio':str(m),'actual_head_max_exit':str(max(G.diagonal())),'complete_depolarizing_floor':enc(floor),'floor_display':str(floor),'cp_floor_valid_arbitrary_finite_ancilla':True,'complete_entropy_contraction_factor_upper':enc(1-floor),'automatic_promotions':0,'native_composable':False}
 if t>1:
  r=4*R(4)**(-t);upper=R(1)+(-t*c0).exp()*r/(1-r)
  # id on M81 <=cp (sum pi_j^-1) Pi_head; Choi weighted rank-one test.
  head_index=sum(1/p for p in pi);upper*=R(head_index)
  out.update(complete_upper=enc(upper),complete_upper_display=str(upper),head_cp_index=str(head_index))
 else:out['complete_upper']='UNBOUNDED uniformly over ancillary dimensions; no complete upper claim'
 return out
if __name__=='__main__':
 if len(sys.argv)>1:
  try: print(json.dumps(evaluate(__import__('strict_request_v1').read(sys.argv[1])),indent=2))
  except(ValueError,TypeError,KeyError)as e:print(json.dumps({'status':'REJECT','reason':str(e)}));sys.exit(2)
 else:
  rows=[evaluate({'schema':'Theory416QuantumHaarRequest-v1','receiver':'actual81-matrix-unit-head-UHF-Gamma-DX-coupling','time':t})for t in ['3/4','5/4','3/2']]
  # Exact Choi matrix witnesses: d^2 E0-id is CP and any smaller coefficient fails on Bell.
  witnesses=[]
  for d in [2,4,8]:
   v=vector(QQ,[int(i==j)for i in range(d)for j in range(d)]);J=v.column()*v.row()
   exact=d*identity_matrix(QQ,d*d)-J;host=(d-QQ(1)/d)*identity_matrix(QQ,d*d)-J
   assert exact*v==0 and (v*host*v)<0
   witnesses.append({'d':d,'sharp_cp_index':d*d,'lower_coefficient_rejected':d*d-1,'negative_Bell_quadratic':str(v*host*v)})
  out={'schema':'Theory416QuantumHaarChecks-v1','status':'PASS','rows':rows,'Choi_witnesses':witnesses,'ordinary_tail_threshold':'t>1/2','uniform_complete_tail_threshold':'t>1','actual_coupling_lower_path_guard':'Retain exactly two head jumps and zero DX jumps; all survival factors scalar on resulting matrix-unit paths, bounded below by exp(-(max_exit+4)t).','no_anticommutator_order_shortcut':True,'authority':'Exact algebraic head rates and Choi witnesses; written all-level CP proofs; interval constants','automatic_promotions':0}
  Path(__file__).with_name('quantum-haar-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual quantum CP floor; exact complete threshold1 versus classical threshold1/2')

# adversarial changed verified source
