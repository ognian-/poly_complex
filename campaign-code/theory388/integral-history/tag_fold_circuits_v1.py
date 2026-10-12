from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
from collections import Counter
import json,gzip,runpy,sys
from sage.all import matrix,vector,QQ
D=Path(__file__).parent
s=Path('campaign-code/theory386/integral-history/changed_tag_v1.py').read_text().split("if __name__=='__main__':")[0].replace('integer(7),integer(29)','integer(30),integer(101)').replace('integer(29))','integer(101))');ns={'__file__':__file__};exec(s,ns)
tag=[]
for initial in[18,19,22,23,34,35]:
 cur=initial;stack=[];steps=[]
 for step in range(2):
  vals,audit=ns['evaluate'](Q(cur));out=int(ns['ordinary'](vals[ns['final']]));N=cur.bit_length()-1;bits=[(cur>>j)&1 for j in range(N)];prod=[1,0,1,0,0,1]if bits[0]==0 else[0,1,1,1];new=bits[2:]+prod;assert out==2**len(new)+sum(b*2**j for j,b in enumerate(new));stack.append({'old_marker':N,'discarded_bit':bits[1],'old_position':step,'status':'active'});steps.append({'input':cur,'output':out,'all_primitive_nodes':audit});cur=out
 out=cur
 for st in reversed(stack):
  N=st['old_marker'];pn=cur.bit_length()-1-N+2;bit=0 if pn==6 else 1 if pn==4 else None;assert bit is not None;cur=2**N+4*(cur%2**(N-2))+2*st['discarded_bit']+bit
 assert cur==initial;tag.append({'initial':initial,'final':out,'retained_stack':stack,'steps':steps,'inverse':cur})
seams=[]
for q in[Q(127,4),Q(32),Q(129,4),Q(143,4),Q(36),Q(145,4)]:
 vals,audit=ns['evaluate'](q);seams.append({'input':str(q),'integer_domain':q.denominator==1,'floor_log':str(vals[ns['length']]),'floor_quarter':str(vals[ns['quot']]),'all_primitive_nodes':audit})
V=runpy.run_path('campaign-code/theory384/integral-history/source376_validator_v1.py');M=json.load(open('campaign-code/theory384/integral-history/validator-m1-rule1-input-v1.json'))['machine'];native=V['transition'](M,'S:p',['0','E',0]);assert native['control']=='A:p|0'
# Actual historypath into geometriccube, basedon nativefive reachable states.
hist=json.load(gzip.open(D/'history-jets-v1.json.gz','rt'));root=json.load(open('campaign-code/theory388/root/chain-optimization-v1.json'));prior=json.load(open('campaign-code/theory387/root/native-cell-metric-v1.json'));stage=root['stages'][2];labels=[tuple(l)for l in prior['cell_labels']];DB=matrix(QQ,prior['signed_boundary']);I=matrix(QQ,stage['global_inclusion']);P=matrix(QQ,stage['global_projection']);H=matrix(QQ,stage['global_homotopy']);d=matrix(QQ,stage['boundary']);G=matrix(QQ,prior['declared_chain_metric']);T=matrix(QQ,stage['global_result']['optimal_chain_section']);Smet=matrix(QQ,stage['global_result']['metric_section']);assert DB*H+H*DB==matrix.identity(QQ,27)-I*P
# Select actualedgewalkfrom adjacencyof signedcubeboundary, vertices=actual0cells.
edgecols=[j for j,l in enumerate(labels)if l[0]==1];vertexcols=[j for j,l in enumerate(labels)if l[0]==0];walk=[vertexcols[0]];used=set();edges=[]
for k in range(5):
 opts=[]
 for j in edgecols:
  ends=[i for i in vertexcols if DB[i,j]]
  if len(ends)==2 and walk[-1]in ends:
   nxt=next(i for i in ends if i!=walk[-1]);sign=-DB[walk[-1],j];opts.append((j in used,j,nxt,sign))
 _,j,nxt,sign=min(opts);used.add(j);edges.append((j,sign));walk.append(nxt)
