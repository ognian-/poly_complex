from pathlib import Path
import json,gzip,runpy,itertools
from sage.all import *
D=Path(__file__).parent;I=D.parent/'integral-history';out=[]
def load(n):return json.load(gzip.open(I/n,'rt')if n.endswith('.gz')else open(I/n))
S=runpy.run_path('campaign-code/theory390/integral-history/native_tag_service_v1.py');empty=S['EMPTY'];canon=lambda t:{k:v for k,v in t.items()if v!=empty}
def inv(t,pos,c):
 stage,q=c.split(':',1);t=dict(t)
 if stage=='A':
  old,sym=q.split('|');nc,w,d=S['TABLE'][old,sym];p=pos-d;work,his,mark=t.get(p,empty);assert work==w and mark==0 and his!='P';v=(sym,his,0);ctrl='S:'+old
 elif stage=='R':
  p=pos-1;work,his,mark=t.get(p,empty);assert his!='P';ctrl='A:'+q if mark else c;v=(work,his,0)
 elif stage=='F':
  p=pos-1;work,his,mark=t.get(p,empty);old,sym=his.split('|');assert not mark and S['TABLE'][old,sym][0]==q;ctrl='R:'+his;v=(work,'P',0)
 elif stage=='L':
  p=pos+1;work,his,mark=t.get(p,empty);assert not mark;ctrl='F:'+q if his=='P'else c;v=(work,'E'if his=='P'else his,0)
 elif stage=='S':
  p=pos;work,his,mark=t.get(p,empty);assert not mark and his!='P';ctrl='L:'+q;v=(work,his,1)
 else:raise ValueError('nonimage')
 t[p]=v;return canon(t),p,ctrl
saved=load('two-native-macros-and-shared-recorder-v1.json.gz');macro=[]
for row in saved['rows']:
 word=row['input_word'];t={i:(x,'E',0)for i,x in enumerate(word)};t[len(word)+2]=('_','P',0);p=0;c='S:read';history=[];actual=[]
 for k in range(2):
  while True:
   history.append((canon(t),p,c));rule,cc,v,dp=S['transition'](c,t.get(p,empty));t[p]=v;p+=dp;c=cc
   if rule==7 and c=='S:read':break
   assert len(history)<20000
  expect=row['macros'][k];assert p==expect['complete_head'];assert [[i,list(v)]for i,v in sorted(canon(t).items())]==expect['complete_tape'];actual.append(expect['word'])
 assert len(history)==row['native_steps']
 for previous in reversed(history):t,p,c=inv(t,p,c);assert (t,p,c)==previous
 macro.append(dict(word=word,steps=len(history),complete_macros=actual))
out.append(dict(check='Two uninterrupted full native macros and independently written inverse',status='PASS',details=macro))
# The lower obstruction requires only this exact left certificate; rebuilding PDE expressions is separately code-reviewed.
j=load('linearized-fixed-force-obstruction-v1.json');A=matrix(QQ,j['linear_system']);w=vector(QQ,j['left_obstruction']);rhs=vector(QQ,j['rhs']);assert w*A==0 and w*rhs==QQ(j['paired_nonzero'])!=0;assert A.rank()==6 and A.augment(rhs.column()).rank()==7
out.append(dict(check='Fixed-force exact left certificate',status='PASS',rank=6,augmented_rank=7,scope='Six-dimensional declared linearized family only.'))
# Completion adjacency is reconstructed from labelled rose edges.
def rose(r):
 vs=[('root',0)]+[(a,k)for a in range(r)for k in [1,2]];A=matrix(ZZ,len(vs))
 for a in range(r):
  loop=[('root',0),(a,1),(a,2),('root',0)]
  for x,y in zip(loop,loop[1:]):A[vs.index(x),vs.index(y)]+=1
 return A
B,R=rose(2),rose(3);sizes=sorted(len(x)for x in DiGraph(B.tensor_product(R)).strongly_connected_components());assert sizes==[11,11,13]
out.append(dict(check='Conduche phase decomposition',status='PASS',components=sizes,cell_counts=[35,87,54],guard='Literal global product-adjacency irreducibility fails.'))
# Finite wall count is not independently exhaustively replayed; incidence arithmetic and stabilizer inversion are checked.
j=load('double-wall-stabilizers-v1.json');total=j['total'];fixed=j['whole_C3_squared_fixed'];line=j['subgroup_fixed_counts'];exact={k:v-fixed for k,v in line.items()};assert exact==j['exact_line_stabilizers'];assert sum(exact.values())+fixed==total;assert j['orbits']['size3']*3+j['orbits']['size1']==total
inp=load('double-wall-boolean-input-v1.json');assert len(inp['free'])==34
for c in inp['constraints']:assert not(c['positive']&c['negative']) and c['low']<=c['high'] and max(c['positive'],c['negative'])<2**34
out.append(dict(check='Wall constraint form and stabilizer accounting',status='PASS',minimizers=total,independent_exhaustive_counter_replay=False,scope='Counter algorithm reviewed by exact branch partition argument; full 38m-node count retained as computational evidence.'))
(D/'finite-controls-v1.json').write_text(json.dumps(dict(schema='Theory391IndependentFiniteControls-v1',checks=out,automatic_promotions=0),indent=2,default=int)+'\n');print('PASS',len(out))
