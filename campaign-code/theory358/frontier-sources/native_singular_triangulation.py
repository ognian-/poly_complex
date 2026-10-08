"""Literal integral nativeCW -> singular phase-grid triangulation, no C4."""
from pathlib import Path
import sys,json,hashlib
from itertools import permutations
ROOT=Path(__file__).resolve().parents[3];sys.path.insert(0,str(ROOT/'apoly'))
import theory348_integral as native
D=Path(__file__).resolve().parent

def add(target,key,value):
 target[key]=target.get(key,0)+value
 if not target[key]:del target[key]
def canonical(simplex):
 # A global shift by3 does not change the actual map intoR4/3Z4.
 shifts=tuple(3*(a//3) for a in simplex[0])
 return tuple(tuple(x-s for x,s in zip(v,shifts)) for v in simplex)
def permutation_sign(p):
 return (-1)**sum(a>b for i,a in enumerate(p) for b in p[i+1:])
def cell_image(degree,address):
 origin,axes=native.decode_cell(degree,address,native.RETAINED)
 out={}
 for ordering in permutations(axes):
  v=list(origin);vertices=[tuple(v)]
  for axis in ordering:v[axis]+=1;vertices.append(tuple(v))
  add(out,canonical(tuple(vertices)),permutation_sign(ordering))
 return out
def chain_image(degree,chain):
 out={}
 for address,c in chain.items():
  for simplex,s in cell_image(degree,address).items():add(out,simplex,c*s)
 return out
def singular_boundary(chain):
 out={}
 for simplex,c in chain.items():
  if len(simplex)==1:continue
  for i in range(len(simplex)):
   add(out,canonical(simplex[:i]+simplex[i+1:]),c*(-1)**i)
 return out
def shift_native(degree,address,axis):
 v,a=native.decode_cell(degree,address,native.RETAINED)
 v=tuple((x+int(i==axis))%3 for i,x in enumerate(v))
 return native.cell_address(v,a,native.RETAINED)
def shift_singular(chain,axis):
 out={}
 for s,c in chain.items():
  shifted=tuple(tuple(x+int(i==axis) for i,x in enumerate(v)) for v in s)
  add(out,canonical(shifted),c)
 return out
def run():
 boundary_checks=0;deck_checks=0;counts=[];all_receipts=[]
 for degree,count in enumerate(native.CELL_COUNTS[:4]):
  words=set();degree_receipts=[]
  for address in range(count):
   J=cell_image(degree,address)
   assert not words.intersection(J),'distinct nativecells mustretain distinct singularmaps'
   words.update(J)
   if degree:
    actual=singular_boundary(J)
    expected=chain_image(degree-1,native.boundary(degree,{address:1},native.RETAINED))
    assert actual==expected,(degree,address)
    boundary_checks+=1
   for axis in range(4):
    assert shift_singular(J,axis)==cell_image(degree,shift_native(degree,address,axis))
    deck_checks+=1
   degree_receipts.append({'address':address,'simplices':[{'lift_vertices':[list(v) for v in s],'coefficient':c} for s,c in sorted(J.items())]})
  counts.append(len(words));all_receipts.append({'degree':degree,'cells':degree_receipts})
 output={'schema':'Theory358NativeSingularTriangulation-v1','coefficient':'Z','orientation':'increasing nativeaxes and permutation sign','singular_map':'lambda -> exp(2pi*i*(sum_jlambda_j*lift_vertex_j+1/2)/3) coordinatewise','receiver':native.RETAINED,'native_cell_counts':list(native.CELL_COUNTS[:4]),'distinct_singular_simplex_counts':counts,'all_positive_degree_boundary_checks':boundary_checks,'all_coordinate_deck_generator_checks':deck_checks,'chain_injective_on_literal_map_basis':True,'C4_added':0,'automatic_promotions':0,'maps':all_receipts,'homology_comparison_authority':'classical oriented triangulation and simplicial/singular comparison; written proof separate','affine_inverse_maps_supplied':False}
 p=D/'native-singular-triangulation.json';p.write_text(json.dumps(output,indent=2,sort_keys=True)+'\n')
 pins=[]
 for f in [Path(__file__).resolve(),ROOT/'apoly/theory348_integral.py',ROOT/'apoly/theory345_overlap.py',p]:pins.append({'path':str(f.relative_to(ROOT)),'bytes':f.stat().st_size,'sha256':hashlib.sha256(f.read_bytes()).hexdigest()})
 (D/'native-singular-triangulation-freeze.json').write_text(json.dumps({'schema':'Theory358NativeTriangulationFreeze-v1','pins':pins,'boundary_checks':boundary_checks,'deck_checks':deck_checks,'automatic_promotions':0,'no_C4':True},indent=2,sort_keys=True)+'\n')
 print(json.dumps({k:v for k,v in output.items() if k!='maps'},indent=2))
if __name__=='__main__':run()
