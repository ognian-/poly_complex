from pathlib import Path
from fractions import Fraction as Q
from collections import Counter,defaultdict
import json,gzip
D=Path(__file__).parent;r=json.load(gzip.open(D/'heisenberg-D4-common-refinement-v1.json.gz','rt'));old=json.load(open('campaign-code/theory391/integral-history/heisenberg-nonoverlapping-cube-v1.json'));faces=Counter();source=defaultdict(Q);target=defaultdict(Q);polys={};boundary=[]
for p in r['pieces']:
 vs=[tuple(Q(a)for a in v)for v in p['vertices']];source[p['source']]+=Q(p['volume']);target[p['target']]+=Q(p['volume'])
 for f in p['facets']:
  key=tuple(sorted(vs[i]for i in f));faces[key]+=1;polys[key]=p['source']
interior=0
for f,c in faces.items():
 ext=any(all(v[a]==q for v in f)for a,qs in enumerate([(0,4),(0,4),(0,16)])for q in qs)
 if ext:assert c==1;boundary.append(f)
 else:assert c==2,(c,f);interior+=1
bset=set(boundary);paired=0;mapping=[]
for f in boundary:
 si=polys[f];pair=next((p for p in old['paired_faces']if p['source_face']==si),None)
 if pair is None:continue
 if 'k'in pair:
  k=pair['k'];im=tuple(sorted((Q(0),y,z-4*y+16*k)for x,y,z in f))
 else:
  ax=int(pair['affine_map'][-1]);amount=4 if ax<2 else 16;im=tuple(sorted(tuple(v[i]-(amount if i==ax else 0)for i in range(3))for v in f))
 assert im in bset,(si,pair,f,im);paired+=1;mapping.append(dict(source_vertices=[[str(x)for x in v]for v in f],target_vertices=[[str(x)for x in v]for v in im],original_pair=pair))
assert paired*2==len(boundary)
# Volume ofeachsourceD4tet andeach targetfundamentaltet multipliedby256.
from sage.all import matrix,QQ
for i,t in enumerate(old['tetrahedra']):
 vv=[vector for vector in[[QQ(x)for x in a]for a in t]];v=abs(matrix(QQ,[[vv[j][k]-vv[0][k]for k in range(3)]for j in[1,2,3]]).det())/6;assert source[i]==target[i]==256*Q(str(v))
out=dict(schema='Theory392HeisenbergFullFaces-v1',piece_count=len(r['pieces']),interior_polygon_faces=interior,boundary_polygon_faces=len(boundary),paired_boundary_faces=paired,all_internal_faces_exactly_twice=True,all_source_and_target_tetrahedron_volume_weights256=True,full_boundary_vertex_maps=mapping,proof='Thecommonrefinementisface-to-face: everyinteriorpolygonappearsexactlytwice andeveryouterpolygononce. EveryouterpieceispushedbyitsoriginalD4conjugated13facepairingtoauniqueidenticaltargetpolygon. Thereforebarycentricfaceflagtriangulationsidentifyeverycommonfaceincludingquotientseams. Allstoredverticesarerational andallmapsareexplicit.',automatic_promotions=0)
(D/'heisenberg-full-face-verification-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,sort_keys=True).encode(),mtime=0));print('interior',interior,'boundary',len(boundary),'paired',paired)
