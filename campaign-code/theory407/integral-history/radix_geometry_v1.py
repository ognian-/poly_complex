"""Exact finite-alphabet source376 branch geometry, including full closed intervals."""
from fractions import Fraction as F

def builder(machine,result):
 source=result['execution']['source_initialization'];sigma=int(source['alphabet_cardinality']);q=int(source['finite_state_count']);qnorm=q+1;r=(q-1)*sigma
 alphabet=2*sigma*(r+2);base=2*alphabet+1;controls=3*qnorm+2*r;kappa=F(1,32*controls);y0=F(3,8)
 es,ew=machine['encode_state'],machine['encode_symbol']
 def letter(z):
  a,h,m=z
  hc=0 if h=='E' else 1 if h=='P' else 2+es(h[0])*sigma+ew(h[1])
  assert 0<=hc<r+2 and m in (0,1)
  return 2*(ew(a)+sigma*hc)+m
 def control(z):
  t,v=z
  c=3*es(v)+{'S':0,'F':1,'L':2}[t] if t in ('S','F','L') else 3*qnorm+2*(es(v[0])*sigma+ew(v[1]))+{'A':0,'R':1}[t]
  assert 0<=c<controls
  terminal=t=='S'and v[0]=='halt'
  return c,F(3,4) + 2*c*kappa if terminal else F(1,8)+2*c*kappa
 def interval(d):return [F(d,base),F(d+1,base)]
 def prefix(d,I):return [(d+x)/base for x in I]
 def probe(old,read,new,write,move,left):
  a,b,l=[2*letter(z)+1 for z in [read,write,left]];il,ia,ib=interval(l),interval(a),interval(b);ci,cs=control(old);cj,ct=control(new)
  if move==1: target=[prefix(b,il),[F(0),F(1)]];offset=[F(b,base),F(-a)];scales=[F(1,base),F(base)]
  elif move==0:target=[il,ib];offset=[F(0),F(b-a,base)];scales=[F(1),F(1)]
  elif move==-1:target=[[F(0),F(1)],prefix(l,ib)];offset=[F(-l),F(l,base)+F(b-a,base*base)];scales=[F(base),F(1,base)]
  else:raise ValueError('move')
  assert scales[0]*scales[1]==1
  for d,I in enumerate([il,ia]):assert [scales[d]*x+offset[d]for x in I]==target[d]
  sources=[[cs+kappa*x for x in il],[y0+kappa*x for x in ia]];targets=[[ct+kappa*x for x in target[0]],[y0+kappa*x for x in target[1]]]
  return {'source_control':str(ci),'target_control':str(cj),'move':move,'source_rectangle':[[str(x)for x in I]for I in sources],'full_target_rectangle':[[str(x)for x in I]for I in targets],'linear_scales':list(map(str,scales)),'determinant':'1','complete_letter_codes':list(map(str,[letter(read),letter(write),letter(left)])),'closed_rectangle_image_checked':True}
 return probe,{'complete_alphabet_cardinality':str(alphabet),'radix':str(base),'normalized_control_count':str(controls),'kappa':str(kappa),'universal_separate_gap_bound':str(kappa/base**2),'source':'OAI376 main.tex radix-table and separate-source-target-gap lemma lines653-755','physical_scope':'Numerical rational planar branch maps on complete closed rectangles, using all possible finite symbols via explicit encodings. The forcing construction, common initialized source observables and prescribed weightedforce are separate.'}
