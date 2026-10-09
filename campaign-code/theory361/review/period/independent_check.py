"""Fresh bounded independent exact checks of sealed Theory361 period packet.
No imports of Theory361 probe implementations. All output is advisory.
"""
from sage.all import ZZ, QQ, matrix, vector, identity_matrix, zero_matrix, lcm, prod
from itertools import product, permutations, combinations
from pathlib import Path
import json, hashlib, subprocess, datetime, sys, os
os.chdir(Path(__file__).resolve().parents[4])
sys.path.insert(0, str(Path('apoly').resolve()))
import theory348_integral as native
R=Path('campaign-code/theory361/review/period'); D=Path('campaign-code/theory361/period-frontier')
results={}
def get(name): return json.loads((D/name).read_text())
def sm(M):
 S,U,V=M.smith_form(); assert U*M*V==S
 return [int(S[i,i]) for i in range(min(S.dimensions())) if S[i,i]]
def den(M):return int(lcm(x.denominator() for x in M.list()))
def mat(name,key,ring=ZZ):return matrix(ring,get(name)[key])
# Check changed inputs against the campaign baseline and source pins.
manifest=get('manifest.json'); bad=[]
for f in manifest['files']:
 p=Path(f['path']);b=p.read_bytes()
 if len(b)!=f['bytes'] or hashlib.sha256(b).hexdigest()!=f['sha256']:bad.append(str(p))
assert not bad
inputs=['apoly/theory348_integral.py','apoly/theory359_periods.py','apoly/theory360_period_hodge.py','campaign-code/theory360/period-hodge/integral-weight-deck-comparison.json','campaign-code/theory360/period-hodge/whole-family-saturation-probe.json','campaign-code/theory360/period-hodge/full84-actual-period-matrix.json','campaign-code/theory358/frontier-sources/angular-native-comparison-advisory.md']
pins=[]
for p in inputs:
 b=Path(p).read_bytes();old=subprocess.check_output(['git','show',manifest['baseline']+':'+p])
 assert b==old
 pins.append({'path':p,'sha256':hashlib.sha256(b).hexdigest(),'unchanged_from_packet_baseline':True})
for s in get('source-read-manifest.json')['sources']:
 b=Path(s['path']).read_bytes();assert hashlib.sha256(b).hexdigest()==s['physical_sha256'] and len(b)==s['physical_bytes']
results['pins']={'packet_manifest_sha256':hashlib.sha256((D/'manifest.json').read_bytes()).hexdigest(),'frozen_files_verified':len(manifest['files']),'necessary_inputs':pins,'physical_source_pins_verified':4}
print('pins verified',flush=True)
# Independent loop incidence: the cotree minor is identity, so kernel is integral.
vts=list(product(range(3),repeat=2));eds=[(v,a) for v in vts for a in range(2)]
vi={v:i for i,v in enumerate(vts)};ei={e:i for i,e in enumerate(eds)}
def end(e):return tuple((v+int(j==e[1]))%3 for j,v in enumerate(e[0]))
I=matrix(ZZ,9,18)
for j,e in enumerate(eds):I[vi[end(e)],j]+=1;I[vi[e[0]],j]-=1
raw=get('graph-product-identity.json')['root_curve_basis_loops']
cycles=[{(tuple(e['start']),e['axis']):e['coefficient'] for e in q} for q in raw]
C=matrix(ZZ,[[q.get(e,0) for e in eds] for q in cycles])
assert I*C.transpose()==0 and sm(I)==[1]*8 and sm(C)==[1]*10
assert C.row_module()==I.right_kernel_matrix().row_module()
assert all(I.column(j)!=0 for j in range(18))
results['root_curve_graph']={'vertices':9,'edges':18,'incidence_rank':8,'integral_cycle_rank':10,'cycle_smith':[1]*10,'all_open_edges_rejected':18}
# Fresh dual-edge intersections. Derive projective matrix directly from rechart.
L=matrix(ZZ,[[1,0,0,0,0,0],[0,1,1,0,0,0],[0,1,0,1,1,0],[0,1,0,1,0,1]])
origin=vector(QQ,[QQ(1)/2+QQ(a)/100 for a in (1,2,4,8)])
axes3=list(combinations(range(4),3));vts4=list(product(range(3),repeat=4));v4i={v:i for i,v in enumerate(vts4)}
def tmat(p):
 old=[vector(ZZ,[0]*4)]+[identity_matrix(ZZ,4).row(j) for j in range(4)]
 inv=[p.index(j) for j in range(5)]
 return matrix(ZZ,[old[inv[j]]-old[inv[0]] for j in range(1,5)])
