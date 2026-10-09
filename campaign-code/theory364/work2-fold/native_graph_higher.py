"""Changed higher receiver on the literal41/54 native graph, with retained paths."""
from pathlib import Path
import sys,json
from collections import deque
from sage.all import ZZ,matrix
sys.path.insert(0,str(Path.cwd()/'campaign-code/theory361/work2-frontier'))
import heisenberg_probe as H
OUT=Path(__file__).resolve().parent
inc=json.load(open('evidence/Work2-native-prism-incidence-v1.json'))['incidence'];prior=json.load(open('campaign-code/theory358/root/work2-poly-group-comparison.json'))
edges=inc['face_endpoints'];tree=prior['source_tree'];chords=prior['source_chords'];adj={i:[] for i in range(41)}
for e in tree:
 u,v=edges[e];adj[u].append((v,e+1));adj[v].append((u,-e-1))
paths={0:[]};queue=deque([0])
while queue:
 u=queue.popleft()
 for v,e in adj[u]:
  if v not in paths:paths[v]=paths[u]+[e];queue.append(v)
assert len(paths)==41
inverse=lambda w:[-v for v in reversed(w)]
loops=[paths[edges[e][0]]+[e+1]+inverse(paths[edges[e][1]]) for e in chords]
def walk(w):
 v=0
 for a in w:
  u,t=edges[abs(a)-1];assert v==(u if a>0 else t);v=t if a>0 else u
 assert v==0
for w in loops:walk(w)
def expand(w):return [e for a in w for e in (loops[a-1] if a>0 else inverse(loops[-a-1]))]
relators=[[2,3,-2,-3],[1,3,2,-1,-2],[1,3,-1,-3]]+[[j] for j in range(4,15)]
images=[H.inv(H.X),H.Y,H.Z]+[H.E]*11
closed=[]
for word in relators:
 expanded=expand(word);walk(expanded);g=H.E
 for a in word:g=H.mul(g,images[a-1] if a>0 else H.inv(images[-a-1]))
 assert g==H.E;closed.append(dict(chord_word=word,actual_signed_native_edge_path=expanded,group_endpoint=list(g)))
d1=matrix(ZZ,41,54,0)
for j,(u,v) in enumerate(edges):d1[u,j]=-1;d1[v,j]=1
d2=matrix(ZZ,54,len(relators),0)
for j,row in enumerate(closed):
 for a in row['actual_signed_native_edge_path']:d2[abs(a)-1,j]+=1 if a>0 else -1
assert d1*d2==0 and d1.rank()==40 and d2.rank()==12
S=d2.smith_form()[0];snf=[abs(int(S[i,i])) for i in range(min(S.nrows(),S.ncols())) if S[i,i]];assert snf==[1]*12
out=dict(schema='Theory364ActualNativeGraphHigherHeisenbergReceiver-v1',automatic_promotions=0,original_graph=dict(vertices=41,edges=54,basepoint=0,tree=tree,chords=chords),literal_chord_loops=[dict(chord_generator=i+1,chord_edge=e,signed_native_edge_path=w,assigned_Heis_element=list(images[i])) for i,(e,w) in enumerate(zip(chords,loops))],new_receiver='attach14 literal2disks and1 mapping-torus3cell; a changed receiver, not the original completed Work2 cubical complex',actual_relator_disks=closed,third_cell=dict(carrier='cellular mappingtorus of torus mapF_cell homotopic toF(b,c)=(b,c+b)',lift='g(b)=0 for0<=b<=1/2,2b-1 for1/2<=b<=1;h(b)=2b then1;F_cell(b,c)=(g(b),c+h(b));g(b+1)=g(b)+1,h(b+1)=h(b)+1',characteristic_prism='[0,1]^2 x[0,1]; topfaceF_cell, bottomidentity, four side-prisms with retained y,z,t words; map all faces into the14 attacheddisks through their literal native edge paths',chain_boundary='(t*z-1)e_[y,z]+(z-1)e_tzyt^-1y^-1+(1-y)e_tzt^-1z^-1',source_chord_t_y_z=[1,2,3],additional_killed_chords=list(range(4,15))),ordinary_integral_chain=dict(cell_ranks=[41,54,14,1],boundary1_rank=40,boundary2_rank=12,boundary3_rank=0,nonzero_smith_boundary2=snf,homology_free_ranks=[1,2,2,1],torsion=[]),full_group='Heis(Z), presented by[y,z], tzyt^-1y^-1,[t,z], remaining11generatorskilled',aspherical_authority='written actual mappingtorus homotopy and tree-collapse/kill-cell argument; untruncated free resolution separate artifact',original_Work2_cochain_324_primitive486_period85_map_supplied=False,original_cubical_commuting_relation_transfer=False)
(OUT/'native-graph-higher-receiver-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('actual41/54 graph14newdisks1genuine3cell; ranks41,54,14,1; homology1,2,2,1; torsion0',flush=True)
