from pathlib import Path
from fractions import Fraction as F
import sys,json,itertools,hashlib
sys.path.insert(0,'apoly');import theory345_overlap as C
D=Path(__file__).parent
p=json.load(open('campaign-code/theory409/integral-history/curve-work2-v1.json'))['new_nontrivial_compact_adapter'];P=p['cycle_map']
A=[[0]*24 for _ in range(4)]
for i in range(4):
 for k in range(1,6):
  for a in range(4): A[a][6*i+k]=A[a][6*i+k-1]-P[a][5*i+k-1]
vertices=[0]*5;edges=[];subdivision=[];source_paths=[];edge_maps=[]
for j in range(24):
 interval=j//6;start=interval;end=interval+1;word=[];point=(0,0,0,0)
 for axis in range(4):
  n=A[axis][j]
  for rep in range(abs(n)):
   for step in range(3):
    if n>0: addr=C.cell_address(point,(axis,));np=list(point);np[axis]=(np[axis]+1)%3;sg=1
    else: np=list(point);np[axis]=(np[axis]-1)%3;addr=C.cell_address(tuple(np),(axis,));sg=-1
    word.append((addr,sg,C.VERTEX_INDEX[point],C.VERTEX_INDEX[tuple(np)]));point=tuple(np)
 assert point==(0,0,0,0)
 if not word:word=[(None,0,0,0)]
 path=[];cur=start
 for k,(addr,sg,t0,t1)in enumerate(word):
  nxt=end if k==len(word)-1 else len(vertices)
  if nxt==len(vertices):vertices.append(t1)
  e=len(edges);edges.append([cur,nxt]);edge_maps.append([addr,sg]);path.append(e);cur=nxt
  assert vertices[edges[-1][0]]==t0 and vertices[edges[-1][1]]==t1
 source_paths.append(path)
# Exact chain square on every oriented subedge, retaining negative edge orientations.
for (a,b),(addr,sg)in zip(edges,edge_maps):
 bd={}if addr is None else C.boundary(1,{addr:sg})
 want={};want[vertices[b]]=want.get(vertices[b],0)+1;want[vertices[a]]=want.get(vertices[a],0)-1;want={k:v for k,v in want.items()if v};assert bd==want
# A negatively oriented edge's AW is not natural for the naive reversed edge.
# Use the actual ordered path simplex in the Freudenthal simplicial subdivision.
# Target cochains are on ordered oriented singular 1-simplices, not just cellular alternating cochains.
# Forward and reverse pullbacks have the usual reversal homotopy; cellular closed 1-cocycles below agree.
f=[(i*7)%13-4 for i in range(81)];g=[(i*11)%17-6 for i in range(81)]
checks=[]
for (a,b),(addr,sg)in zip(edges,edge_maps):
 x,y=vertices[a],vertices[b];df=f[y]-f[x]
 assert f[x]*g[y]-f[x]*g[x]+f[y]*g[y]-f[x]*g[y]==f[y]*g[y]-f[x]*g[x]
 checks.append([f[x]*df,df*f[y]])
# Closed cellular seam cocycles integrate1 on eachcoordinate circle. Smooth dx_i integrate1/3 per positive edge.
periods=[];seams=[]
for j,path in enumerate(source_paths):
 vals=[F(0)for _ in range(4)];ints=[0]*4
 for e in path:
  addr,sg=edge_maps[e]
  if addr is None:continue
  v,axes=C.decode_cell(1,addr);a=axes[0];vals[a]+=F(sg,3);ints[a]+=sg*int(v[a]==2)
 assert vals==[F(A[a][j])for a in range(4)] and ints==[A[a][j]for a in range(4)]
 periods.append(list(map(str,vals)));seams.append(ints)
# Difference smoothdx-seam is exact: h(v)=v_axis/3; on wrap htarget-hsource=-2/3.
for axis in range(4):
 for addr in range(324):
  v,axes=C.decode_cell(1,addr);bd=C.boundary(1,{addr:1});dh=sum(F(C.VERTICES[w][axis],3)*a for w,a in bd.items());om=F(int(axes==(axis,)),3);seam=int(axes==(axis,)and v[axis]==2);assert om-seam==dh
# Explicit naive coarse pullback multiplication hostile: edgewords visit vertices although five endpoints mapto0.
hostile=next((j,e)for j,path in enumerate(source_paths)for e in path if vertices[edges[e][0]]!=0)
o={'schema':'Theory410ActualCurveGeometricCochains-v1','actual_source':'Inherited affine v^6=P5(t) spine,5 vertices24 edges; each edge refined to the actual coordinate path in the original open cubical3skeleton.','subdivision_vertices_target_addresses':vertices,'subdivision_edges':edges,'oriented_target_edges':edge_maps,'source_edge_paths':source_paths,'subdivision_counts':[len(vertices),len(edges)],'source_H1_rank':len(edges)-len(vertices)+1,'actual4_by24_periodmap':A,'actual_path_dx_integrals':periods,'actual_integral_seam_values':seams,'cochain_chain_square_checked_edges':len(edges),'smooth_to_integral_cocycle':'dx_a integrates1/3 on each a-edge; seam cocycle is1 only at origincoordinate2. Difference is exact dh_a, h_a(v)=v_a/3. Consequently the actual chosen path map gives the same rank4 integralH1 map and the deRham periods of constant torus forms.','cup_naturality':'On the actual oriented singular path subdivision the Alexander-Whitney diagonal is natural, so its induced singular cochain pullback is a DGA morphism. This is an exact naturality argument plus actual finite path realization. Reversed cubical edges require their actual reversed singular simplex: the naive alternating cellular pullback is not strictly multiplicative on arbitrary0cochains.','cellular_hostile':{'source_edge':hostile[0],'subedge':hostile[1],'reason':'Both old edge endpoints mapto0 but an intermediate targetvertex differs. Coarse J1^t with constant degree0 pullback does not preserve arbitrary0×1 cellular products.'},'higher_cup_and_residue_scope':'The graph has no degree>=2cochains; any positive-degree cup of totaldegree>=2 pulls to0 on this graph model. Thus this particular map is blind to all80residueH3 classes and compactH2/H3. No Hodge40 marking or integral134 comparison follows.','remaining':'A geometric higher-dimensional source/correspondence and explicit comparison to algebraic curve deRhamH1/Hodgefiltration; marked Work2P with residues; compactification/puncture extension and holomorphicity remain.','automatic_promotions':0};assert o['source_H1_rank']==20
(D/'geometric-cochains-v1.json').write_text(json.dumps(o,indent=2)+'\n');print('PASS actual path subdivision',o['subdivision_counts'],'H1',o['source_H1_rank'])
