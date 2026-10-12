from pathlib import Path
from itertools import combinations,product
from collections import defaultdict,Counter
from fractions import Fraction as Q
import json,runpy
import sympy as s
D=Path(__file__).parent;save=lambda n,o:(D/(n+'.json')).write_text(json.dumps(dict(o,automatic_promotions=0),indent=2,sort_keys=True,default=str)+'\n')
N=6;edges=list(combinations(range(N),2));color=(0,0,0,1,1,1);classes=[tuple(i for i,c in enumerate(color)if c==b)for b in[0,1]];groups=defaultdict(list)
def stats(mask,classes):return tuple(tuple(sum(bool(mask>>i&1)for i,e in enumerate(edges)if v in e and e[1-e.index(v)]in C)for C in classes)for v in range(N))
for mask in range(1<<len(edges)):
 deg=stats(mask,classes);nxt=tuple((int(d[1]>d[0])if d[1]!=d[0]else color[i])for i,d in enumerate(deg));nc=[tuple(i for i in range(N)if(color[i],nxt[i])==c)for c in product(range(2),repeat=2)];groups[deg].append((mask,nxt,stats(mask,nc)))
deg,ls=next((d,z)for d,z in groups.items()if len(z)>=6 and len(set(t[2]for t in z))>=4);dist=Counter(z[2]for z in ls);assert len(set(z[1]for z in ls))==1
S=runpy.run_path('campaign-code/theory390/integral-history/native_tag_service_v1.py');TABLE,EMPTY=S['TABLE'],S['EMPTY'];tx=Path('campaign-code/theory390/integral-history/verify_native_inverse_v1.py').read_text();ns={'TABLE':TABLE,'EMPTY':EMPTY};exec(tx[tx.index('def invert('):tx.index('canon=lambda')],ns);inv=ns['invert'];canon=lambda t:{i:v for i,v in t.items()if v!=EMPTY}
from hashlib import sha256
def digest(t,h,c):return sha256(json.dumps([sorted(canon(t).items()),h,c]).encode()).hexdigest()
rows=[]
for mask,_,profile in ls:
 word=''.join(str((mask>>i)&1)for i in range(15))+'01';t={i:(v,'E',0)for i,v in enumerate(word)};t[len(word)+2]=('_','P',0);h=0;c='S:read';initial=(canon(t),h,c);before=[]
 while True:
  before.append(digest(t,h,c));rule,nc,v,dh=S['transition'](c,t.get(h,EMPTY));t[h]=v;h+=dh;c=nc
  if rule==7 and c=='S:read':break
 post=digest(t,h,c)
 for hh in reversed(before):t,h,c=inv(t,h,c);assert digest(t,h,c)==hh
 assert(canon(t),h,c)==initial;rows.append(dict(mask=mask,word=word,probability=str(Q(1,len(ls))),next_profile=profile,native_steps=len(before),post_full_state_hash=post))
assert len(set(r['post_full_state_hash']for r in rows))==len(rows)
save('six-vertex-conditional-native-law-v1',dict(schema='Theory393SixVertexFineLaw-v1',source_actions=[16,17,33,44],vertices=N,edge_order=edges,initial_word=color,retained_degree_profile=deg,conditional_count=len(ls),profile_count=len(dist),rows=rows,distribution=[dict(profile=p,probability=str(Q(n,len(ls))))for p,n in sorted(dist.items())],actual_exhaustion=1<<15,source_law='Uniformsourceblockresamplingconditionedontheliteraldegreeprofilehasthesavednondegeneratefineprofilelaw. Currentcoarsepartitionisidenticalinallcases. Each15edgemaskisencodedintheactualnative17bitword, withfullstateinverse; pushforwardandobservebygenuineinversecommuteexactly.',changed_bound='Nativeprimitiveinstructiontableunchanged; thisnewdeclaredinstanceuses17bitwords, beyondtheoldpublicservice12bitcap, so itisaseparatelycomputed instance notanin-scopeoldservicecall.',no_lumpability_shortcut='Thecommoncoarsepartitiondoesnotdeterminewhichfineprofileoccurred. A deterministicnativeTMcannotimplementfreshuniformresamplingwithoutretainedrandomgraphinputoractualrandomancilla; thedrawisexplicitinputhere.',next='Buildasecondsourceconditionalresamplingtransitionandactualretainedrandomnessmacro; extendtheone-stepdiagramwithoutdroppinggraphstate.'))
u,A=s.symbols('u A');f=u/(1+A*u);jets=[]
for k in range(1,9):
 formula=(-1)**(k-1)*s.factorial(k)*A**(k-1)/(1+A*u)**(k+1);assert s.simplify(s.diff(f,u,k)-formula)==0;jets.append(str(formula))
save('all-order-reciprocal-jet-guard-v1',dict(schema='Theory393AllOrderProjectiveJets-v1',source_actions=[24,27,43],family='T_n fibre f(u)=u/(1+A_n(z)u), A_n=(z+n)^3-z^3',all_order_formula='partial_u^k f=(-1)^(k-1) k! A^(k-1)/(1+Au)^(k+1), k>=1, byinductionwithactualnonzero denominator.',checked_orders=jets,changed_receiver='Fullprojectivefibrejets acrossallintegerdeckpowers, withreciprocalchart regularity. Theinvariantreciprocalcoordinate r-z³ hastrivialfibre higherjets, buttheactual transitionu=1/r transportsnonzerojets; anunmarkedcoordinatequotientlosesthisdata.',typed_operation_guard='TheactualrationalDAG uses+,*,reciprocalonlywhere1+Au!=0. Itscompletehigherjet costs growwithk; a firstJacobian/top-symbol checkcannotcloseafullEML/objectcompiler oranalytic inverse/composition predicate.',hostile='AtA=1,u=1, thirdderivative=3/8 whilearankonefirstjetdoesnotrecordit; atA=1,u=-1 everyaffinejetundefinedalthoughprojectivecarrierhasareciprocalchart.',next='Bindtheseexactallorderjetmaps totheoriginaloperationDAGwithretainedmarksandbranchdomains; a coordinatechangeisnotanHSIquotientcongruence.'))
print('graph6',len(ls),len(dist),'native steps',rows[0]['native_steps'],'allorder jets')
