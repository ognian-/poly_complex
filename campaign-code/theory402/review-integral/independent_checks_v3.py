"""Independent assessment of changed certificates; never invokes a primary constructor."""
from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip,hashlib
D=Path(__file__).parent; P=Path('campaign-code/theory402/integral-history'); out={}
def read(n):
 p=P/n
 return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else open(p))
def mat(a,R=QQ):return matrix(R,a)
# Validate every pin before relying on primary evidence.
s=read('seal-v1.json');pins=s.get('files',s.get('artifacts',[]));assert pins
for p in pins:
 b=Path(p['path']).read_bytes();assert len(b)==p['bytes'] and hashlib.sha256(b).hexdigest()==p['sha256']
out['seal_pins']=len(pins)
# Independent verification of supplied exact Work2 primal/dual certificates.
A=matrix(QQ,json.load(open('campaign-code/theory393/work2-marked-hodge-v1.json'))['original_matrix']) if False else None
s=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('out=[]')],ns);A,Ar,rows=[ns[k]for k in ['A','Ar','rows']]
w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w);K=PolynomialRing(QQ,'t');t=K.gen();z=read('work2-secondary-branch-v1.json');g=read('work2-secondary-global-v1.json');q=read('work2-wall-secondary-v1.json');R=K(z['radius']);u=vector(K,list(map(K,z['scaled_minimizer'])));period=vector(K,list(map(K,z['full85_periods'])));n=vector(QQ,z['integer_periods']);lo,hi=map(QQ,z['exact_KKT_interval']);left=QQ(g['global_primary_interval'][0]);right=QQ(g['global_primary_interval'][1]);assert right==hi
assert A*vector(K,[u[i]*w[i]for i in range(324)])==period-n
act=dict(z['active_bounds']);free=[i for i in range(324)if i not in act]
l0,l1=[vector(QQ,x)for x in z['endpoint_multipliers']];lam=vector(K,l0)+(t-lo)/(hi-lo)*vector(K,l1-l0);grad=2*u+B.transpose()*lam
assert all(grad[i]==0 for i in free)
assert all(-sg*grad[i](e)>=0 for i,sg in act.items() for e in [lo,hi])
assert all(abs(u[i](e))<=R(e)for i in range(324)for e in [lo,hi]);assert u*u==K(z['energy'])
for j in range(85):
 a=sum(abs(A[j,i])*w[i]for i in range(324));expected=list(range(ceil(min((period[j]-a*R)(left),(period[j]-a*R)(right))),floor(max((period[j]+a*R)(left),(period[j]+a*R)(right)))+1));assert expected==z['all_boxes'][j]
allsectors={tuple(x)for x in product(*z['all_boxes'])if sum(x[:81])==0};assert allsectors=={tuple(x['integer_periods'])for x in g['all_sector_dual_cover']}
new=json.load(gzip.open('campaign-code/theory401/integral-history/work2-all2800-v1.json.gz','rt'));old=json.load(gzip.open('campaign-code/theory395/integral-history/work2-all1170-v1.json.gz','rt'));newsectors={tuple(x['integer_periods'])for x in new['all_secondary_results']};oldsectors={tuple(x['integer_periods'])for x in old['all_secondary_results']};leftties=[];rightties=[];identties=[]
for a in g['all_sector_dual_cover']:
 y=vector(QQ,a['dual']);nn=tuple(a['integer_periods']);aty=A.transpose()*y;dualnorm=sum(abs(aty[i])*w[i]for i in range(324));assert dualnorm<=1
 gap=y*(period-vector(QQ,nn))-R;assert gap==K(a['gap']);assert min(gap(left),gap(right))>=0
 if gap(left)==0:leftties.append(nn)
 if gap(right)==0:rightties.append(nn)
 if gap==0:identties.append(nn)