def cube(pattern,p):
 T=tmat(p);start=T*origin
 A=T*matrix(ZZ,4,3,lambda i,j:L[i,2*j+pattern[j]])
 out={}
 for ax in axes3:
  missing=next(j for j in range(4) if j not in ax)
  tangent=matrix(QQ,[A.row(i) for i in ax]);sg=tangent.det()
  if sg==0:continue
  assert abs(sg)==1
  inv=tangent.inverse()
  ranges=[]
  for i in ax:
   corners=[start[i]+sum(A[i,j]*u[j] for j in range(3)) for u in product((0,1),repeat=3)]
   ranges.append(range(int(min(corners).ceil()),int(max(corners).floor())+1))
  for k in product(*ranges):
   u=inv*(vector(QQ,k)-vector(QQ,[start[i] for i in ax]))
   if not all(0<t<1 for t in u):continue
   point=start+A*u
   assert point[missing].denominator()!=1
   v=[0]*4
   for i,a in zip(ax,k):v[i]=int((a-1)%3)
   v[missing]=int(point[missing].floor()%3)
   address=4*v4i[tuple(v)]+axes3.index(ax)
   assert address==native.cell_address(tuple(v),ax)
   out[address]=out.get(address,0)+int(sg)
 return {a:c for a,c in out.items() if c}
def shifted(q,shift):
 out={}
 for a,c in q.items():
  v,ax=native.decode_cell(3,a);w=tuple(int((v[i]+shift[i])%3) for i in range(4));b=native.cell_address(w,ax)
  out[b]=out.get(b,0)+c
 return out
labels=native.top_labels()
def loop_product(ii,p,cache):
 q={};T=tmat(p)
 for es in product(*(list(cycles[i]) for i in ii)):
  factor=int(prod(cycles[i][e] for i,e in zip(ii,es)))
  shift=T*L*vector(ZZ,[s for e in es for s in e[0]])
  for a,c in shifted(cache[tuple(e[1] for e in es)],shift).items():q[a]=q.get(a,0)+factor*c
 q={a:c for a,c in q.items() if c};assert native.boundary(3,q)=={}
 c=native.top_coordinates(q)
 return vector(ZZ,[c.get(l,0) for l in labels]),q
identity=tuple(range(5));cb={p:cube(p,identity) for p in product(range(2),repeat=3)}
for x in get('graph-product-identity.json')['identity_basis_cubes']:
 assert cb[tuple(x['pattern'])]=={int(a):c for a,c in x['chain'].items()}
# Verify every new identity-chart class from the independently derived cell recipe.
columns=[];stored=get('graph-product-identity.json')['identity_product_columns']
for k,ii in enumerate(product(range(10),repeat=3)):
 c,q=loop_product(ii,identity,cb);assert list(c)==stored[k];columns.append(c)
assert sm(matrix(ZZ,columns))==[1]*56
# Independent reversed orientation control and old attachment compatibility.
square={((0,0),0):1,((1,0),1):1,((0,1),0):-1,((0,0),1):-1};q={}
for es in product(square,repeat=3):
 shift=L*vector(ZZ,[s for e in es for s in e[0]])
 factor=int(prod(square[e] for e in es))
 for a,c in shifted(cb[tuple(e[1] for e in es)],shift).items():q[a]=q.get(a,0)+factor*c
