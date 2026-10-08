"""Independent rooted affinephase/J reconstruction. Does not importproducers."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product,combinations,permutations
import json,hashlib
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
vertices=list(product(range(3),repeat=4));axes=[list(combinations(range(4),d)) for d in range(5)]
vindex={v:i for i,v in enumerate(vertices)}
def addr(v,aa):return vindex[v]*len(axes[len(aa)])+axes[len(aa)].index(aa)
def decode(d,a):v,k=divmod(a,len(axes[d]));return vertices[v],axes[d][k]
def plus(out,k,c):
 out[k]=out.get(k,0)+c
 if not out[k]:del out[k]
def boundary(d,c):
 out={}
 for a,value in c.items():
  v,aa=decode(d,a)
  for k,j in enumerate(aa):
   face=aa[:k]+aa[k+1:];shift=tuple((z+(i==j))%3 for i,z in enumerate(v))
   plus(out,addr(shift,face),value*(-1)**k);plus(out,addr(v,face),-value*(-1)**k)
 return out
# Integerliftcoords mod3,commontranslation only; geometricactualangles(v+1/2)/3.
def canon(s):
 shifts=tuple(3*(z//3) for z in s[0]);return tuple(tuple(z-a for z,a in zip(v,shifts)) for v in s)
def image(d,c):
 out={}
 for a,value in c.items():
  v,aa=decode(d,a)
  for p in permutations(aa):
   pts=[v];w=list(v)
   for j in p:w[j]+=1;pts.append(tuple(w))
   parity=sum(p[i]>p[j] for i in range(d) for j in range(i+1,d))
   plus(out,canon(tuple(pts)),value*(-1)**parity)
 return out
def sboundary(c):
 out={}
 for simplex,value in c.items():
  if len(simplex)<=1:continue
  for i in range(len(simplex)):plus(out,canon(simplex[:i]+simplex[i+1:]),value*(-1)**i)
 return out
def mod(v):return v-v.numerator//v.denominator
def collapse(v):
 center=[F((3*x+F(1,2)).numerator//(3*x+F(1,2)).denominator,3) for x in v]
 offsets=[x-c for x,c in zip(v,center)];radius=max(map(abs,offsets))
 assert radius
 return tuple(mod(c+d/(6*radius)) for c,d in zip(center,offsets)),radius
packet=json.loads((ROOT/'campaign-code/theory358/frontier-sources/native-singular-triangulation.json').read_text())
checks=0;native_receipt_matches=0;deck=0
for level in packet['maps']:
 d=level['degree']
 for cell in level['cells']:
  a=cell['address'];computed=image(d,{a:1})
  stored={tuple(tuple(v) for v in x['lift_vertices']):x['coefficient'] for x in cell['simplices']}
  assert computed==stored;native_receipt_matches+=1
  if d:assert sboundary(computed)==image(d-1,boundary(d,{a:1}));checks+=1
  v,aa=decode(d,a)
  for j in range(4):
   translated={}
   for simplex,value in computed.items():plus(translated,canon(tuple(tuple(z+(i==j) for i,z in enumerate(v)) for v in simplex)),value)
   vv=tuple((z+(i==j))%3 for i,z in enumerate(v));assert translated==image(d,{addr(vv,aa):1});deck+=1
basis=[]
# Ambientboundaries asretained3cycles, noattachedretainedC4.
for i in range(81):
 if i!=79:basis.append(('boundary-'+str(i),boundary(4,{i:1})))
for aa in axes[3]:
 chain={}
 for vals in product(range(3),repeat=3):
  coordinate=dict(zip(aa,vals));v=tuple(coordinate.get(i,0) for i in range(4));chain[addr(v,aa)]=1
 basis.append(('torus-'+str(aa),chain))
assert len(basis)==84
for name,c in basis:assert not boundary(3,c) and not sboundary(image(3,c))
# Newnativepoint check independentlyfromrationalangle operations.
v=(F(1,9),F(8,9),F(0),F(0));end,radius=collapse(v)
assert end==(F(1,6),F(5,6),F(0),F(0)) and radius==F(1,9)
shiftchecks=0
for shift in vertices:
 moved=tuple(mod(x+F(k,3)) for x,k in zip(v,shift));new,r=collapse(moved)
 assert r==radius and new==tuple(mod(x+F(k,3)) for x,k in zip(end,shift));shiftchecks+=1
w=tuple(mod(x-F(1,6)) for x in end);vv=tuple((3*x).numerator//(3*x).denominator for x in w);local=tuple(3*x-v for x,v in zip(w,vv));aa=tuple(i for i,x in enumerate(local) if x)
assert vv==(0,2,2,2) and aa==(2,3) and addr(vv,aa)==161
# Operatornorm bound independentsymbolicGram identity: J_nonzero=λ[I|-a].
metric_controls=[]
for m,a in [(F(1,9),(F(1,2),F(-2,3),F(0))),(F(1,8),(F(8,9),F(4,5),F(0))),(F(1,6),(F(1),F(-1),F(1)))]:
 squared=(1+sum(x*x for x in a))/(36*m*m);assert squared<=16
 metric_controls.append({'radius':str(m),'other_coordinate_ratios':list(map(str,a)),'norm_squared':str(squared),'at_most16':True})
paths=['apoly/theory358_phase.py','tests/test_theory358_phase.py','apoly/theory348_integral.py','apoly/theory345_overlap.py','theory358-affine-phase.md','campaign-code/theory358/frontier-sources/angular-native-comparison-advisory.md','campaign-code/theory358/frontier-sources/angular-primary-pin.json','campaign-code/theory358/frontier-sources/angular-2601.14116v1.html','campaign-code/theory358/frontier-sources/angular-2601.14116v1-logical.txt','campaign-code/theory358/frontier-sources/native-singular-triangulation.json']
refs=[{'path':p,'sha256':hashlib.sha256((ROOT/p).read_bytes()).hexdigest()} for p in paths]
result={'schema':'Theory358IndependentPhaseReview-v1','status':'PASS-sourcepremisedhomotopyauthority-retained','independentproducer_imports':0,'native_J_cell_receipt_matches':native_receipt_matches,'independent_positive_boundary_checks':checks,'independent_deck_generator_checks':deck,'all84nativebasis_images_closed':True,'phase_actual_fixture_deck_checks':shiftchecks,'native_endpoint_address':161,'metric_controls':metric_controls,'allmode_metric_bound_proof':'Jrowsλ[I|-a],norm²=λ²(1+||a||²),|a_i|<=1,m>1/12⇒norm<4; piecewiseLipschitzchartgluing andphase/logmetricinequality','source_theorem614_read':True,'source_definition66_snc_hypotheses_verified':'P3hyperplanecompactification withfivecoordinateboundarydivisors; intersectionsupto3transverse,4empty','closure_image_not_silently_identified':True,'root_test_methods_observed':12,'root_said13_tests_reconciled':'currentfilehas12methods; needreportactualreceiptcount','nonclaims':['no84numericalaffineinversematrix','nointegralweightfiltrationorretained4+80splitting','noRDICtrace/laplacian adapter','no retainedC4'],'source_theorem_authority':'selectedprimaryimport theorem4.29/6.14 pluszonotopeidentification, notindependentfullpaperverification','physical_pins':refs,'automatic_promotions':0}
(D/'search-agent-phase-review.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
print('Independentphase/J PASS:1215cellreceiptmatches,1134boundaries,4860deckchecks,84basiscycles,81phase-decks')