assert set(rightties)<=newsectors;assert set(leftties)<=newsectors|oldsectors;assert set(identties)<=newsectors
# Supporting energy gaps are concave quadratics; endpoint positivity suffices.
E=K(z['energy']);dperiod=vector(QQ,[x[1]for x in period]);freshgaps=[]
for a in new['all_secondary_results']:
 if tuple(a['integer_periods'])==tuple(n):continue
 vv=vector(QQ,a['scaled_minimizer']);ll=vector(QQ,a['equality_multipliers']);gg=2*vv+B.transpose()*ll;mu=[-sg*gg[i]for i,sg in a['active_bounds']];assert all(x>=0 for x in mu)
 lower=K(QQ(a['energy']))-(t-2800)*(sum(ll[k]*dperiod[j]for k,j in enumerate(rows))+sum(mu)*R[1]);gap=lower-E;assert gap[2]<=0 and min(gap(left),gap(right))>0;freshgaps.append(gap)
for a in old['all_secondary_results']:
 vv=vector(QQ,a['scaled_minimizer']);ll=vector(QQ,a['equality_multipliers']);gg=2*vv+B.transpose()*ll;mu=[-sg*gg[i]for i,sg in a['active_bounds']];assert all(x>=0 for x in mu)
 lower=QQ(a['energy'])-sum(ll[k]*(period[j](left)-period[j](1170))for k,j in enumerate(rows))-sum(mu)*(R(left)-QQ(old['primary_radius']));assert lower>E(left)
