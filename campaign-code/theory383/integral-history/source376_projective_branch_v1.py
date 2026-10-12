"""Literal source376 radix branch with projective arithmetic and full prefix guards."""
from pathlib import Path
from fractions import Fraction as Q
import runpy,json,argparse,sys
E=runpy.run_path('campaign-code/theory383/integral-history/eml_projective_v1.py');add,mul,inv,val=[E[k]for k in('add','mul','inv','val')]
def neg(p):return(-p[0],p[1])
def T(B,d,p):return mul(add((d,1),p),(1,B))
def Ti(B,d,p):return add(mul((B,1),p),(-d,1))
def execute(z):
 keys={'schema','radix','left_digit','read_digit','write_digit','direction','left','right'}
 if type(z)is not dict or set(z)!=keys or z['schema']!='Source376ProjectiveBranchInput-v1':raise ValueError('Exact schema required')
 B,l,a,b,d=[z[k]for k in('radix','left_digit','read_digit','write_digit','direction')]
 if type(B)is not int or B<3 or B>99 or B%2!=1 or any(type(x)is not int or x<1 or x>B-2 or x%2!=1 for x in(l,a,b))or type(d)is not int or d not in(-1,0,1):raise ValueError('Odd radix3..99, odd digits1..B−2, direction−1/0/1')
 L,R=E['pair'](z['left']),E['pair'](z['right'])
 if not Q(l,B)<=val(L)<=Q(l+1,B)or not Q(a,B)<=val(R)<=Q(a+1,B):raise ValueError('Full closed source prefix rectangle required')
 if d==1:Lp,Rp=T(B,b,L),Ti(B,a,R);Li,Ri=Ti(B,b,Lp),T(B,a,Rp)
 elif d==0:Lp,Rp=L,T(B,b,Ti(B,a,R));Li,Ri=Lp,T(B,a,Ti(B,b,Rp))
 else:Lp,Rp=Ti(B,l,L),T(B,l,T(B,b,Ti(B,a,R)));Li,Ri=T(B,l,Lp),T(B,a,Ti(B,b,Ti(B,l,Rp)))
 assert val(Li)==val(L)and val(Ri)==val(R)
 j=[Q(B)**(-d),Q(B)**d];assert j[0]*j[1]==1
 return dict(schema='Source376ProjectiveBranchResult-v1',status='checked',source_branch=dict(radix=B,left_digit=l,read_digit=a,write_digit=b,direction=d),source=[L,R],target=[Lp,Rp],inverse=[Li,Ri],target_values=[str(val(Lp)),str(val(Rp))],jacobian=[str(x)for x in j],hessian=[[0,0],[0,0]],determinant=1,full_closed_prefix_guard=True,actual_register_semantics='L is complete left stack nearest symbol first;R is complete right stack current symbol first; branch right pushes writtenb toL and pops reada fromR; branchleft pops l and pushesl,b onto old right tail.',allowed_recorder_table_membership='A supplied branch is assumed to be an allowed complete-symbol instruction; numeric digits alone do not reconstruct control/work/history/mark tracks.',primitive_scalar_unscaled_arithmetic=False,projective_pair_interpretation_required=True,native_forcing_constructed=False,automatic_promotions=0)
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  f=Path(a.input)
  if f.stat().st_size>10000:raise ValueError('Input byte limit10000')
  out=execute(json.loads(f.read_text()))
 except(ValueError,TypeError,KeyError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));return 2
 print(json.dumps(out,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())
