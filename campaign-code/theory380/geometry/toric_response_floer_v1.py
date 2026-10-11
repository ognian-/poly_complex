"""Actual product-sphere reduction responses; symbolic Novikov disk data."""
from fractions import Fraction as Q
import json,pathlib,argparse

def rat(x):
 if isinstance(x,bool)or not isinstance(x,(str,int)):raise ValueError('rational string or integer required')
 try:return Q(x)
 except(Exception):raise ValueError('invalid rational')
def check(d):
 if not isinstance(d,dict)or d.get('schema')!='ToricResponseFloerInput-v1':raise ValueError('schema')
 if d.get('action')!='independent-standard-torus':raise ValueError('only independent T^n standard action; diagonal S1 is a different response')
 if d.get('brane')!='standard-toric-spin-with-declared-sign-local-system':raise ValueError('spin/local-system convention must be retained')
 aa=d.get('hemisphere_areas');ll=d.get('levels');hh=d.get('holonomies_after_first_factor_conjugation')
 if not isinstance(aa,list)or not 1<=len(aa)<=6:raise ValueError('one to six factors')
 n=len(aa)
 if not isinstance(ll,list)or len(ll)!=n or not isinstance(hh,list)or len(hh)!=2*n:raise ValueError('levels and holonomies array lengths')
 a=list(map(rat,aa));l=list(map(rat,ll));h=list(map(rat,hh))
 if any(x<=0 or abs(y)>=x for x,y in zip(a,l)):raise ValueError('free regular interior level and positive areas required')
 if any(x not in(-1,1)for x in h):raise ValueError('this exact implementation accepts the unitary rational signs ±1')
 potential={};der=[];hess=[];discs=[]
 def add(f,e,c):f[e]=f.get(e,Q(0))+c
 for i in range(n):
  for side,j in [('left',i),('right',n+i)]:
   ap,am=(a[i]+l[i],a[i]-l[i])if side=='left'else(a[i]-l[i],a[i]+l[i])
   dd={};hd={}
   for area,coefficient,bdry in [(ap,h[j],1),(am,1/h[j],-1)]:
    add(potential,area,coefficient);add(dd,area,bdry*coefficient);add(hd,area,coefficient)
    discs.append(dict(factor=i,side=side,area=str(area),boundary=bdry,maslov_index=2,signed_holonomy=str(coefficient)))
   der.append(dd);hess.append(hd)
 def ser(f):return [{'exponent':str(e),'coefficient':str(c)}for e,c in sorted(f.items())if c]
 curvature=ser(potential);critical=all(not ser(v)for v in der)
 return dict(schema='ToricResponseFloerResult-v1',status='checked',carrier=f'(P1)^{n} with independent T^{n} action; response in Y^- times Y',response_real_dimension=2*n,hemisphere_areas=list(map(str,a)),levels=list(map(str,l)),holonomies=list(map(str,h)),maslov_two_discs=discs,formal_Novikov_curvature=curvature,log_gradient=[ser(v)for v in der],diagonal_log_hessian=[ser(v)for v in hess],strongly_unobstructed_for_declared_brane=not curvature,critical=critical,Bott_Morse_Floer_rank_over_Complex_Novikov=2**(2*n)if critical else 0,authority='Exact symbolic disk data; Floer interpretation imports Cho-Oh Theorem 10.1 and toric disc classification. No quilt, continuation or original response functor computed.',automatic_promotions=0,native_composition=False)
def main():
 a=argparse.ArgumentParser();a.add_argument('--input',required=True);x=a.parse_args()
 try:print(json.dumps(check(json.loads(pathlib.Path(x.input).read_text())),indent=2))
 except(ValueError,TypeError,KeyError)as e:print(json.dumps(dict(schema='ToricResponseFloerResult-v1',status='guard-rejected',reason=str(e),automatic_promotions=0)));raise SystemExit(2)
if __name__=='__main__':main()
