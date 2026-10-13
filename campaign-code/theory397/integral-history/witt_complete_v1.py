from pathlib import Path
from sage.all import *
import json
D=Path(__file__).parent
s=Path('campaign-code/theory395/integral-history/witt3_forms_v1.py').read_text();ns={'__file__':str(D/'witt_projection_v1.py')};exec(s[:s.index('out=dict')],ns)
A,tt,vv,ww,uu,mons,mods,normal,relations=[ns[k]for k in['A','tt','vv','ww','uu','mons','mods','normal','relations']]
def diff(p):
 return vector(ZZ,list(sum((list(normal(p.derivative(x)))for x in A.gens()),[])))
def multform(p,v):return vector(ZZ,sum((list(normal(p*sum(v[q*20+i]*mons[i]for i in range(20))))for q in range(4)),[]))
Va=[A(4),ww,2*vv,uu,4*tt,tt*ww,2*tt*vv,tt*uu,4*tt**2,tt**2*ww];forced=[];labels=[]
for a in range(10):
 for b in range(1,10):
  n=a+b
  if n%4==0:rhs=multform(4*b*tt**(n//4-1),diff(tt));rel=multform(Va[a],diff(Va[b]))-rhs
  elif n%2:rhs=4*b*inverse_mod(n,8)*diff(Va[n]if n<10 else A.zero());rel=multform(Va[a],diff(Va[b]))-rhs
  else:
   rr=n//2; rhs=4*b*inverse_mod(rr,8)*diff(tt**((rr-1)//2)*vv);rel=multform(Va[a],diff(Va[b]))-rhs
  forced.append(rel);labels.append([a,b])
# Explicit genuinelynewnondivisibleprojectionidentities.
for p in[ww,uu]:forced.append(multform(p,diff(tt)))
forced.append(multform(uu,diff(ww))-4*diff(tt))
forced.append(multform(ww,diff(uu))-12*diff(tt))
oldL=matrix(ZZ,relations).transpose();S,U,V=oldL.smith_form();bad=[]
for i,r in enumerate(forced):
 rr=U*r
 if any(rr[j]%S[j,j]for j in range(80)):bad.append(i)
full=list(relations)
for r in forced:
 for m in mons:full.append(multform(m,r))
newL=matrix(ZZ,full).row_module().basis_matrix().transpose();SN,UN,VN=newL.smith_form();sm=[abs(int(x))for x in SN.diagonal()if abs(x)>1]
assert all(all((UN*r)[j]%SN[j,j]==0 for j in range(80))for r in forced)
out=dict(schema='Theory397CompleteV2ProjectionNecessaryQuotient-v1',test=48,actual_coefficient_ring='SameactualW3(F4[e]/e10),20monomialswithsavedcoefficientorders',V2_monomials=list(map(str,Va)),indexed_projection_pairs=labels,necessary_relation_count=len(forced),not_already_in_ordinary_Kahler=bad,necessary_quotient_smith=sm,nondivisible_relations=['u dw=4dt','w du=12dt=4dt','w dt=0','u dt=0'],derivation='ProjectionV²(a)dV²(b)=V²(a db), V²d=4dV² andV²F²=4. Forn=a+b divisibleby4, V²(e^(n-1)de)=4t^(n/4-1)dt. Foroddn, itequals(4/n)dV²(e^n), withnunitmod8. AllequalitiesareimposedtogetherwithallringmultiplesintheactualordinaryKahlerpresentation.',even_class_derivation='For n=2r with r odd, e^(n-1)de=F([e]^(r-1)d[e]) at length2. Hence V²(e^(n-1)de)=2V([e]^(r-1)d[e])=(4/r)dV([e]^r)=(4/r)d(t^((r-1)/2)v). Division by r is permitted as r is odd. This supplies previously omitted n congruent2mod4 classes.',derived_Frobenius='On L_[F4[e]/e10]/F4=[R*xi ->0 R*de], absolute e-Frobenius e->e² induces de->0 and xi->e10*xi=0 by lift (e10)->(e10)². It is a semilinear zero chain map; it does not erase the nonzero degree-minus-one object.',V_guard='V is additive, not a unital ring map: V(1)=2, V(1)^2=4 but V(1*1)=2 in W3; no functorial cotangent map may be assigned by pretending V is a ring morphism.',F_guard='TheactualcoefficientFrobenius sendsw,u to0 atlength2; onformsF(dw)=dV(e),F(du)=dV(e³),so coefficientF=0doesnot implydF=Fd. Thedisplayednewrelationimagesare0underthenecessarylength2projectionlaws. FullF/V/restrictionmapsrequirethefullinitialWittcomplex andarenotclaimedfromthisnecessaryquotient.',derived_prismatic_producer='R=F4[e]/e10 isalocalcompleteintersection. L_R/F4=[R --10e9=0--> R] indegrees-1,0, sothenonreducedequationcontributestheactualnonzeroH^-1=R. AnordinarysmoothOmega-onlyNygaardrecipewoulddropthisderiveddirection. Aderivedquasisyntomic/prismaticconstructionisthenamedalternative; source13smoothproperhypothesesarenotasserted.',remaining='All90V2projectionpairs imposed. FullWittinitiality/higherforms andcompatibleF/V/restriction matrices remain. No universalNygaard/Reesidentificationfromthisfinitequotient.',automatic_promotions=0)
(D/'witt-complete-v2-projection-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('newWittV2necessaryrelations',len(forced),'newclasses',bad,'smith',sm)
