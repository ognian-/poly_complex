"""Actual tag length register and rational initialized-encoder root-count controls."""
from pathlib import Path
import runpy,json
T=runpy.run_path('campaign-code/theory379/integral-history/initialized_tag_v1.py');D=Path(__file__).resolve().parent

def extended(s,h,r):
 if type(s)is not int or type(h)is not int or type(r)is not int or h<1 or r<4 or r&(r-1)or not r<=s<2*r:raise ValueError('Actual initialized marker-length sheet: h>=1,r=2^n,n>=2,r<=s<2r')
 q=s%4;k=1+q%2
 return((s-q+r*k)//4,4*h+q,r//2)
def undo(sp,hp,rp):
 q=hp%4;k=1+q%2;r=2*rp;return(4*sp+q-r*k,(hp-q)//4,r)
rows=[]
for n in[2,3,5,8]:
 for s in range(2**n,2**(n+1)):
  for h in[1,7]:
   z=extended(s,h,2**n);assert z[:2]==T['step'](s,h,2,2,[[0],[1]])and undo(*z)==(s,h,2**n)
   assert z[2]<=z[0]<2*z[2]
  rows.append(dict(n=n,s=s,h=1,output=extended(s,1,2**n)))
certs=[]
for d in[1,2,3,8,16]:
 n=2
 while 2**(n-2)<=4*d:n+=1
 certs.append(dict(rational_numerator_denominator_degree_bound=d,lengths=[n,n+1],valid_prefix00_counts=[2**(n-2),2**(n-1)],cleared_first_identity_degree=2*d,cleared_second_identity_degree=4*d,translation_period=2**(n-2)))
out=dict(schema='Theory383RationalRecorder-v1',rational_encoder_theorem='Every two-coordinate rational map E=(P,Q), defined on all initialized valid source tails and their one-step images and intertwining T with H_k, is constant on h=1; no injective rational encoder exists.',root_count_certificates=certs,extra_register='r=2^length retained explicitly; branchq=smod4 has snew=(s−q+r(1+qmod2))/4,hnew=4h+q,rnew=r/2.',inverse='q=hnew mod4,r=2rnew,h=(hnew−q)/4,s=4snew+q−r(1+qmod2)',all_literal_tests=rows,checked_transitions=len(rows)*2,all_real_floor_seams_removed=False,Henon_conjugacy_constructed=False,full_376_recorder_identified_with_tag=False,branch_affine_determinant='1/2',fourth_compensating_register='Optionalwnew=2w gives determinant1; changed receiver only, no fluid realization inferred.',automatic_promotions=0)
(D/'recorder-rational-extra-v1.json').write_text(json.dumps(out,indent=2));print('extra register transitions',len(rows)*2,'rational degrees',len(certs))
