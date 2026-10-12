from pathlib import Path
from fractions import Fraction as Q
from collections import Counter
import json,gzip
import sympy as S
D=Path(__file__).parent;P=D.parent/'integral-history'
p=json.load(gzip.open(P/'heisenberg-D4-common-refinement-v1.json.gz','rt'));f=json.load(gzip.open(P/'heisenberg-full-face-verification-v1.json.gz','rt'));counts=Counter();volume=Q(0)
for piece in p['pieces']:
 vs=[tuple(map(Q,v))for v in piece['vertices']];vol=Q(piece['volume']);assert vol>0;volume+=vol
 for face in piece['facets']:counts[tuple(sorted(vs[i]for i in face))]+=1
assert volume==256 and set(counts.values())=={1,2}
boundary={face for face,n in counts.items()if n==1};internal=sum(n==2 for n in counts.values());seen=Counter();x,y,z=S.symbols('x y z')
for row in f['full_boundary_vertex_maps']:
 src=[tuple(map(Q,v))for v in row['source_vertices']];dst=[tuple(map(Q,v))for v in row['target_vertices']];raw=row['original_pair']['affine_map'];raw=[x,y-1,z] if raw=='subtract e1' else [x,y,z-1] if raw=='subtract e2' else raw;form=[S.sympify(e,locals={'x':x,'y':y,'z':z})for e in raw];got=[]
 for u in src:
  sub={x:S.Rational(u[0])/4,y:S.Rational(u[1])/4,z:S.Rational(u[2])/16};got.append(tuple(Q(str(a.subs(sub)*b))for a,b in zip(form,[4,4,16])))
 assert set(got)==set(dst) and tuple(sorted(src))in boundary and tuple(sorted(dst))in boundary
 seen[tuple(sorted(src))]+=1;seen[tuple(sorted(dst))]+=1
assert set(seen)==boundary and set(seen.values())=={1}
out={'schema':'Theory392IndependentHeisenbergReview-v1','positive_piece_count':len(p['pieces']),'rational_volume_sum':str(volume),'internal_faces_exactly_twice':internal,'boundary_faces_exactly_once':len(boundary),'full_D4_conjugated_affine_pairs':len(f['full_boundary_vertex_maps']),'all_boundary_faces_covered_once':True,'scope':'Stored rational intersection pieces and complete affine seam maps reconstructed; convex-intersection enumeration not rerun. Compatible barycentric subdivision/prism is a written geometric argument.','automatic_promotions':0}
(D/'heisenberg-independent-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
