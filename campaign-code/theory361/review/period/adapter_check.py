"""Independent supplemental check of root's new single-product/complement port."""
from pathlib import Path
import os,sys,json,copy,datetime,hashlib
os.chdir(Path(__file__).resolve().parents[4]);sys.path.insert(0,str(Path('apoly').resolve()))
from sage.all import ZZ,QQ,matrix,vector,identity_matrix,zero_matrix,prod
from itertools import product,combinations
import theory348_integral as n
import theory361_period as a
D=Path('campaign-code/theory361/period-frontier');R=Path('campaign-code/theory361/review/period')
freeze=json.loads((R/'adapter-supplement-freeze.json').read_text())
for f in freeze['files']:assert hashlib.sha256(Path(f['path']).read_bytes()).hexdigest()==f['sha256']
data=json.loads((D/'graph-product-identity.json').read_text());loops=[{(tuple(e['start']),e['axis']):e['coefficient'] for e in x} for x in data['root_curve_basis_loops']]
L=matrix(ZZ,[[1,0,0,0,0,0],[0,1,1,0,0,0],[0,1,0,1,1,0],[0,1,0,1,0,1]])
origin=vector(QQ,[QQ(1)/2+QQ(i)/100 for i in (1,2,4,8)]);axsets=list(combinations(range(4),3));vs=list(product(range(3),repeat=4));vindex={v:i for i,v in enumerate(vs)}
p=a.graph_fixture();p['loop_indices']=[3,6,8];p['projective_permutation']=[4,2,0,3,1];p['leg_orientations']=[-1,1,1]
per=p['projective_permutation'];inv=[per.index(i) for i in range(5)];basis=[vector(ZZ,[0]*4)]+list(identity_matrix(ZZ,4).rows());T=matrix(ZZ,[basis[inv[i]]-basis[inv[0]] for i in range(1,5)])
def fresh_cube(pattern):
 c=T*origin;A=T*matrix(ZZ,4,3,lambda i,j:L[i,2*j+pattern[j]]);out={}
 for axes in axsets:
  r=next(i for i in range(4) if i not in axes);B=matrix(QQ,[A.row(i) for i in axes]);det=B.det()
  if not det:continue
  ranges=[]
  for i in axes:
   vals=[c[i]+sum(A[i,j]*v[j] for j in range(3)) for v in product((0,1),repeat=3)]
   ranges.append(range(int(min(vals).ceil()),int(max(vals).floor())+1))
  for k in product(*ranges):
   u=B.inverse()*(vector(QQ,k)-vector(QQ,[c[i] for i in axes]))
   if all(0<x<1 for x in u):
    v=[0]*4;pt=c+A*u;assert pt[r].denominator()!=1
    for i,q in zip(axes,k):v[i]=int((q-1)%3)
    v[r]=int(pt[r].floor()%3);address=4*vindex[tuple(v)]+axsets.index(axes);out[address]=out.get(address,0)+int(det)
 return out
cache={b:fresh_cube(b) for b in product((0,1),repeat=3)};chain={}
for es in product(*(list(loops[i]) for i in p['loop_indices'])):
 shift=T*L*vector(ZZ,[q for e in es for q in e[0]]);co=int(prod(p['leg_orientations'])*prod(loops[i][e] for i,e in zip(p['loop_indices'],es)))
 for address,c in cache[tuple(e[1] for e in es)].items():
  v,axes=n.decode_cell(3,address);w=tuple(int((v[j]+shift[j])%3) for j in range(4));b=n.cell_address(w,axes);chain[b]=chain.get(b,0)+co*c