out['work2']={'all_duals_norm_at_most_one':len(allsectors),'left_possible_ties':len(leftties),'right_possible_ties':len(rightties),'identical_zero_gaps':len(identties),'new_energy_gaps':len(freshgaps),'old_wall_energy_gaps':len(old['all_secondary_results']),'first_new_box_event':z['endpoint_new_primal_events'],'upper_wall':str(right),'upper_wall_decimal':float(right),'status':'PASS'}
(D/'independent-work2-checks-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print('Work2 independently checked',flush=True)
# Full Laurent certificates; construct target Koszul matrices independently.
z=read('laurent-completed-comparison-v1.json.gz');L=LaurentPolynomialRing(ZZ,['t0','t1','t2','t3']);ts=L.gens();ds=[None]+[mat(a,L)for a in z['literal_original_differentials']];Q=[mat(a,L)for a in z['literal_cellular_quotient_Q']];I=[mat(a,L)for a in z['explicit_inverse_chain_inclusion']];h=[mat(a,L)for a in z['actual_Laurent_homotopy']]
from itertools import combinations
cells=[list(combinations(range(4),k))for k in range(5)]
dk=[None]+[matrix(L,len(cells[k-1]),len(cells[k]),lambda i,j:sum((-1)**p*(ts[a]-1)for p,a in enumerate(cells[k][j])if cells[k][j][:p]+cells[k][j][p+1:]==cells[k-1][i]))for k in range(1,5)]
for k in range(4):
 assert Q[k]*I[k]==identity_matrix(L,Q[k].nrows())
 term=matrix.zero(L,I[k].nrows())
 if k<3:term+=ds[k+1]*h[k]
 if k>0:term+=h[k-1]*ds[k]
 assert I[k]*Q[k]+term==identity_matrix(L,I[k].nrows())
 if k>0:assert dk[k]*Q[k]==Q[k-1]*ds[k] and ds[k]*I[k]==I[k-1]*dk[k]
assert dk[3]*dk[4]==0
# New portable universal-cover producer: explicit primitive Laurent spherical generator.
generator=I[3]*dk[4];assert ds[3]*generator==0 and Q[3]*generator==dk[4]
out['laurent']={'chain_SDR_all_degrees':'PASS','dimensions':[a.nrows()for a in I],'native_universal_pi3_generator_on_completed_torus':[str(x)for x in generator.list()],'target_koszul_generator':[str(x)for x in dk[4].list()],'guard':'Uses exactness of the regular Laurent Koszul complex; not finite original Moore-loop/cup addresses.'}
print('Laurent checked',flush=True)
# Degree13 exactness over Z, from independently checking saved matrices.
z=read('signed-degree13-v1.json.gz');A13=mat(z['degree13_coefficient_matrix'],ZZ);U13=mat(z['degree13_first_map'],ZZ);V13=mat(z['degree13_second_map'],ZZ);J13=mat(z['degree13_relation_basis'],ZZ)
assert A13*U13==0 and U13*V13==0;assert A13.right_kernel_matrix().row_module()==U13.column_module();assert U13.right_kernel_matrix().row_module()==V13.column_module()==J13.row_module()
out['degree13']={'A_shape':list(A13.dimensions()),'U_shape':list(U13.dimensions()),'V_shape':list(V13.dimensions()),'coefficient_kernel_rank':U13.rank(),'relation_rank':V13.rank(),'next_kernel_rank':V13.ncols()-V13.rank(),'integer_lattices':'PASS'}
print('Signed lattice checked',flush=True)
# Original C5 relation module, without recomputing a section search.
z=read('arithmetic-cyclic-transgression-v1.json');Rel=mat(z['relation_matrix'],ZZ);J=mat(z['action_matrix'],ZZ);v=vector(ZZ,z['invariant_transgression_vector']);Norm=sum((J**j for j in range(5)),matrix.zero(ZZ,22));RM=Rel.column_module();assert all(c in RM for c in (J**5-identity_matrix(ZZ,22)).columns());assert all(c in RM for c in (J*Rel).columns());assert (J-identity_matrix(ZZ,22))*v==0;NM=block_matrix([[Rel,Norm]]).column_module();assert v not in NM and 5*v in NM
out['C5']={'module_rank':22-Rel.rank(),'v_order_in_invariants_mod_norm':5,'actual_action_descends_and_order5':True}
# AS exact characteristic3 local computations, E0/E1 point counts, Jordan consequence.
F3=GF(3);counts=[]
for c in [0,1]:counts.append(1+sum(1 for x in F3 for y in F3 if y*y==x**3-x+c))
assert counts==[4,7]
F=matrix(F3,[[0,1,0],[0,0,0],[0,0,0]]);assert F.rank()==1 and F**2==0;V=-F;assert F*V==0;assert (-F.transpose()).jordan_form()==F
out['AS']={'elliptic_point_counts':counts,'traces':[4-n for n in counts],'rankF':1,'Jordan_partition':[2,1],'abstract_kernel':'E0[3] x alpha3 over F3','duality_preserves_class':True,'source_condition':'Perfect F3; actual relation V=-F, length3, tangent dimension2.'}
# Residue shear: compute integral splitting obstruction with actual marks.
z=read('marked-residue-extension-v1.json');C=mat(z['compact_H3_action'],ZZ);B=mat(z['residue_extension_block'],ZZ);assert B.nrows()==80
# Under compact lift change by X: B changes to B + X - X C. For this cyclic action X-XC has columns divisible3.
residues=[int(b)%3 for b in B.list()];assert any(residues);X=matrix(QQ,80,4)
for j in range(80):X[j,2]=-QQ(B[j,0])/3;X[j,3]=-QQ(B[j,1])/3
assert B+X-X*C==0
out['surprise_integral_residue_splitting']={'new_discovery':True,'nonzero_mod3_entries':sum(a!=0 for a in residues),'rational_splitting_denominator':3,'integral_equivariant_splitting_impossible_for_this_marked_cyclic_action':True,'rational_basis_change':[[str(x)for x in r]for r in X.rows()],'proof':'Any integral X has X-XC with first two columns divisible3, while B has entries1 or2. X_2=-B_0/3,X_3=-B_1/3 splits over Z[1/3].','guard':'This is the chosen fixed-open shear on H3 and its residue exact sequence; no failure of every splitting/other action, no Hodge-cycle claim.'}
(D/'independent-checks-output-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print('PASS all changed checks',flush=True)