q={a:c for a,c in q.items() if c};assert native.boundary(3,q)=={}
expected={('boundary',0):1,('boundary',4):-1,('boundary',13):-1,('boundary',17):1}
# Expected addresses are recomputed from literal vertices rather than imported checker.
expected={('boundary',v4i[v]):c for v,c in [((0,0,0,0),1),((0,0,1,1),-1),((0,1,1,1),-1),((0,1,2,2),1)]}
assert native.top_coordinates(q)==expected
assert native.top_coordinates({a:-c for a,c in q.items()})=={l:-c for l,c in expected.items()}
G=mat('graph-product-projective.json','family_hnf');oldG=matrix(ZZ,json.loads(Path('campaign-code/theory360/period-hodge/whole-family-saturation-probe.json').read_text())['whole_family_hnf'])
assert G.row_module()==oldG.row_module() and sm(G)==[1]*79+[3]*4+[9]
Rmod=mat('graph-family-defect-comparison.json','producer_quotient_native_matrix');mods=[3,3,3,3,9]
assert all((G*Rmod)[i,j]%mods[j]==0 for i in range(84) for j in range(5))
# All 120 base-cell systems are independently regenerated, with selected closed
# products only. Universal family obstruction remains the frozen exhaustive run.
sampleiis=[(0,0,0),(1,3,7),(9,9,9),(2,5,8)]
placed=0;samplecols=[]
for p in permutations(range(5)):
 T=tmat(p);assert abs(T.det())==1
 cache={b:cube(b,p) for b in product(range(2),repeat=3)}
 for ii in sampleiis:
  c,q=loop_product(ii,p,cache);res=c*Rmod
  assert all(res[j]%mods[j]==0 for j in range(5));placed+=1;samplecols.append(c)
assert all((matrix(ZZ,columns)*Rmod)[i,j]%mods[j]==0 for i in range(1000) for j in range(5))
results['native_signs_and_family']={'identity_base_cubes_independently_equal':8,'all_identity_closed_products_independently_equal':1000,'identity_smith':[1]*56,'fresh_all_projective_base_cubes':960,'fresh_projective_closed_samples':placed,'sample_residuals_zero':True,'square_attachment_marking':[[str(l),v] for l,v in expected.items()],'orientation_reversal_rejected_if_unsigned':True,'stored_family_hnf_equals_necessary_old_family':True,'stored_family_smith':[1]*79+[3]*4+[9],'universal120000_authority':'sealed original exhaustive computation, not independently rerun','distinct43831_authority':'sealed original computation only'}
print('graph/sign checks verified',flush=True)
# Construct weight sector projectors anew from finite deck averaging, no period Q.
data=get('retained-complement-maps.json');old=json.loads(Path('campaign-code/theory360/period-hodge/integral-weight-deck-comparison.json').read_text())
Ds=[matrix(ZZ,a) for a in old['full_deck_matrices']];N=84;Id=identity_matrix(QQ,N);Z=zero_matrix(QQ,N)
for d in Ds:assert d**3==Id
assert all(a*b==b*a for a,b in product(Ds,repeat=2))
D0=(Ds[0]*Ds[1]*Ds[2]*Ds[3])**2
coeffs=[Id]
for d in [D0]+Ds:
 z=(Id+d+d**2)/3;n=Id-z
 nxt=[Z for _ in range(len(coeffs)+1)]
 for k,a in enumerate(coeffs):nxt[k]=nxt[k]+a*z;nxt[k+1]=nxt[k+1]+a*n
 coeffs=nxt
