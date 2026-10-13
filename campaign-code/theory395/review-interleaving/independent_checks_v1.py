"""Independent receiver-local review; does not execute or edit proposal scripts."""
from pathlib import Path
from collections import defaultdict, Counter
from itertools import product
import json, hashlib, sys
from sage.all import QQ, ZZ, matrix, vector, PolynomialRing

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'campaign-code/theory393/root'))
# This is the previously admitted receiver, not the new repair constructor.
from phase_prefix_inclusions_v1 import stage, ros, lam, mass, base

def pin(p):
    p=ROOT/p if not Path(p).is_absolute() else Path(p)
    b=p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def encode(A):return [[str(x)for x in row]for row in A.rows()]

proposal=json.loads((ROOT/'campaign-code/theory395/continuity-review/intermediate-af-repair-v1.json').read_text())
verts=list(product(ros[0][0],ros[1][0]));loc={v:i for i,v in enumerate(verts)}
# Count the blue and red three-step paths separately, then form their product.
def continuations(color,start,length):
    if length==0:return [(start,())]
    return [(end,(edge,)+tail) for edge,e in enumerate(ros[color][1]) if e[0]==start
            for end,tail in continuations(color,e[1],length-1)]
words={}
C=matrix(ZZ,len(verts))
for start in verts:
    for (a,p),(b,q) in product(continuations(0,start[0],3),continuations(1,start[1],3)):
        end=(a,b);words.setdefault((start,end),[]).append((p,q));C[loc[start],loc[end]]+=1
