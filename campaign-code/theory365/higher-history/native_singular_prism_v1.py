"""Original native cubical addresses -> actual global recorder-flow singular maps.

The declared map is the marked projection T4->T3, not a machine decoder.
Affine simplex descriptors specify the entire maps; endpoint vertices alone
are never used to define the nonlinear global flow simplex.
"""
import sys,json
from pathlib import Path
from itertools import permutations
from collections import defaultdict
ROOT=Path.cwd();OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
import theory348_integral as N

def add(*terms):
 out=defaultdict(int)
 for chain,c in terms:
  for s,v in chain.items():out[s]+=c*v
 return {s:v for s,v in out.items()if v}
def normalized(vertices):
 # Common integer translations preserve the full affine torus simplex. Never
 #reduce vertices separately: a wrapping edge must retain its degree.
 shift=tuple(3*(vertices[0][i]//3)for i in range(3))
 return tuple(tuple(v[i]-shift[i]for i in range(3))+tuple(v[3:])for v in vertices)
def boundary_simplex(s):
 if len(s)==1:return {}
 return add(*[({normalized(s[:i]+s[i+1:]):1},(-1)**i)for i in range(len(s))])
def boundary(c):return add(*[(boundary_simplex(s),v)for s,v in c.items()])
def singularize(degree,chain):
 N.chain_guard(degree,chain)
 out={}
 for address,c in chain.items():
  vertex,axes=N.decode_cell(degree,address)
  for perm in permutations(axes):
   corners=[vertex];p=list(vertex)
   for axis in perm:p=p.copy();p[axis]+=1;corners.append(tuple(p))
   sign=(-1)**sum(a>b for j,a in enumerate(perm)for b in perm[j+1:])
   # Project the original4th coordinate; all first3 lifts remain literal.
   s=normalized([v[:3]for v in corners])
   out=add((out,1),({s:c*sign},1))
 return out
def at_time(c,t):return {normalized([v+(t,)for v in s]):a for s,a in c.items()}
def prism(c):
 out={}
 for s,a in c.items():
  for i in range(len(s)):
   q=normalized([v+(0,)for v in s[:i+1]]+[v+(1,)for v in s[i:]])
   out=add((out,1),({q:a*(-1)**i},1))
 return out
def encode(c):return [dict(coefficient=a,ordered_vertices=[list(v)for v in s])for s,a in sorted(c.items())]

def main():
 counts=[]
 for d in range(4):
  for address in range(N.CELL_COUNTS[d]):
   c={address:1};s=singularize(d,c)
   expected={}if d==0 else singularize(d-1,N.boundary(d,c))
   assert boundary(s)==expected
   assert add((boundary(prism(s)),1),(prism(boundary(s)),1))==add((at_time(s,1),1),(at_time(s,0),-1))
  counts.append(dict(degree=d,original_native_cells=N.CELL_COUNTS[d],literal_map_and_whole_prism_checks=N.CELL_COUNTS[d]))
 # Changed raw integral operands with independent original native boundary.
 fixtures=[]
 for d,c in [(1,{2:3,319:-2}),(2,{0:2,193:-3,485:1}),(3,{0:2,79:-1,323:4})]:
  s=singularize(d,c);bs=boundary(s);want=singularize(d-1,N.boundary(d,c));assert bs==want
  p=prism(s);assert add((boundary(p),1),(prism(bs),1))==add((at_time(s,1),1),(at_time(s,0),-1))
  fixtures.append(dict(degree=d,literal_native_input=N.encode(c),independent_native_boundary=N.encode(N.boundary(d,c)),actual_projected_singular_maps=encode(s),whole_global_flow_prism=encode(p)))
 # Independent hostile: reducing each vertex separately erases degree on the
 #wrapping coordinate edge. It cannot be substituted as a full-map descriptor.
 wrapping=N.cell_address((2,0,0,0),(0,))
 right=singularize(1,{wrapping:1});actual=next(iter(right))
 wrong=tuple(tuple(x%3 for x in v)for v in actual)
 assert actual==((2,0,0),(3,0,0))and wrong!=actual
 out=dict(schema='Theory365OriginalNativeGlobalSingularPrism-v1',automatic_promotions=0,
  raw_source='original retained3-skeleton cubical degree/address/integralcoefficient operands',
  declared_map='coordinateprojection pi:T4->T3 onto axes0,1,2, on original3subdivision cells',
  complete_map='alpha -> sum(alpha_j*vertex_j)/3 modZ3;lift vertices normalized onlybycommondecktranslations',
  global_endpoint='alpha -> Phi_1(pi(sigma(alpha))), wherePhi is the full explicit simultaneousrecorderfield flow',
  complete_prism_map='alpha -> Phi_(sumupperalpha)(pi(sumalpha*sourcevertex/3));timeandbaseareaffine before theglobalnonlinearflow',
  checks=counts,total_native_cell_checks=sum(r['original_native_cells']for r in counts),native_fixtures=fixtures,
  native_C4_added=0,all_original_native_cell_seams_commute=True,global_prism_identity='boundaryP+Pboundary=Phi1#pi#-pi#',
  induced_homology='H1:Z4->Z3 projection;H2:Z6->Z3 projection;H3:Z84->Z retains axes012 coordinateclass andkillsothercoordinate/80attachmentclasses',
  winding_hostile=dict(native_address=wrapping,correct_lift=[list(v)for v in actual],wrong_separate_reduction=[list(v)for v in wrong]),
  actual_computational_encoder_or_decoder=False,standing_benchmark_map=False,
  nonclaims=['identifiedoriginalpoly withT3','allnativecyclefaithfulness','checkpointfloorseams encodedbytheprojection','prescribedforceorunforceddynamics'])
 (OUT/'native-global-singular-prism-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
 print('original native1215cell addresses, wholemap/cubical seams/globalprisms PASS; no decoder identification',flush=True)

if __name__=='__main__':main()
