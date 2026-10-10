"""Actual marked native cells, radial retract, periods and Laurent deck seams."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations
import json,sys,hashlib,random
sys.dont_write_bytecode=True
R=Path.cwd();O=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'));import theory348_integral as C
def can(x):return json.dumps(x,sort_keys=True,separators=(',',':')).encode()
def pin(p):b=Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):p=O/n;p.write_bytes(can(x)+b'\n');return pin(p)
freeze=pin(O/'source-first-intake-receipt-v1.json')
def radial(x,v,t):
 c=tuple((Q(a)+Q(1,2))/3 for a in v);d=tuple(a-b for a,b in zip(x,c));norm=max(abs(a)for a in d)
 if norm==0:raise ValueError('puncture excluded')
 if norm>Q(1,6):raise ValueError('literal closed cube')
 factor=1-t+t/(6*norm)
 return tuple(a+factor*b for a,b in zip(c,d))
samples=[]
for v in C.VERTICES:
 c=tuple((Q(a)+Q(1,2))/3 for a in v)
 for d in [(Q(1,30),Q(-1,60),Q(1,90),0),(Q(1,6),Q(1,12),0,0),(-Q(1,6),0,Q(1,6),0)]:
  x=tuple(a+b for a,b in zip(c,d));end=radial(x,v,1)
  assert max(abs(a-b)for a,b in zip(end,c))==Q(1,6)
  for t in [Q(0),Q(1,3),Q(2,3),Q(1)]:
   h=radial(x,v,t);assert max(abs(a-b)for a,b in zip(h,c))<=Q(1,6);assert h!=c
   if max(abs(a-b)for a,b in zip(x,c))==Q(1,6):assert h==x
  samples.append(dict(vertex=list(v),point=[str(a)for a in x],retract=[str(a)for a in end]))
# Every native face uses the literal retained sign convention; geometry widths1/3.
cells=[]
for k in range(4):
 for a in range(C.CELL_COUNTS[k]):
  v,I=C.decode_cell(k,a);boundary=C.boundary(k,{a:1})if k else{}
  geometric={}
  for j,axis in enumerate(I):
   face=I[:j]+I[j+1:];upper=tuple((n+int(b==axis))%3 for b,n in enumerate(v))
   for w,sign in [(upper,(-1)**j),(v,-(-1)**j)]:
    f=C.cell_address(w,face);geometric[f]=geometric.get(f,0)+sign
  geometric={a:b for a,b in geometric.items()if b};assert boundary==geometric
  cells.append(dict(degree=k,address=a,origin=list(v),axes=list(I),lift_formula='x_j=(v_j+s_j)/3 for j in axes; x_j=v_j/3 otherwise; quotient by Z4',signed_faces=sorted(boundary.items())))
root=C.DEFAULT_ROOT;labels=C.top_labels(root);basis=C.top_basis(root);dual=C.top_dual(root)
pairings=[[int(C.evaluate(dual[L],basis[M]))for M in labels]for L in labels];assert pairings==[[int(i==j)for j in range(84)]for i in range(84)]
boundaries=[C.boundary(4,{v:1},C.COMPLETED)for v in range(81)];assert C.add(*[(b,1)for b in boundaries])=={}
compact=[]
for L in labels:
 z=basis[L];row=[]
 for I in C.AXIS_SETS[3]:
  q=sum((Q(value,27)for a,value in z.items()if C.decode_cell(3,a)[1]==I),Q());row.append(q)
 assert row==([Q(0)]*4 if L[0]=='boundary'else[Q(int(I==L[1]))for I in C.AXIS_SETS[3]])
 compact.append([str(a)for a in row])
def shifted_cell(k,a,shift):
 v,I=C.decode_cell(k,a);return C.cell_address(tuple((x+y)%3 for x,y in zip(v,shift)),I)
deck_checks=0
for axis in range(4):
 shift=tuple(int(j==axis)for j in range(4))
 for k in range(1,4):
  for a in range(C.CELL_COUNTS[k]):
   left={shifted_cell(k-1,b,shift):q for b,q in C.boundary(k,{a:1}).items()};right=C.boundary(k,{shifted_cell(k,a,shift):1});assert left==right;deck_checks+=1
# Laurent chain coefficient encodes an integer seam exactly, not its augmentation.
def laurent_boundary(k,a):
 v,I=C.decode_cell(k,a,C.COMPLETED);out=[]
 for j,axis in enumerate(I):
  face=I[:j]+I[j+1:];up=list(v);up[axis]=(up[axis]+1)%3;mon=tuple(int(l==axis and v[axis]==2)for l in range(4))
  out.extend([(C.cell_address(tuple(up),face,C.COMPLETED),mon,(-1)**j),(C.cell_address(v,face,C.COMPLETED),(0,0,0,0),-(-1)**j)])
 return out
def collect(terms):
 d={}
 for a,m,s in terms:d[a,m]=d.get((a,m),0)+s
 return {k:v for k,v in d.items()if v}
laurent=[];d2checks=0
for k in range(1,5):
 for a in range(C.CELL_COUNTS[k]):
  b=laurent_boundary(k,a);laurent.append(dict(degree=k,address=a,terms=[[z,list(m),s]for z,m,s in b]))
  if k>=2:
   assert not collect((c,tuple(x+y for x,y in zip(m,n)),s*t)for z,m,s in b for c,n,t in laurent_boundary(k-1,z));d2checks+=1
metrics=[]
for I in C.AXIS_SETS[3]:metrics.append(dict(axes=list(I),tangent_metric='G[I,I]/9 under x=(v+s_I)/3',oriented_compact_volume_period='1 for dx_I on coordinate torus; Haar probability volume on compactA is1',puncture_cube_boundary_volume='finite, 8 faces per cube; radial derivative grows like inverse distance from center'))
hostiles={
 'center':{'point':['1/6']*4,'result':'radial map undefined: norm0; point belongs removed coset'},
 'addition':{'x':['1/12']*4,'y':['1/12']*4,'x_and_y_in_U':True,'sum':['1/6']*4,'sum_in_removed_coset':True},
 'naive_times3_same_open':{'x':['1/18']*4,'x_in_U':True,'times3':['1/6']*4,'same_open_not_preserved':True},
 'multiplication_cover_correct_target':{'source':'A minus(c0+A[3])','target':'A minus{3c0}','degree':81,'kernel':'A[3]','derivative':'3 Id','map_is_algebraic_for_every_complex_abelian_surface':True},
 'radial_not_isometry':{'nearcenter':['1/30','0','0','0'],'transverse_derivative_factor':'5','fixed_flat_energy_not_preserved':True},
 'wrong_original_affine_receiver':{'native_compact_period_weight':'3, for H3(A)','native_puncture_period_weight':'4, for Q(-2)80 after localization','affine_Fermat_target_weights':[3,4,5,6],'affine_Fermat_target_weight_ranks':[10,30,20,24],'no_affine_Fermat_identification':True}}
out=dict(schema='Theory373ActualMarkedNativePuncturedSurface-v1',status='PASS',source_first_receipt=freeze,source_first=True,automatic_promotions=0,authority='advisory written reconstruction + exact native finite checks; root review required',ambient='Any complex abelian surface A=C²/Lambda with a supplied ordered integral lattice basis lambda1..lambda4 and positive orientation. Mark x->sum x_i lambda_i, no polarization or algebraicity asserted for arbitrary lattice-basis changes.',removed_coset='c0+A[3], c0=(lambda1+lambda2+lambda3+lambda4)/6',actual_cells=cells,radial_formula='H_t(c+u)=c+[(1-t)+t/(6||u||inf)]u within each closed1/3cube, excluding center. It is identity on each cube boundary, so glues periodically and is A[3]-equivariant.',radial_samples=samples,native_top_basis_labels=[[L[0],list(L[1])if isinstance(L[1],tuple)else L[1]]for L in labels],actual84_integral_pairing_matrix=pairings,compact4_period_matrix=compact,puncture80_marking='Native B_v=oriented boundary of actual cube v maps to positive local linking S3 at p_v; sole downstairs relation sum_v B_v=0. Root79 omitted exactly as native top_basis; every torus C_I remains literal 27cell coordinate torus.',deck_translation_chain_checks=deck_checks,laurent_boundary_columns=laurent,laurent_d_squared_checks=d2checks,universal_cover=dict(space='R4 minus { (n+1/2)/3 : n in Z4 }',pi1='0',pi2='0',H3_as_ZZ4_module='Z[Z4]^81, basis actual oriented boundaries of 81representative cubes; no sum relation among finite-support lifted boundaries',native_pi1='Z4',native_pi2='0',native_pi3='Z[Z4]^81 via natural equivariant degree3 Hurewicz',proof='General position of maps and nullhomotopies of dimension<=3 avoids locally finite points in R4; the full cubical tiling is contractible. Its finite-support cellular C4 boundary is injective because the only locally propagated zero-boundary coefficients are globally constant, and a finite-support constant is0; ker d3=im d4 by contractibility. Thus lifted skeleton is2connected and degree3 Hurewicz is equivariant.',k_invariant='not computed; module/homology cannot discard attaching data'),metric_guards=metrics,hostiles=hostiles,native_chain_maps='Actual cubical characteristic maps to U, together with tensor/cubical singular chain convention; oriented Kuhn subdivision gives ordinary singular-simplex chain maps in each degree. Radial H gives singular prism homotopy dP+Pd=id-i*r. Degree4 singular prisms stay in U and do not insert nativeC4.',no_broad_parent_closed=True,original_affine_Fermat_comparison=False,original_fixed_metric_identified=False,arbitrary_GL4Z_algebraic=False,global_punctured_addition=False)
save('native-punctured-surface-receipt-v1.json',out)
print(json.dumps({'status':'PASS','actual_cells':len(cells),'integral_period_pairings':84*84,'deckchecks':deck_checks,'laurentd2':d2checks,'radial_samples':len(samples)}))
