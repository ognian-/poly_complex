from pathlib import Path
from hashlib import sha256
from itertools import combinations
import json,sys
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(R/'apoly'))
import theory348_integral as native
inc=json.loads((R/'evidence/Work2-native-prism-incidence-v1.json').read_text())['incidence']
hom=json.loads((R/'evidence/Work2-native-prism-homology-v1.json').read_text())
edges=inc['face_endpoints'];chords=hom['chord_face_indices'];tree=hom['spanning_tree_face_indices']
assert len(chords)==14 and len(tree)==40 and len(edges)==54
loops=[]
for a in range(4):
 chain={}
 for k in range(3):
  v=[0]*4;v[a]=k;chain[native.cell_address(tuple(v),(a,),native.RETAINED)]=1
 assert not native.boundary(1,chain,native.RETAINED)
 loops.append(chain)
edge_images={str(e): [[k,v]for k,v in sorted(loops[chords.index(e)].items())] if e in chords[:4] else [] for e in range(54)}
fillers=[]
for a,b in combinations(range(4),2):
 squares={}
 for k in range(3):
  for l in range(3):
   v=[0]*4;v[a]=k;v[b]=l;squares[native.cell_address(tuple(v),(a,b),native.RETAINED)]=1
 assert not native.boundary(2,squares,native.RETAINED)
 fillers.append(dict(word=[a+1,b+1,-a-1,-b-1],actual_disk='[0,1]^2 -> phase torus using positive meridians a,b; subdivided3by3 before boundary identifications',oriented_native_squares=[[i,c]for i,c in sorted(squares.items())],boundary_chain_zero=True,attaching_word_retained=True))
packet=dict(schema='Theory358ActualWork2PolyGroupComparison-v1',source_vertices=41,source_edges=54,source_tree=tree,source_chords=chords,chosen_chords=chords[:4],target_basepoint=[0,0,0,0],edge_images=edge_images,
 source_pi1='F14',target_pi1='Z4',all_vertices_mapped_to_target_basepoint=True,
 relation_cells_to_attach_to_source=[dict(kill_generator=i)for i in range(5,15)]+fillers,
 source_original_graph_unchanged=True,quotient_source_receiver_is_separate=True,
 induced_group_surjection='firstfour marked chord generators -> positive meridians; other10 ->identity',
 kernel='normal closure of10killedgenerators and6commutators; free group of countably infinite rank',
 original_target_C4_added=0,canonical_choice=False,all_degree_equivalence_claimed=False,
 source_pins=[dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())for p in ['evidence/Work2-native-prism-incidence-v1.json','evidence/Work2-native-prism-homology-v1.json']],automatic_promotions=0)
(R/'campaign-code/theory358/root/work2-poly-group-comparison.json').write_text(json.dumps(packet,indent=2,sort_keys=True)+'\n')
print('PASS actual54edge group quotient map,4meridians,6nine-square disks')