B=matrix(QQ,11,11)
for k in range(5):B[k,6+k]=-1;B[k+1,6+k]=1
F=matrix(QQ,27,11)
for k,v in enumerate(walk):F[v,k]=1
for k,(e,sg)in enumerate(edges):F[e,6+k]=sg
assert DB*F==F*B
PF=P*F;IPF=I*PF;hom=H*F;assert F-IPF==DB*hom+hom*B
optF=T*PF;metF=Smet*PF;assert DB*optF==optF*B
pen=(optF-metF).transpose()*G*(optF-metF);assert pen==optF.transpose()*G*optF-metF.transpose()*G*metF
# Endpointorientedcircuit exactfreewordsandcompactperiods.
def red(w):
 o=[]
 for a in w:
  if o and o[-1]==-a:o.pop()
  else:o.append(a)
 return tuple(o)
def inv(w):return tuple(-a for a in reversed(w))
g={0:(),1:(1,),2:(1,2),3:(1,2,3),4:(1,3,2,3)};facets=[(0,1,2,3),(0,1,2,4)];es=sorted(set(e for f in facets for e in combinations(f,2)));tr=sorted(set(t for f in facets for t in combinations(f,3)));images={(i,j):red(inv(g[i])+g[j])for i,j in es};tri=[]
for i,j,k in tr:
 w=red(images[i,j]+images[j,k]+inv(images[i,k]));assert not w;tri.append({'triangle':[i,j,k],'word':list(w)})
hostile=red((1,)+(2,)+inv((2,1)));assert hostile==(1,2,-1,-2)
# Nonuniformsignedperiodpushforwardusesactualcoordinate1cycles, not onlywordlength.
sys.path.insert(0,'apoly');import theory348_integral as C
loops=[C.coordinate_inclusion(1,{(i,):1})for i in range(3)];mapped={}
for e,w in images.items():
 z={}
 for a in w:z=C.add((z,1),(loops[abs(a)-1],1 if a>0 else-1))
 assert not C.boundary(1,z);mapped[str(e)]=[[int(i),int(v)]for i,v in sorted(z.items())]
out={'schema':'Theory388TagFoldCircuit-v1','tag':{'productions':{'0':'101001','1':'0111'},'two_step_family':tag,'seams':seams,'repaired_encoding':'(tagword,oldmarker,discardedbit,oldposition,status,fullstack); inverseisexactonthe6newtwo-stepstates','native_intertwining_obstruction':{'native_step':native,'expected_tag_control':'S:p','defect':'RetainedmetadatarestoresinjectivitybutdoesnotchangethefirstnativecontrolA:p|0. Thereforetheproposedone- andtwo-stepcommutingsquarefailsalreadyatfirstedge. Needactualmulti-instructioncompiler/timechange, notfinalstatebijection.'}},'actual_fold_cube_map':{'history_states':hist['five_states'],'geometric_vertex_labels':[labels[i]for i in walk],'geometric_oriented_edges':[[labels[j],str(sg)]for j,sg in edges],'history_boundary':[list(map(str,r))for r in B],'actual_cellular_map':[list(map(str,r))for r in F],'composed_projection':[list(map(str,r))for r in PF],'composition_homotopy':[list(map(str,r))for r in hom],'endpoint_identity':'F-i pF=D HF+HF d_history onall11generators, includingsixverticesandfiveedges','optimized_chain_image':[list(map(str,r))for r in optF],'full_energy_penalty_Gram':[list(map(str,r))for r in pen],'retained_inverse':'Inverseusesthefullactualnativehistorylogandstatus, notthecubeimage. Multiplehistoryverticescanmapthesamecubevertex; noinjectivegeometricencodingasserted.','higher_cell_residual':'No2cellinthepathgraph; sevenaryoriginalhighercomparisonrequiresseparatehigherattachingproducer. Rootchainhomotopydoesnotmanufactureit.'},'signed_circuits':{'vertex_words':g,'edge_words':{str(e):w for e,w in images.items()},'triangle_checks':tri,'original_addressed_loop_images':mapped,'hostile_same_period_nontrivial_word':hostile,'history_correction':'Replaceedge02 wordba byab. Differencecommutatorhaszeroabelianperiod; alltrianglesnowextendbyvertexpotentialmap.','nonzero_cycle_obstruction':'Nervecontractible, soanyextensionkillsgraphcyclecompactperiods. Preservingnonzeroperiodonafilledtriangleisimpossible; edgeperiodscanbepreserved.'},'automatic_promotions':0}
(D/'tag-fold-circuits-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,default=int).encode(),mtime=0));print('tag2steps6states, nativefoldcubechainmap11generators, trianglechecks',len(tr))
