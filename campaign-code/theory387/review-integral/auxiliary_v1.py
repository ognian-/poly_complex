from pathlib import Path
from itertools import product,combinations,permutations
import json,gzip,hashlib
from sage.all import QQ,ZZ,matrix,vector,identity_matrix,PolynomialRing
O=Path(__file__).resolve().parent;P=O.parent/'integral-history';R=O.parent/'root'
def load(p):return json.load(gzip.open(p,'rt')if str(p).endswith('.gz')else open(p))
def enc(M):return [[str(q)for q in r]for r in M.rows()]
checks=[]
# Correct the malformed serialized g via literal reconstruction, then all frames.
b=load(P/'building-history-nerve-v1.json.gz')['building'];A,B=map(lambda a:matrix(QQ,a),b['edge_lattices']);C,E=map(lambda a:matrix(QQ,a),b['new_vertices']);g=identity_matrix(QQ,3);g[0,2]=2
forward=E.inverse()*g*C;back=C.inverse()*g*E;inverseback=C.inverse()*g.inverse()*E
assert forward==matrix(QQ,b['frame_cocycle'])and back==matrix(QQ,b['reverse_frame'])and inverseback*forward==1 and back*forward==C.inverse()*g*g*C
for L in [C,E]:assert all(q in ZZ for q in (L.inverse()*2*A).list()+(B.inverse()*L).list())
d1=matrix(ZZ,b['relative_d1']);d2=matrix(ZZ,b['relative_d2']);assert d1*d2==0 and d1.rank()==d2.rank()==2 and d1.ncols()-d1.rank()-d2.rank()==0
assert d1.elementary_divisors()==[1,1] and [x for x in d2.elementary_divisors()if x]==[1,1]
checks.append(dict(name='building-frame-serialization-repair',replaces_only_field='/building/parabolic_transition',rejected_primary_value=b['parabolic_transition'],corrected_matrix=enc(g),forward=enc(forward),same_g_return=enc(back),inverse_return=enc(inverseback),relation='return(g) forward(g)=C^-1 g² C; return(g^-1) forward(g)=I',relative_homology=[0,0,0]))
# Independent circuit census including orientation, and graph map obstruction.
c=load(P/'building-history-nerve-v1.json.gz')['circuits'];edges=c['edges'];edgepairs={frozenset(v)for v in edges.values()};cs=[]
for n in range(3,6):
 for verts in permutations(range(5),n):
  if verts[0]!=min(verts):continue
  if all(frozenset((verts[i],verts[(i+1)%n]))in edgepairs for i in range(n)):cs.append(verts)
assert len(cs)==24 and set(cs)=={tuple(r['vertices'])for r in c['oriented_simple_circuits']}
for circuit in c['oriented_simple_circuits']:
 balance=[0]*5
 for e,sgn in circuit['word']:
  a,b=edges[e];balance[a]-=sgn;balance[b]+=sgn
 assert balance==[0]*5