for value in words.values():value.sort()
assert C*C==6*C
assert lam[0]**3==2 and lam[1]**3==3
components=[]
for phases in product(range(3),repeat=2):
    ids=[i for i,v in enumerate(verts) if (v[0][1],v[1][1])==phases]
    assert ids
    d=len(ids);assert d in (1,2,3,6)
    assert all(C[i,j]==(6//d if j in ids else 0)for i in ids for j in range(35))
    assert len({mass[0][verts[i][0]]*mass[1][verts[i][1]]for i in ids})==1
    components.append(ids)
assert len(components)==9

p0,g0=stage(3);p1,g1=stage(6)
key=lambda p:(p['degree'],p['start'],p['blue'],p['red'])
lookup1={key(p):i for i,p in enumerate(p1)}
independent_partition=[];prefix_unit_checks=0;PF_checks=0;component_rows=[]
assert proposal['actual_next_paths']==len(p1)==11052
assert len(p0)==1842
for rec in proposal['all_nine_actual_components']:
    ids=rec['vertex_indices'];assert ids in components
    d=len(ids);tailcopies=6//d
    oldids=[u for i in ids for u in g0[verts[i]]]
    oldpos={u:k for k,u in enumerate(oldids)}
    assert len(oldids)==rec['intermediate_matrix_size']
    assert all(len(g0[verts[i]])==rec['c']*tailcopies for i in ids)
    recorded={(x['target_vertex'],x['copy']):x['path_indices'] for x in rec['actual_path_copy_indices']}
    assert set(recorded)==set(product(ids,range(tailcopies)))
    for (j,q),image in recorded.items():
        assert len(image)==len(oldids) and len(set(image))==len(image)
        for pos,u in enumerate(oldids):
            p=p0[u];bb,rr=words[p['end'],verts[j]][q]
            expected=((p['degree'][0]+3,p['degree'][1]+3),p['start'],p['blue']+bb,p['red']+rr)
            assert image[pos]==lookup1[expected]
            assert p1[image[pos]]['weight']*6==p['weight'];PF_checks+=1
        independent_partition.extend(image)
    # All literal A3 units: compare the paired tail images, not just diagonals.
    for i in ids:
        for u,v in product(g0[verts[i]],repeat=2):
            actual={(image[oldpos[u]],image[oldpos[v]])for image in recorded.values()}
            direct=set()
            for j in ids:
                for bb,rr in words[verts[i],verts[j]]:
                    def extend(w):
                        p=p0[w]
                        return lookup1[((p['degree'][0]+3,p['degree'][1]+3),p['start'],p['blue']+bb,p['red']+rr)]
                    direct.add((extend(u),extend(v)))
            assert actual==direct;prefix_unit_checks+=1
    component_rows.append(dict(vertex_count=d,old_sizes=[len(g0[verts[i]])for i in ids],
                               B0_size=len(oldids),copy_count=len(recorded),
                               PF_total=str(sum(p0[u]['weight']for u in oldids))))
assert sorted(independent_partition)==list(range(len(p1)))
dA=sum(len(g0[v])**2 for v in verts)
dB=sum(row['B0_size']**2 for row in component_rows)
assert (dA,dB,dB-dA)==(104436,419004,314568)
# Changed stage 6->9, constructed from receiver paths and the separately
# enumerated three-step words. Verify injective path cover using label tuples.
stage9_keys=set();stage9_block_counts=Counter();next_weight_checks=0
for p in p1:
    for j in range(35):
        for bb,rr in words.get((p['end'],verts[j]),[]):
            k=((p['degree'][0]+3,p['degree'][1]+3),p['start'],p['blue']+bb,p['red']+rr)
            assert k not in stage9_keys;stage9_keys.add(k);stage9_block_counts[j]+=1
            # Endpoints stay in their phase block, where PF masses agree.
            assert mass[0][p['end'][0]]*mass[1][p['end'][1]]==mass[0][verts[j][0]]*mass[1][verts[j][1]]
            next_weight_checks+=1
assert len(stage9_keys)==66312
for ids in components:
    assert all(stage9_block_counts[i]==6*len(g1[verts[i]])for i in ids)
assert sum(stage9_block_counts[i]**2 for i in range(35))==36**2*dA
assert sum(sum(len(g1[verts[i]])for i in ids)**2 for ids in components)==36*dB

# A/B interleaving eigenvalue ratios, source/B ratios, monotonicity.
R=PolynomialRing(QQ,'z');z=R.gen()
binary=(26*z-6)/5;ternary=(46*z-6)/5
assert binary/(6*z)==QQ(13)/15-1/(5*z)
assert ternary/(6*z)==QQ(23)/15-1/(5*z)
spectral_rows=[]
prior=QQ(4)
for k in range(30):
    b=binary(ZZ(6)**k);t=ternary(ZZ(6)**k);coarse=ZZ(6)**(k+1)
    assert prior<=b<t;prior=t
    assert QQ(2)/3<=b/coarse<QQ(13)/15
    assert QQ(4)/3<=t/coarse<QQ(23)/15
    # Consecutive B scales place A either at the same weight or six times it.
    assert QQ(1)/9<=b/(6*coarse)<=t/coarse<QQ(23)/15
    spectral_rows.append(dict(k=k,binary=str(b),ternary=str(t),B_fractional=str(coarse)))
assert QQ(4)/6>=QQ(1)/9 and QQ(4)/6<=QQ(23)/15

# Independent six-cycle Fourier parametrization. Under equality, eigenvalues
# are (a,0,b,3a,b,0). Solve the two-variable strictly convex minimization.
P=PolynomialRing(QQ,names=('a','b'));a,b=P.gens()
objective=(a-1)**2+2+2*(b-1)**2+(3*a-1)**2
assert objective==10*(a-QQ(2)/5)**2+2*(b-1)**2+QQ(12)/5
I=matrix.identity(QQ,6)
# Construct circulants from first row, independently of shift-power bases.
def circ(row):return matrix(QQ,6,6,lambda i,j:row[(j-i)%6])
nearest=circ([QQ(3)/5,-QQ(3)/10,QQ(1)/10,QQ(1)/5,QQ(1)/10,-QQ(3)/10])
fixed=circ([1,-QQ(1)/2,0,QQ(1)/2,0,-QQ(1)/2])
S0=matrix(QQ,6,3,lambda i,j:int(i==2*j))
S1=matrix(QQ,6,3,lambda i,j:int(i in (2*j,2*j+1)))
boundary=lambda n:matrix(QQ,n,n,lambda i,j:int(i==(j+1)%n)-int(i==j))
assert boundary(6)*S1==S0*boundary(3)
assert S0.transpose()*nearest*S0==S1.transpose()*nearest*S1
assert S0.transpose()*fixed*S0==S1.transpose()*fixed*S1==matrix.identity(QQ,3)
assert sorted(nearest.eigenvalues())==[0,0,QQ(2)/5,1,1,QQ(6)/5]
assert sorted(fixed.eigenvalues())==[0,0,QQ(1)/2,QQ(3)/2,2,2]
assert sum(v*v for v in (nearest-I).list())==QQ(12)/5
# Derive literal equality constraints on a general symmetric circulant form.
Q=PolynomialRing(QQ,names=('c0','c1','c2','c3'));c0,c1,c2,c3=Q.gens()
general=matrix(Q,6,6,lambda i,j:[c0,c1,c2,c3,c2,c1][(j-i)%6])
defect=S1.transpose()*general*S1-S0.transpose()*general*S0
eqrows=matrix(QQ,[[q.monomial_coefficient(c)for c in Q.gens()]for q in defect.list()]).row_space().basis_matrix()
assert eqrows==matrix(QQ,[[1,0,-2,-2],[0,1,1,1]])
G=matrix.diagonal(QQ,[6,12,12,6]);point=vector(QQ,[QQ(3)/5,-QQ(3)/10,QQ(1)/10,QQ(1)/5]);flat=vector(QQ,[1,0,0,0])
dual=eqrows.transpose().solve_right(-G*(point-flat))
assert list(dual)==[QQ(12)/5,QQ(18)/5]
assert G*(point-flat)+eqrows.transpose()*dual==0
# For objective ||H-I||_F^2/2 these are the reported multipliers; without
# the harmless 1/2 objective normalization they double.
schur_receipt=json.loads((ROOT/'campaign-code/theory395/root/experiments/binary-schur-boundary-v1.json').read_text())
assert schur_receipt['nearest_form']==encode(nearest)
assert schur_receipt['fixed_coarse_unique_form']==encode(fixed)
assert schur_receipt['exact_Lagrange_multipliers']==list(map(str,dual))

out=dict(schema='Theory395InterleavingIndependentReviewChecks-v1',automatic_promotions=0,
 inputs=[pin('campaign-code/theory393/root/phase_prefix_inclusions_v1.py'),pin('campaign-code/theory395/continuity-review/intermediate-af-repair-v1.json'),pin('campaign-code/theory395/root/binary_schur_boundary_v1.py'),pin('campaign-code/theory395/root/experiments/binary-schur-boundary-v1.json')],
 actual_AF=dict(independently_enumerated_phase_components=component_rows,incidence=encode(C),
  A3_dimension=dA,B0_dimension=dB,finite_correction_rank=dB-dA,
  all_literal_A3_matrixunit_restrictions_checked=prefix_unit_checks,
  independently_reconstructed_path_copies=PF_checks,changed_stage_paths=next_weight_checks,
  changed_stage=9,changed_stage_exact_algebra_dimension=sum(stage9_block_counts[i]**2 for i in range(35)),
  structurally_verified_star_homomorphism='Disjoint equal-length copies partition each target block; unit multiplication and star follow for every B matrix unit. Restriction to each A3 matrix unit was explicitly checked.'),
 comparison=dict(spectral_rows=spectral_rows,corrected_kernel='A3',source_A_commutation_assumed=False,
  lower_form_bound='1/9',upper_form_bound='23/15',heat_abscissa='2',
  operator_domain='Dom(S)=Dom(L_A^(log6/log16))',form_domain='Dom(L_A^(log6/(2log16)))',
  infinite_argument='Written projection/domain and normal-UCP proof in review-v1.md; finite experiments alone do not establish the infinite claim.'),
 schur=dict(equalities=encode(eqrows),nearest_form=encode(nearest),fixed_coarse_form=encode(fixed),
  cost='12/5',fourier_feasible_eigenvalues=['a','0','b','3a','b','0'],
  minimized_objective='10(a-2/5)^2+2(b-1)^2+12/5',multipliers_for_half_squared_objective=list(map(str,dual)),
  strict_positive_feasible=False,unital_entrywise_nonnegative_feasible=False,
  tensor_origin_rank=4**4,ambient_origin_dimension=6**4),
 status='PASS-with-written-qualifications',native_service_admission=False,formal_proof=False)
(OUT/'independent-checks-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
print('PASS independent interleaving:',prefix_unit_checks,'literal old units;',PF_checks,'path/state copies;',next_weight_checks,'changed-stage paths; Schur Fourier/KKT exact.',flush=True)