chain={b:c for b,c in chain.items() if c};assert chain and n.boundary(3,chain)=={}
coords=n.top_coordinates(chain);row=[coords.get(l,0) for l in n.top_labels()]
out=a.graph(p);assert out['native84_coordinates']==row
assert {x['address']:x['coefficient'] for x in out['signed_native_chain']}==chain
compact=json.loads((D/'integral-compactification-maps.json').read_text());assert out['marked_compact10_image']==list(matrix(ZZ,compact['marked_jpush_homology_matrix'])*vector(ZZ,row))
assert out['producer_quotient_residual']==[0]*5 and out['geometric_compact_basis_supplied'] is False
positive=copy.deepcopy(p);positive['leg_orientations']=[1,1,1];pos=a.graph(positive);assert out['native84_coordinates']==[-x for x in pos['native84_coordinates']]
host=[]
for key,val in [('loop_indices',[0,10,2]),('loop_indices',[False,6,8]),('leg_orientations',[0,1,1]),('leg_orientations',[True,1,1]),('projective_permutation',[4,2,0,3,3]),('transverse_root','unmarked root'),('native_marking','root0 omitted'),('coefficients','Q'),('automatic_promotions',1),('source_card_cast',True)]:
 bad=copy.deepcopy(p);bad[key]=val
 try:a.graph(bad)
 except ValueError:host.append(key)
 else:raise AssertionError(('accepted hostile',key))
c=a.complement_fixture();c['theta_entries']=[[11,9,5],[43,12,-7],[80,59,11],[83,0,-2]];co=a.complement(c)
F=matrix(ZZ,json.loads((D/'retained-complement-maps.json').read_text())['adapted_unimodular_cohomology_frame']);Theta=identity_matrix(ZZ,84)
for i,j,v in c['theta_entries']:Theta[i,j]=v
bounds=[0,10,40,60,84];frame=Theta*F;I=identity_matrix(QQ,84);Z=zero_matrix(QQ,84)
P=[matrix(QQ,x) for x in co['actual_cohomology_projections']]
for b,pb in enumerate(P):
 E=matrix(ZZ,84,84,lambda i,j:int(i==j and bounds[b]<=i<bounds[b+1]));assert pb==frame.inverse()*E*frame and all(x.denominator()==1 for x in pb.list())
assert sum(P)==I and all(x*y==(x if i==j else Z) for i,x in enumerate(P) for j,y in enumerate(P))
repair=a.complement(a.complement_fixture('deck-equivariant'));Ps=[matrix(QQ,x) for x in repair['actual_cohomology_projections']]
assert Ps==[matrix(QQ,x) for x in json.loads((D/'retained-complement-maps.json').read_text())['rational_deck_projectors']]
for key,val in [('theta_entries',[[11,9,1],[11,9,2]]),('theta_entries',[[9,11,1]]),('theta_entries',[[11,9,True]]),('theta_entries',[[11,9,101]]),('theta_entries',[[11,9,1]]*65),('coefficient_ring','Q'),('physical_geometric_section',True),('native_rank',True),('mode','MHS-equivariant')]:
 bad=copy.deepcopy(c);bad[key]=val
 try:a.complement(bad)
 except ValueError:host.append('complement:'+key)
 else:raise AssertionError(('accepted hostile',key))
bad=a.complement_fixture('deck-equivariant');bad['coefficient_ring']='Z'
try:a.complement(bad)
except ValueError:host.append('equivariant:integral coefficient cast')
else:raise AssertionError('integral equivariant cast')
(R/'adapter-fresh-input.json').write_text(json.dumps(p,indent=2)+'\n');(R/'adapter-fresh-output.json').write_text(json.dumps(out,indent=2)+'\n')
result={'schema':'Theory361IndependentAdapterCheck-v1','finished_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'fresh_loop_indices':p['loop_indices'],'fresh_projective_permutation':per,'fresh_leg_orientations':p['leg_orientations'],'fresh_native_chain_nonzero':True,'fresh_native_chain_cells':len(chain),'fresh_chain_and84_marking_equal_independent_intersections':True,'fresh_marked_compact10_image_equal':True,'fresh_quotient_residual_zero':True,'orientation_reversal_exact_negation':True,'sparse_four_entry_complement_projection_check':True,'unique_equivariant_port_matches_independently_reconstructed_projectors':True,'hostiles_rejected':host,'review_guard':'root code supplement frozen independently; no whole-family rerun, no physical compact cycle basis, no new period integral','automatic_promotions':0}
(R/'adapter-check-results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