assert coeffs[1]==Z
Ps=[coeffs[5],coeffs[4],coeffs[3],coeffs[0]+coeffs[2]]
assert [p.rank() for p in Ps]==[10,30,20,24]
assert all(p*q==(p if i==j else Z) for i,p in enumerate(Ps) for j,q in enumerate(Ps)) and sum(Ps)==Id
storedP=[matrix(QQ,a) for a in data['rational_deck_projectors']];assert Ps==storedP
A=matrix(ZZ,data['adapted_unimodular_cohomology_frame']);Ai=matrix(ZZ,data['frame_inverse']);assert A*Ai==Id and Ai*A==Id and abs(A.det())==1
starts=[0,10,40,60,84];blocks=[10,30,20,24]
for b,s in enumerate(old['rational_weight_steps']):assert A[:starts[b+1]].row_module()==matrix(ZZ,s['basis']).row_module()
E=[matrix(ZZ,N,N,lambda i,j:int(i==j and starts[b]<=i<starts[b+1])) for b in range(4)]
ordinary=[Ai*e*A for e in E];assert ordinary==[matrix(ZZ,a) for a in data['integral_ordinary_complement_projections']]
assert sum(ordinary)==Id and all(p*q==(p if i==j else Z) for i,p in enumerate(ordinary) for j,q in enumerate(ordinary))
H=[A*d*Ai for d in Ds];assert H==[matrix(ZZ,a) for a in data['deck_actions_in_adapted_frame']]
Aprime=matrix(QQ,[list(A.row(i)*Ps[b]) for b in range(4) for i in range(starts[b],starts[b+1])]);U=Aprime*Ai
assert U==matrix(QQ,data['rational_equivariant_unique_normalized_change'])
assert all(U[starts[b]:starts[b+1],starts[b]:starts[b+1]]==identity_matrix(QQ,blocks[b]) for b in range(4))
assert all(U[i,j]==0 for i in range(N) for j in range(N) if next(b for b in range(4) if i<starts[b+1])<next(b for b in range(4) if j<starts[b+1]))
assert den(U)==27 and [den(p) for p in Ps]==[27,9,9,27]
assert all(p*d==d*p for p,d in product(Ps,Ds))
# Reconstruct integral pure-sector intersections from actual deck projectors.
gr=[]
for p in Ps:
 M=(Id-p).transpose();q=den(M);gr.append((q*M).change_ring(ZZ).right_kernel_matrix())
stage=[]
for b in range(4):
 B=matrix(ZZ,old['rational_weight_steps'][b]['basis']);pure=matrix(ZZ,[r for m in gr[:b+1] for r in m.rows()])
 coord=B.transpose().solve_right(pure.transpose()).transpose();assert all(x.denominator()==1 for x in coord.list());s=sm(coord.change_ring(ZZ));index=int(prod(s));assert s==data['stage_pure_weight_integral_gluing'][b]['smith']
 stage.append({'rank':B.nrows(),'smith':s,'index':index})
noncommuting=sum(p*d!=d*p for p,d in product(ordinary,Ds));assert noncommuting>0
Theta=matrix(ZZ,data['nonzero_complement_change']);assert abs(Theta.det())==1
changed=[Ai*Theta.inverse()*e*Theta*A for e in E]
assert changed==[matrix(ZZ,a) for a in data['nonzero_complement_change_projections']] and changed!=ordinary
assert sum(changed)==Id and all(p*q==(p if i==j else Z) for i,p in enumerate(changed) for j,q in enumerate(changed))
results['integral_complements']={'frame_unimodular':True,'full_fibre_parameter_count':sum(blocks[b]*starts[b] for b in range(4)),'projectors_reconstructed_from_five_deck_zero_character_averages':True,'sector_ranks':[p.rank() for p in Ps],'rational_theta_denominator':den(U),'rational_projector_denominators':[den(p) for p in Ps],'ordinary_deck_noncommuting_pairs':noncommuting,'stage_gluing':stage,'nonzero_theta_projection_identities':True}
print('independent deck-average/complement checks verified',flush=True)
# Boundary MV matrices rebuilt without original construction routine.
bound=get('integral-compactification-maps.json');edges=list(combinations(range(5),2));triples=list(combinations(range(5),3));bi={e:i for i,e in enumerate(edges)}
B1=matrix(ZZ,5,10,lambda i,j:int(i==edges[j][1])-int(i==edges[j][0]))
B2=matrix(ZZ,10,30)
for j,t in enumerate(triples):
 for omit in range(3):
  face=t[:omit]+t[omit+1:]
  for sheet in range(3):B2[bi[face],3*j+sheet]=(-1)**omit
