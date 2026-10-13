from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent
# Global branch-path construction on E\{p,q}: a,b handles,c=p loop; d=([a,b]c)^−1.
base_d=[('c',-1),('b',1),('a',1),('b',-1),('a',-1)]
def lift(word,eps,start=0):
 s=start;out=[]
 for g,e in word:
  if e==1:out.append((g,s,1));s^=eps[g]
  else:s^=eps[g];out.append((g,s,-1))
 return out,s
def reduced(word):return [(g,s,e)for g,s,e in word if g!='c']
def magnus2(word):
 names=[('a',0),('a',1),('b',0),('b',1)];l=vector(ZZ,4);M=zero_matrix(ZZ,4)
 for g,s,e in word:
  j=names.index((g,s));v=vector(ZZ,4);v[j]=e;M+=l.column()*v.row()
  if e==-1:M[j,j]+=1
  l+=v
 assert l==0
 return M
rows=[]
for ea in [0,1]:
 for eb in [0,1]:
  eps={'a':ea,'b':eb,'c':1};w,end=lift(base_d*2,eps);assert end==0
  rel=reduced(w);Cup=magnus2(rel);assert Cup+Cup.transpose()==0 and abs(Cup.det())==1
  Deck=matrix(ZZ,4,lambda i,j:int(i==(j^1)));assert Deck.transpose()*Cup*Deck==Cup
  d1=matrix(ZZ,2,6);names=[(g,s)for g in ['a','b','c']for s in [0,1]]
  for j,(g,s)in enumerate(names):d1[s,j]-=1;d1[s^eps[g],j]+=1
  d2=matrix(ZZ,6,2)
  for col,word in enumerate([[('c',1),('c',1)],base_d*2]):
   ww,end=lift(word,eps);assert end==0
   for g,s,e in ww:d2[names.index((g,s)),col]+=e
  assert d1*d2==0 and d1.rank()==1 and d2.rank()==1
  rows.append({'handle_monodromies':[ea,eb],'branch_monodromies':[1,1],'boundary1':[list(map(int,r))for r in d1.rows()],'cap_boundary2':[list(map(int,r))for r in d2.rows()],'collapse_and_cap':'Collapse tree c0; cap c² then eliminates c1. The remaining d² attaching word is below.','surface_word':[[g,s,e]for g,s,e in rel],'ordered_basis':['a0','a1','b0','b1'],'integral_cup':[list(map(int,r))for r in Cup.rows()],'cup_determinant':int(Cup.det()),'deck_matrix':[list(map(int,r))for r in Deck.rows()],'Betti':[1,4,1]})
# Actual Blaschke boundary Fourier transport, not only the derivative at one point.
r=QQ(1)/4;z=polygen(QQ,'z');B=(z*z-r)/(1-r*z*z)
# Boundary angle phi satisfies density J(theta)=2*(1-r²)/|exp(2i theta)-r|².
# Pullback Fourier e^{in phi}, normalized weighted target measure J/2pi gives Gram δ exactly degree2.
# Uniform-source Gram of pullback uses Blaschke constant powers by analytic mean value.
N=5;Gram=matrix(QQ,N,lambda i,j:(-r)**abs(i-j));assert Gram.is_positive_definite()
assert Gram[0,1]==-QQ(1)/4 and Gram.det()==(1-r*r)**(N-1)
out={'schema':'Theory398GlobalNearbyAndMomentAdapters-v1','automatic_promotions':0,'global_branch_gluing':{'actual_family':'w²=t*f on elliptic E, f has two simple branch zeros; t=s² normalization gives genus2 cover C','root_branch_choice':'The inherited chosen branch arc and zero handle monodromy is row0. Rows1..3 are explicitly changed 2-torsion twists, not the same marked algebraic family.','construction':'Use the actual double cover of the punctured elliptic graph, then attach the two branch disks along c² and([a,b]c)^−2. The local swap monodromy and index2 disk-boundary maps are retained globally, including each handle path.','rows':rows,'cup_method':'Exact degree2 Magnus expansion of the collapsed surface attaching word; determinant1 gives the integral oriented intersection pairing.','global_nearby_purity':'After the quadratic base change this is potentially good reduction: monodromy finite, N=0, and limiting H1 pure weight1. The two node stars glue to the full genus2 cup model on the declared branch paths.','Borel_guard':'The branch cap disks are not free equivariant cells. Do not compute Borel cohomology by simply applying group cochains to this four-cell reduced ordinary complex; retain the earlier genuine fixed-support model for that purpose.','original95_guard':'This supplies global nearby H1/cup on C, not the full original95 filtered boundary comparison or the root175 marked sphere cochain identification.'},'actual_Blaschke_Fourier_Gram':{'B':'(z²−1/4)/(1−z²/4)','pulled_modes':'1,B,B²,B³,B4 on unit circle','uniform_source_Gram':[list(map(str,row))for row in Gram.rows()],'determinant':str(Gram.det()),'proof':'For j>=i, |B|=1 gives <B^i,B^j>=mean B^(j−i)=B(0)^(j−i)=(-1/4)^(j−i).','coefficient_field':'Q, exact','angular_density':'J(theta)=2(1−r²)/(1−2r cos(2theta)+r²), r1/4','push_pull_normalization':'(1/2) integral f(B(eit))*J(t) dt/(2pi)=integral f(eiphi) dphi/(2pi). Thus using J/2 gives identity Gram; uniform source measure gives the displayed nonidentity Gram.','boundary_J_at0':'10/3, versus reference z² value2; ratio5/3','hostile':'Replacing the actual Fourier Gram by identity while keeping uniform source density changes the metric. No original six same-energy disk count follows.'},'actual_changed_Hamiltonian_carrier':{'Y':'P1×A5 with product Fubini–Study and principal polarization forms','G':'S1 rotating P1 and acting trivially on A5','moment':'mu([z0:z1],a)=|z0|²/(|z0|²+|z1|²) up to declared sign and additive constant','closed_connected_spin':True,'spin_proof':'c1(TP1)=2h and c1(TA5)=0, hence w2=0','source2609_12033_application':'The actual compact Hamiltonian carrier now satisfies the source closed, connected, spin hypotheses; its moment Lagrangian is source-scoped tautologically unobstructed.','original85marks':'Retain each marked chain in the A5 factor at a chosen P1 point, but the nontrivial action is on the added factor and does not implement original translations or prescribed response observer.','fixed_locus':'{0,infinity}×A5; each component inclusion is pi1-isomorphism because P1 simplyconnected.','new_operator':'Actual moment correspondence geometrically constructed; categorical/Floer functor and all six original disk response terms require separate adapters.','guard':'No inference that the formerly non-Hamiltonian A5 translation becomes Hamiltonian; this is an explicit changed compact carrier.'},'remaining':['Identify this full branch-path global cup model with the original retained95 filtered receiver and actual175 sphere comparison.','Transport the original Fourier normal frame through the computed nonidentity Gram and construct all six same-energy insertions.','Compute the actual moment-correspondence Floer response on P1×A5 and then a map to the original marked action; preserving marked chains alone does not identify the response.']}
P.joinpath('global-nearby-and-moment-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS four explicit branch-path global integral cups; actual Fourier Gram; changed compact Hamiltonian source carrier')