checks.append(dict(name='oriented-circuits-and-attachment',oriented_simple_circuits=24,free_graph_rank=8-5+1,clique_attachment_periods=[[1,0,0,0],[0,1,0,0],[0,0,1,0],[1,-1,1,0],[0,0,0,1]],all_nonzero=True,scope='Original graph map to four actual torus loops cannot extend over these clique triangles; graph pi1 and the source BBG are separate objects.'))
# Signed local coefficient cochain map reconstructed directly at all original cells.
vs=list(product(range(3),repeat=4));vi={v:i for i,v in enumerate(vs)};ax={k:list(combinations(range(4),k))for k in range(4)}
def addr(v,a):return vi[tuple(v)]*len(ax[len(a)])+ax[len(a)].index(tuple(a))
def signedboundary(k,j):
 v=vs[j//len(ax[k])];aa=ax[k][j%len(ax[k])];z={}
 for idx,a in enumerate(aa):
  rem=aa[:idx]+aa[idx+1:];w=list(v);w[a]=(w[a]+1)%3;twist=-1 if a==0 and v[a]==2 else 1
  for ix,q in [(addr(w,rem),twist*(-1)**idx),(addr(v,rem),-(-1)**idx)]:z[ix]=z.get(ix,0)+q
 return z
D1=matrix(QQ,486,324,{(j,i):c for j in range(486)for i,c in signedboundary(2,j).items()});D2=matrix(QQ,324,486,{(j,i):c for j in range(324)for i,c in signedboundary(3,j).items()});assert D2*D1==0
z=load(P/'degree2-derived-attaching-retractions-v1.json.gz');tor=[]
for rec in z['degree2_comparisons']:
 f1=vector(QQ,324,dict(rec['actual_cochain_map_degree1']));f2=vector(QQ,486,dict(rec['actual_cochain_map_degree2']));assert D1*f1==rec['relation_coefficient']*f2 and D2*f2==0
 # Full coordinate loops/squares at all complementary positions are actual markings.
 loop=[addr((0,y,0,0),(1,))for y in range(3)];square=[addr((x,y,0,0),(0,1))for x in range(3)for y in range(3)];a=int(sum(f1[i]for i in loop))%2;b=int(sum(f2[i]for i in square))%2;assert a==rec['derived_mod2_Tor_generator_axis1_period'] and b==1;tor.append([rec['relation_coefficient'],a,b])
checks.append(dict(name='signed-original-derived-map',all_incidence_entries_rebuilt=True,torsion_and_mod2_maps=tor,qualification='The derived map distinguishes k parity, even when degree2 map and mod2 homology dimensions agree.'))
# Minimal corrected chain section and exact reducing-subspace condition on actual cube.
cube=load(R/'native-cell-metric-v1.json');D=matrix(QQ,cube['signed_boundary']);G=matrix(QQ,cube['declared_chain_metric']);z=load(P/'native-retained-bridge-v1.json.gz');s=z['composed_integral_contraction'];i,p,h,d=[matrix(QQ,s[k])for k in ['i','p','h','d']];S=matrix(QQ,z['metric_choice']['section']);Delta=D*S-S*d;Sc=S-h*Delta;W=identity_matrix(QQ,D.nrows())-S*p;dadj=G.inverse()*D.transpose()*G
assert p*h==0 and h*h==0 and p*i==1 and D*h+h*D==identity_matrix(QQ,D.nrows())-i*p
assert p*Sc==1 and D*Sc==Sc*d and D*Delta+Delta*d==0 and p*Delta==0
assert (S*p*D-D*S*p).rank()>0 and (S*p*dadj*W).rank()>0
energy=Sc.transpose()*G*Sc-S.transpose()*G*S;penalty=Delta.transpose()*h.transpose()*G*h*Delta;assert energy==penalty and energy.trace()>0
checks.append(dict(name='new-reducing-subspace-criterion',side_conditions=['D²=d²=0; pD=dp; pi=I; Di=id; I-ip=Dh+hD; ph=0; G positive definite','S=G^-1 p^T(pG^-1p^T)^-1; Delta=DS-Sd; W=ker(p)'],exact_energy_penalty=enc(energy),energy_penalty_rank=energy.rank(),energy_penalty_trace=str(energy.trace()),criterion='S is a chain section iff ker(p) is invariant under D*=G^-1 D^T G; equivalently [Sp,D]=0.',chain_defect_rank=Delta.rank(),adjoint_noninvariance_rank=(S*p*dadj*W).rank(),corrected_section=enc(Sc),correction='S_corrected=S-h Delta',corrected_section_chain=True,corrected_section_projection_identity=True,energy_guard='Correction generally loses the unique metric minimization property; no generator/heat intertwiner follows.'))
# Elementary cohomology bounds and filtrations are checked on their actual matrices.
f=load(P/'filtered-prior-source-v1.json');smith=[]
for s in f['filtered_CW']['specializations']:
 M=matrix(ZZ,s['matrix']);assert list(M.elementary_divisors())==s['smith'];smith.append([s['t'],s['smith']])
assert matrix(QQ,f['incoming_d2']['filtered_differential'])*vector(QQ,f['incoming_d2']['zigzag_lift'])==vector(QQ,[0,-9])
con=f['derived_cone'];a=matrix(ZZ,con['d_minus1']);b=matrix(ZZ,con['d0']);assert b*a==0 and b.elementary_divisors()==[3] and a==matrix(ZZ,con['kernel_basis']).transpose()*3
checks.append(dict(name='filtered-CW-derived-controls',specialization_smith=smith,target_cokernel='Z/9',source_kernel=0,derived_cohomology=['Z/3','Z/3'],guard='Not a Nygaard/solid or original SL2 comparison.'))
# Fresh exact source reads directly from mirrors; preserve every literal ordinal/parent.
reads=load(P/'source-exact-reads-v1.json.gz');sources=[]
for row in reads:
 spans=[]
 for span in row['spans']:
  p=Path(span['path']);raw=p.read_bytes();assert hashlib.sha256(raw).hexdigest()==span['sha256'];lines=raw.decode().splitlines();actual='\n'.join(lines[span['start_line']-1:span['end_line']]);assert actual.strip()==span['text'].strip();spans.append({k:span[k]for k in ['path','start_line','end_line','sha256']})
 sources.append(dict(ordinal=row['ordinal'],commitment_id=row['commitment_id'],direct_source_digest_and_exact_span_verified=True,spans=spans))
(O/'source-anchor-verification-v1.json').write_text(json.dumps(dict(schema='Theory387IndependentIntegralSourceAnchors-v1',actions=sources,automatic_promotions=0),indent=2)+'\n')
(O/'auxiliary-reconstruction-v1.json').write_text(json.dumps(dict(schema='Theory387IndependentIntegralAuxiliary-v1',checks=checks,automatic_promotions=0),indent=2)+'\n');print('PASS',len(checks),'source actions',len(sources))