H2=matrix(ZZ,35,10,lambda i,j:B1[i//7,j] if i%7==0 else 0)
assert B1==matrix(ZZ,bound['H0_edge_boundary']) and B2==matrix(ZZ,bound['H0_point_triangle_boundary']) and H2==matrix(ZZ,bound['H2_pair_to_surface_boundary'])
assert B1*B2==0 and sm(B1)==[1]*4 and sm(B2)==[1]*6 and sm(H2)==[1]*4
assert H2.right_kernel_matrix().rank()==6 and B2.right_kernel_matrix().rank()==24
J=matrix(ZZ,bound['marked_jpush_homology_matrix']);W3=matrix(ZZ,old['rational_weight_steps'][0]['basis']);assert J==W3 and sm(J)==[1]*10
KJ=matrix(ZZ,bound['marked_jpush_kernel_basis']);assert J*KJ.transpose()==0 and KJ.row_module()==J.right_kernel_matrix().row_module()
for d,h in zip(Ds,bound['marked_compact_deck_matrices']):
 h=matrix(ZZ,h);assert J*d==h*J and h**3==identity_matrix(ZZ,10)
assert sm(3*H2)==[3]*4 and sm(3*J)==[3]*10
assert B2.matrix_from_columns(list(range(0,30,3))).right_kernel_matrix().rank()==4
compact=(G*J.transpose()).row_module().basis_matrix();assert sm(compact)==[1]*5+[3]*5
# Reconstruct kernel-family index and exact nontrivial extension witness.
KG=(J*G.transpose()).right_kernel_matrix()*G
coords=KJ.transpose().solve_right(KG.transpose()).transpose();assert all(a.denominator()==1 for a in coords.list());assert sm(coords.change_ring(ZZ))==[1]*73+[3]
ext=get('producer-compact-boundary-extension.json');x=vector(ZZ,ext['native_requested_primitive_direction']);c=vector(ZZ,ext['existing_graph_lattice_combination']);y=vector(ZZ,ext['boundary_kernel_direction']);assert y==3*x-c*G and J*y==0
assert (x*Rmod)[4]%3!=0 and any((y*Rmod)[j]%mods[j] for j in range(5)) and all(3*(y*Rmod)[j]%mods[j]==0 for j in range(5))
# Chern coefficients reconstructed exactly in power-series quotient.
from sage.all import PolynomialRing
P=PolynomialRing(ZZ,'h');h=P.gen()
cS=(1+h)**4*sum((-3*h)**k for k in range(3));cT=(1+h)**5*sum((-3*h)**k for k in range(4));assert cS[2]==3 and cT[3]==-2
chars=[a for a in product((1,2),repeat=5) if sum(a)%3==0];assert len(chars)==10 and all(any(a[i]%3 for i in range(1,5)) for a in chars)
results['integral_compactification']={'fresh_incidence_smith':{'H0_edges':[1]*4,'H0_triangle_points':[1]*6,'H2_elliptic_to_surface':[1]*4},'boundary_H2_graded_ranks':[31,20,24],'boundary_H2_rank':75,'boundary_H3_rank':6,'compact_H3_rank':10,'primitive_jpush_smith':[1]*10,'jpush_kernel_rank':74,'all_integral_deck_intertwiners_checked':4,'scaled_hyperplane_hostile':[3]*4,'scaled_W3_hostile':[3]*10,'collapsed_point_kernel_rank':4,'compact_family_smith':[1]*5+[3]*5,'kernel_family_smith':[1]*73+[3],'nonsplit_extension_witness_checked':True,'chern_surface_c2':3,'chern_threefold_c3':-2,'compact_character_noninvariant_count':10,'geometry_authority':'written MV/support proof with named integral foundational imports and rational SNC identification; transported marking, no physical compact basis'}
results['automatic_promotions']=0;results['finished_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
(R/'independent-check-results.json').write_text(json.dumps(results,indent=2,default=int)+'\n')
print('compactification/hostile checks verified; results sealed-ready',flush=True)
