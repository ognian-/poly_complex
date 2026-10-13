from pathlib import Path
from collections import deque
from sage.all import *
import json
D=Path(__file__).parent;s=Path(D/'sinteger_module_v1.py').read_text();exec(s[:s.index('out=dict')],globals())
def tree_data(boundary,baseedge):
 ends=[];adj={i:[]for i in range(boundary.nrows())}
 for e in range(boundary.ncols()):
  u=next(i for i in range(boundary.nrows())if boundary[i,e]==-1);v=next(i for i in range(boundary.nrows())if boundary[i,e]==1);ends.append((u,v));adj[u].append((v,e));adj[v].append((u,e))
 root=ends[baseedge][0];parent={root:None};paths={root:[]};queue=deque([root]);tree=set()
 # Ensure the midpointbaseedge liesinthe spanningtree.
 vv=ends[baseedge][1];parent[vv]=(root,baseedge);paths[vv]=[baseedge];tree.add(baseedge);queue.append(vv)
 while queue:
  u=queue.popleft()
  for v,e in adj[u]:
   if v not in parent:parent[v]=(u,e);paths[v]=paths[u]+[e];tree.add(e);queue.append(v)
 return ends,paths,tree,[e for e in range(boundary.ncols())if e not in tree]
def fundamental_words(boundary,perm,baseedge):
 ends,paths,tree,non=tree_data(boundary,baseedge);out=[]
 for e in non:
  u,v=ends[e];walk=[baseedge]+paths[u]+[e]+list(reversed(paths[v]))+[baseedge];word=[]
  for e1,e2 in zip(walk,walk[1:]):
   if e1==e2:continue
   a=next(a for a in[1,2,-2]if perm[a][e1]==e2);word.append(a)
  g=evaluate(word)
  if tuple(q%5 for q in g)!=I:word +=[1,1];g=evaluate(word)
  assert tuple(q%5 for q in g)==I
  out.append(word)
 return out,(ends,paths,tree,non)
HW,HT=fundamental_words(d,perms,base);GW,GT=fundamental_words(od,op,obase)
def freeword(w):
 ends,paths,tree,non=GT;index={e:i+1 for i,e in enumerate(non)};halves=[];e=obase
 for a in w:
  j=op[a][e];sg=-1 if abs(a)==1 else 1
  for edge,v in[(e,sg),(j,-sg)]:
   if edge not in tree:halves.append((index[edge],v))
  e=j
 assert e==obase;out=[];k=0
 while k<len(halves):
  edge=halves[k][0];v=0
  while k<len(halves)and halves[k][0]==edge:v+=halves[k][1];k+=1
  assert v%2==0
  out += [edge if v>0 else-edge]*(abs(v)//2)
 # Free reduction.
 red=[]
 for a in out:
  if red and red[-1]==-a:red.pop()
  else:red.append(a)
 return red
rows=[];exponents=[]
for k,w in enumerate(HW):
 g=evaluate(w);h=(g[0],2*g[1],g[2]//2,g[3]);ww=factor(h);left=freeword(w);right=freeword(ww);rel=left+[-(11+a)if a>0 else 11-a for a in right[::-1]];exp=[0]*22
 for a in rel:exp[abs(a)-1]+=1 if a>0 else-1
 exponents.append(exp);rows.append(dict(index=k,edge_free_generator=w,actual_integer_matrix=g,left_vertex_word=left,right_vertex_word=right,amalgam_relator=rel))
M=matrix(ZZ,exponents).transpose();SM=M.smith_form()[0];assert [abs(int(x))for x in SM.diagonal()if abs(x)>1]==[5,5,15]and M.rank()==22
out=dict(schema='Theory397OriginalSInteger31AttachingWords-v1',actual_source='Principal5kernel ofSL2(Z[1/2]); actual originalsource20eligiblearithmeticgroup, not the recorderG4/G5group',generators=22,relators=rows,vertex_free_basis_words=GW,edge_free_basis_count=len(HW),augmentation_Fox_matrix=enc(M),H1_torsion=[5,5,15],H2_rank=9,attaching_realization='Take onevertex,22orientedloops and31disks withthese literalwords. This is the graph-of-aspherical-free-groups2complex frominjectiveedgeinclusions, hence anactualK(N,1). Itisnonproduct and itswordsarederivedfromactualintegerconjugation.',Fox_derivative_recipe='For eachretainedword usepartial_j(g1...gl)=sum_prefix prefix ifletterj, minusprefix*g_j^-1 ifletter-j; noaugmentation untilthecoefficientreceiverischosen. Theexactunaugmentedderivativeistherefore recoverablefromeveryliteralword; augmentationmatrixischeckedagainsttheactualSmithdata.',guard='This supplies genuineoriginalsource20attachingdata. ItdoesnotidentifyitwiththerecorderG4/G5attachingword orprovideitsdiagonal; rootsbaradaptermust useanactualcellular/Foxdiagonal forthisdeclaredsource.',automatic_promotions=0)
(D/'s-integer-original31-relators-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('actualfreepresentation22generators31relators lengths', [len(r['amalgam_relator'])for r in rows],flush=True)
