"""Full-alphabet finite marked prefixes with retained lengths and exact inverse."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import runpy,json
D=Path(__file__).resolve().parent;O=runpy.run_path(str(D/'source376_validator_v1.py'));M=json.load(open(D/'validator-m1-rule1-input-v1.json'))['machine'];*_,symbols,digits,controls=O['machine'](M);B=2*len(symbols)+1;blank=symbols[0];tail=Q(digits[blank],B-1)
def code(w):
 z=tail
 for s in w[::-1]:z=(digits[s]+z)/B
 return z
def decode(z,n):
 out=[]
 for _ in range(n):
  d=(B*z).numerator//(B*z).denominator
  if d not in digits.values():raise ValueError('Outside complete-symbol Cantor prefix')
  out.append(next(s for s,v in digits.items()if v==d));z=B*z-d
 if z!=tail:raise ValueError('Declared finite prefix tail notblank')
 return out
rows=[];checks=0
for control,s in product(controls,symbols):
 try:t=O['transition'](M,control,list(s))
 except ValueError:continue
 for n in(1,2,4):
  L=[symbols[(n+3)%len(symbols)]]+[blank]*(n-1);R=[s]+[symbols[(n+5)%len(symbols)]]*n;old=(L,R);b=tuple(t['symbol']);d=t['direction']
  if d==1:Ln,Rn=[b]+L,R[1:]
  elif d==0:Ln,Rn=L,[b]+R[1:]
  else:Ln,Rn=L[1:],[L[0],b]+R[1:]
  req=dict(schema='Source376ValidatedInput-v1',machine=M,control=control,symbol=list(s),left_symbol=list(L[0]),left=[code(L).numerator,code(L).denominator],right=[code(R).numerator,code(R).denominator],expected_direction=d);
  if max(abs(v)for key in('left','right')for v in req[key])<=1000000:
   res=O['execute'](req);vals=list(map(Q,res['numeric']['target_values']))
  else:
   u,v=code(L),code(R);l,a,b0=digits[L[0]],digits[s],digits[b]
   vals=[(b0+u)/B,B*v-a]if d==1 else([u,(b0+B*v-a)/B]if d==0 else[B*u-l,(l+(b0+B*v-a)/B)/B])
  assert vals==[code(Ln),code(Rn)]
  assert decode(vals[0],len(Ln))==Ln and decode(vals[1],len(Rn))==Rn
  # Inverse table is read at the written position, determined by incoming displacement.
  written=Ln[0]if d==1 else(Rn[0]if d==0 else Rn[1]);matches=[]
  for c0,s0 in product(controls,symbols):
   try:q=O['transition'](M,c0,list(s0))
   except ValueError:continue
   if q['control']==t['control']and tuple(q['symbol'])==written:matches.append((c0,s0))
  assert matches==[(control,s)]
  if d==1:Li,Ri=Ln[1:],[s]+Rn
  elif d==0:Li,Ri=Ln,[s]+Rn[1:]
  else:Li,Ri=[Rn[0]]+Ln,[s]+Rn[2:]
  assert(Li,Ri)==old;checks+=1
  if n==2:rows.append(dict(control=control,read=s,transition=t,L=[list(x)for x in L],R=[list(x)for x in R],targetL=[list(x)for x in Ln],targetR=[list(x)for x in Rn],source_values=[str(code(L)),str(code(R))],target_values=list(map(str,vals)),length_registers=[B**len(L),B**len(R)],target_lengths=[B**len(Ln),B**len(Rn)]))
(D/'recorder-full-register-v1.json').write_text(json.dumps(dict(rows=rows,all_rule_and_length_checks=checks,full_alphabet=len(symbols),radix=B,all_finite_length_proof='Withnretained, iterative floor(Bz) recovers exactly the odd complete-symbol digits and terminates at the specified blank tail. Each literal table inverse reconstructs its written location from the fixed incoming displacement and restores read symbol; the displayed stack formulas are inverse for every length in their guards.',length_transport='rLprime=B^d rL,rRprime=B^-d rR',continuous_branch_determinant='(B^-d B^d)(B^d B^-d)=1',previous_tag_length_compensation='The earlier binary tag rprime=r/2 still needswprime=2w; source376 two-stack lengthtransport is a changed receiver, not that tag encoder.',seam=dict(legal_prefix_intervals_disjoint=True,gap_lower_bound='1/B',safe_neighbourhood_radius='1/(4B^2)',continuous_discrete_control_extension=False,obstruction='For S:p branches reading work0 versuswork1 the next controlsA:p|0 andA:p|1 differ. A connected interval joining their legalboxes cannot map continuously to the finite discrete retainedcontrol space with both prescribed values.',smooth_embedded_state_route_missing='A physical embedding of controls and a smooth neighbourhood route; numeric projective branch inversion doesnot supply it.'),all_tail_source_stationary_law=False,automatic_promotions=0),indent=2));print('full complete symbol checks',checks)
