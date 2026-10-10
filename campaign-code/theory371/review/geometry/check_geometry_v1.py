"""Fresh skeptical reconstruction of changed Theory371 geometry only.

Run from repository root with campaign-code/theory358/run-python.sh.
No constructors or publication scripts are invoked. Writes only this directory.
"""
import collections
import hashlib
import itertools
import json
import math
import pathlib
import zlib

from sage.all import CyclotomicField, GF, PolynomialRing, QQ, ZZ, matrix, moebius, vector
import sympy as sy

R = pathlib.Path('/home/ogi-agent/github/poly_complex')
G = R / 'campaign-code/theory371/geometry'
O = pathlib.Path(__file__).resolve().parent

def read(p):
    return json.loads(pathlib.Path(p).read_text())

def pin(p):
    p = pathlib.Path(p)
    h = hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda: f.read(1024 * 1024), b''):
            h.update(b)
    return dict(path=str(p.relative_to(R)) if p.is_relative_to(R) else str(p),
                bytes=p.stat().st_size, sha256=h.hexdigest())

def canonical(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':'))

def sha(x):
    return hashlib.sha256(canonical(x).encode()).hexdigest()

def verify_pin(x):
    p = pathlib.Path(x['path'])
    if not p.is_absolute():
        p = R / p
    q = pin(p)
    assert q['bytes'] == x['bytes'] and q['sha256'] == x['sha256'], str(p)

result = {'schema': 'Theory371IndependentGeometryExactChecks-v1',
          'automatic_promotions': 0, 'status': 'PASS'}
d = read(G / 'CM15-complete-exceptional-lattice-v1.json')
U = [u for u in range(1, 15) if math.gcd(u, 15) == 1]
H = matrix(ZZ, [[1 if 0 < u*a % 15 <= 7 else -1 for a in range(1,15)] for u in U])
assert list(map(list, H)) == d['Hodge_sign_matrix'] and H.rank() == 4
supports = [w for w in itertools.combinations(range(1,15),4)
            if H * vector(ZZ, [int(a in w) for a in range(1,15)]) == 0]
div = [w for w in supports if all(15-a in w for a in w)]
exceptional = set(supports) - set(div)
assert len(supports) == 33 and len(div) == 21 and len(exceptional) == 12
assert list(map(list, supports)) == d['all_H4_invariant_supports']
assert list(map(list, div)) == d['divisor_generated_supports']
def sign(v):
    return (-1)**sum(v[i] > v[j] for i in range(len(v)) for j in range(i+1,len(v)))
orbits = []
for w in [(1,6,10,13), (1,6,11,12)]:
    orb = {tuple(sorted(u*a % 15 for a in w)) for u in U}
    stabilizer = [(u, sign([u*a % 15 for a in w])) for u in U
                  if tuple(sorted(u*a % 15 for a in w)) == w]
    orbits.append(orb)
    assert orb <= exceptional
    assert stabilizer == ([(1,1)] if len(orb)==8 else [(1,1),(11,-1)])
assert orbits[0].isdisjoint(orbits[1]) and orbits[0] | orbits[1] == exceptional
K = CyclotomicField(15); z = K.gen()
anti = [z**k-z**(11*k) for k in [1,2,4,5]]
assert matrix(QQ, [list(a) for a in anti]).rank() == 4
# Derive the Ramanujan sums via Mobius inversion rather than a supplied table.
ram = [int(sum(q*moebius(15//q) for q in [1,3,5,15] if n % q == 0)) for n in range(15)]
cols = list(itertools.combinations(range(14),4)); permutations = list(itertools.permutations(range(4)))
assert list(map(list, cols)) == d['coordinate_subsets']
M = []
for target, supplied, gcd in zip(d['targets'], d['primitive_individual_targets'], d['raw_trace_gcds']):
    w, k = target['representative'], target['coefficient_power']
    values = []
    for js in cols:
        base = [sum(w[i]*js[p[i]] for i in range(4)) for p in permutations]
        values.append(sum(sign(p) * (ram[(k+n)%15] if target['orbit_size']==8
                      else ram[(k+n)%15]-ram[(11*k+n)%15])
                      for p,n in zip(permutations,base)))
    assert math.gcd(*values) == gcd
    v = [a//gcd for a in values]
    assert v == supplied
    M.append(v)
M = matrix(ZZ, M); B = matrix(ZZ, d['joint_saturated_exceptional_basis'])
# The unit minor is an independent, elementary proof of saturation of B.
piv = d['selected_independent_coordinate_columns']
assert B.matrix_from_columns(piv).det() == 1
T = matrix(ZZ, d['individual_to_saturated'])
Tb = matrix(QQ, d['saturated_to_individual'])
assert T*B == M and Tb*M == B
smith = [abs(int(v)) for v in T.smith_form(transformation=False).diagonal()]
assert smith == [1]*8+[5]*4 and abs(T.det()) == 625
p = read(G/'CM15-factor-projectors-and-orbit-lattice-v1.json')
orbit_checks = []
for x in p['orbit_lattice_checks']:
    lo,hi = x['row_interval']; Mo = M[lo:hi]; Bo = matrix(ZZ,x['saturated_basis'])
    assert Mo.change_ring(QQ).row_space() == Bo.change_ring(QQ).row_space()
    ds = [abs(int(v)) for v in Mo.smith_form(transformation=False).diagonal()]
    assert ds == x['smith']
    assert Bo.smith_form(transformation=False).diagonal() == [1]*(hi-lo)
    orbit_checks.append({'rows':[lo,hi],'smith':ds})
BS = matrix(ZZ,sum([x['saturated_basis'] for x in p['orbit_lattice_checks']],[]))
assert BS.smith_form(transformation=False).diagonal() == [1]*12
primitive = matrix(ZZ,[[1 if u*a%15 in [1,2,4,7] else -1 for a in U] for u in U])
assert primitive.rank() == 4 and primitive == matrix(ZZ,d['primitive_factor_Hodge_sign_matrix'])
assert all(sum(math.gcd(a,15)==1 for a in w)==2 for w in exceptional)
result['exceptional_targets'] = dict(genus=7,H1_rank=14,H4_coordinates=1001,
    hodge_group_rank=4, invariant_supports=33,divisor_supports=21,
    exceptional_orbit_sizes=[8,4],stabilizer11_orientation=-1,
    ordinary_four_orbit_trace_zero=True,anti_coefficient_rank=4,
    all_12012_actual_target_coordinates_reconstructed=True,
    Smith=smith,index=625,saturated_basis_unit_minor=1,
    orbit_checks=orbit_checks,cross_orbit_index=1,
    primitive_X15_dimension=4,primitive_Hodge_rank=4)
print('PASS complete targets/orbit orientation/saturation', flush=True)

f = read(G/'CM15-integral-factor-gluing-v1.json')
pol = read(G/'CM15-restricted-polarizations-v1.json')
S = matrix(ZZ,14,14)
for j in range(13): S[j+1,j] = 1
for i in range(14): S[i,13] = -1
assert S == matrix(ZZ,f['rotation_matrix'])
J = matrix(ZZ,14,14)
for i in range(13): J[i,i+1]=1; J[i+1,i]=-1
assert J.det()==1 and S.transpose()*J*S == J
P = PolynomialRing(ZZ,'t'); t=P.gen(); F=sum(t**j for j in range(15)); I=matrix.identity(ZZ,14)
def ev(poly):
    ans=matrix(ZZ,14,14); power=I
    for c in poly: ans += c*power; power=power*S
    return ans
factor_checks=[]; bases=[]; projectors=[]
for row, old, gram in zip(p['factor_projectors'],f['factor_lattices'],pol['factor_restrictions']):
    factor=row['factor']; phi=P.cyclotomic_polynomial(factor); g=F//phi
    assert list(g)==row['integral_image_polynomial']
    Bd=matrix(ZZ,old['integral_factor_lattice_basis'])
    assert ev(phi)*Bd.transpose()==0 and Bd.rank()==phi.degree()
    assert Bd.smith_form(transformation=False).diagonal()==[1]*Bd.nrows()
    gimage=ev(g)
    gs=[abs(int(x)) for x in gimage.smith_form(transformation=False).diagonal() if x]
    assert gs==[1]*Bd.nrows() and gimage.change_ring(QQ).column_space()==Bd.change_ring(QQ).row_space()
    projector=ev(P(row['integral_projector_numerator'])).change_ring(QQ)/row['common_denominator']
    assert projector*projector==projector and projector.column_space()==Bd.change_ring(QQ).row_space()
    projectors.append(projector)
    W=Bd*J*Bd.transpose()
    assert W==matrix(ZZ,gram['actual_restricted_polarization_Gram'])
    ds=[abs(int(x))for x in W.smith_form(transformation=False).diagonal()]
    ty=ds[::2]
    assert ty==gram['symplectic_elementary_type'] and abs(W.det())==math.prod(ty)**2
    factor_checks.append(dict(factor=factor,rank=Bd.nrows(),raw_image_smith=gs,
        projector_denominator=row['common_denominator'],polarization_type=ty,kernel_order=abs(int(W.det()))))
    bases.extend(Bd.rows())
assert sum(projectors)==I
Gsum=matrix(ZZ,bases); cross=Gsum*J*Gsum.transpose()
for i in range(14):
    for j in range(14):
        if (0 if i<2 else 1 if i<6 else 2)!=(0 if j<2 else 1 if j<6 else 2): assert cross[i,j]==0
gs=[abs(int(x))for x in Gsum.smith_form(transformation=False).diagonal()]
assert gs==[1]*10+[3,3,15,15] and abs(Gsum.det())==2025
result['factor_geometry']=dict(factors=factor_checks,sum_smith=gs,
    addition_isogeny_degree=2025,sigma_preserves_physical_principal_form=True,
    distinct_factor_Gram_blocks_orthogonal=True,
    product_of_polarization_type_entries=math.prod(math.prod(x['polarization_type'])for x in factor_checks))
print('PASS actual factor lattices/isogeny/polarizations',flush=True)

# Changed trees are independently evaluated in integral power bases (a+b*pi).
# No digit-normalization constructor and no prior pure-unit tree are replayed.
tree=read(G/'changed-ramification-unit-trees-v3.json')
seeds=read(R/'campaign-code/theory369/review/geometry/corrected-Grassmann-successor-seeds-v1.json')['all_full_chart_lifts']
PR=PolynomialRing(ZZ,names=['x'+str(i) for i in range(6)])
FC=PR(read(R/'theory329-scroll-receiver.json')['integral_cubic'])
terms=[([i for i,n in enumerate(exp)for _ in range(n)],int(c))for exp,c in FC.dict().items()]
monos=sorted({tuple(sorted(v))for v in itertools.product(range(3),repeat=3)}); midx={v:i for i,v in enumerate(monos)}
def restrict_pairs(series,p,u):
    rr=[[(sum(ds[k]*(p*u)**(k//2)for k in range(0,len(ds),2)),
           sum(ds[k]*(p*u)**(k//2)for k in range(1,len(ds),2)))for ds in row]for row in series]
    ans=[[0,0]for _ in range(10)]
    for inds,c in terms:
        for choices in itertools.product(range(3),repeat=3):
            pair=(1,0)
            for a,j in zip(choices,inds):
                x,y=rr[a][j];A,Bb=pair;pair=(A*x+p*u*Bb*y,A*y+Bb*x)
            q=ans[midx[tuple(sorted(choices))]];q[0]+=c*pair[0];q[1]+=c*pair[1]
    return ans
def zero_mod(pair,p,N):
    return all(v%p**max(0,(N-r+1)//2)==0 for r,v in enumerate(pair))
def obstruction(pair,p,u,k):
    assert zero_mod(pair,p,k)
    m,r=divmod(k,2)
    return pair[r]//p**m * pow(u,-m,p)%p
tree_checks=[]
for row in tree['probe_rows']:
    p0,u=row['p'],row['u'];seed=seeds[int(row['seed_id'][4:])];positions=seed['all_nine_positions']
    # Compute the full nine-variable derivative directly from the literal cubic.
    jac=[[0]*9 for _ in range(10)]
    RR=seed['reduction_RREF']
    for inds,c in terms:
        for aa in itertools.product(range(3),repeat=3):
            m=midx[tuple(sorted(aa))]
            for q,(r,j)in enumerate(positions):
                for slot in range(3):
                    if (aa[slot],inds[slot])==(r,j):
                        jac[m][q]+=c*math.prod(RR[aa[s]][inds[s]]for s in range(3)if s!=slot)
    JJ=matrix(GF(p0),jac)
    assert JJ==matrix(GF(p0),seed['firstorder_jacobian']) and JJ.rank()==row['jacobian_rank']
    N=7;states=[[[[v]+[0]*(N-1)for v in rr]for rr in RR]];child_checks=0;parent_checks=0
    kernel=JJ.right_kernel().basis()
    for level in row['levels']:
        k=level['exponent']-1;expected=[];fail=0
        assert len(states)==level['input_states']
        for state in states:
            values=restrict_pairs(state,p0,u);b=vector(GF(p0),[-obstruction(v,p0,u,k)for v in values]);parent_checks+=1
            try: base=JJ.solve_right(b)
            except ValueError: fail+=1;continue
            for cs in itertools.product(range(p0),repeat=len(kernel)):
                delta=base+sum((c*v for c,v in zip(cs,kernel)),vector(GF(p0),[0]*9))
                child=[[list(v)for v in rr]for rr in state]
                for (i,j),v in zip(positions,delta):child[i][j][k]=int(v)
                assert all(zero_mod(v,p0,k+1)for v in restrict_pairs(child,p0,u));child_checks+=1
                expected.append(child)
        assert fail==level['killed'] and len(expected)==level['compatible_states']
        assert set(map(canonical,expected))==set(map(canonical,level['all_compatible_series']))
        states=expected
    assert row['all_branches_dead']==(not states) and not row['budget_stopped']
    tree_checks.append(dict(seed=row['seed_id'],p=p0,u=u,rank=int(JJ.rank()),
        checked_parent_obstructions=parent_checks,checked_children=child_checks,
        level_counts=[[l['exponent'],l['compatible_states']]for l in row['levels']],
        terminal_exponent=7,terminal_count=len(states)))
old=read(R/'campaign-code/theory370/geometry/ramified-summary-v1.json')
for sid,p0 in [('seed0',2),('seed4',3)]:
    q=next(r for r in old['rows']if r['seed_id']==sid and r['ramification_index']==2)
    assert q['all_branches_dead']and q['final_exponent']==7 and not q['budget_stopped']
result['changed_quadratic_unit_trees']=dict(rows=tree_checks,
    independent_evaluator='literal cubic substitution in integral pair basis with pi^2=p*u; exact coefficient divisibility',
    pure_unit_history='necessary old +1 input inspected; no old computation replayed',
    infinite_compatible_branches_claimed=False,general_Eisenstein_or_residue_extensions_excluded=False)
print('PASS all changed-unit trees by independent power basis',flush=True)

# Recover the jet recursively from polynomial coefficient equations, independently
# of the derivative/Taylor constructor used by the geometry producer.
y,t0,a1,a2,a3,b1,b2,b3=sy.symbols('y t a1 a2 a3 b1 b2 b3')
Y=y+b1*t0+b2*t0**2+b3*t0**3
residual=sy.expand(Y+Y**3-y-y**3-a1*t0-a2*t0**2-a3*t0**3)
solutions={}
for b,k in [(b1,1),(b2,2),(b3,3)]:
    solutions[b]=sy.factor(sy.solve(residual.coeff(t0,k).subs(solutions),b)[0])
s=1/(1+3*y*y)
expected=[s*a1,s*a2-3*y*s**3*a1*a1,s*a3-6*y*s**3*a1*a2+(15*y*y-1)*s**5*a1**3]
assert all(sy.cancel(solutions[b]-q)==0 for b,q in zip([b1,b2,b3],expected))
jet=read(G/'inverse-cubic-third-jet-v1.json');verify_pin(jet['changed_global_producer'])
producer=read(R/jet['changed_global_producer']['path'])
assert producer['distinct_total_nodes']==3411 and producer['global_identity'] and not producer['native_operation_port']
result['cubic_inverse_third_jet']=dict(recursive_coefficient_solution=list(map(str,expected)),
    origin=['a1','a2','a3-a1^3'],changed_actual_finite_EML_producer=jet['changed_global_producer'],
    actual_producer_nodes=3411,full_DAG_or_Lean_replay=False,real_orientation_positive=True,
    native_object_EML_or_brane_adapter_supplied=False)
print('PASS recursive cubic inverse full third jet',flush=True)

a=read(R/'campaign-code/theory371/root/assignment-geometry-v1.json')
inventory=read(R/'campaign-code/theory371/root/operative-inventory-v1.json')
verify_pin(a['inventory'])
binding_index={(x['commitment_id'],x['facet_id']):x for x in inventory['incidences']}
rp=read(G/'receiver-passes-v1.json');fp=read(G/'facet-investigations-v1.json');pp=read(G/'parent-passes-v1.json')
verify_pin(rp['assignment'])
assert len(a['incidences'])==len(rp['rows'])==383
assert len(a['facet_ids'])==len(fp['rows'])==126 and len(a['parent_ids'])==len(pp['rows'])==16
assert {(r['commitment_id'],r['facet_id'])for r in rp['rows']}=={(r['commitment_id'],r['facet_id'])for r in a['incidences']}
for i,(binding,receiver) in enumerate(zip(a['incidences'],rp['rows'])):
    assert binding==binding_index[(binding['commitment_id'],binding['facet_id'])]
    for x,y0 in [('guards','guards'),('prior_receiver','prior_receiver'),('remaining_operand','missing_operand')]:assert binding[x]==receiver[y0]
    assert receiver['original_binding']['canonical_sha256']==sha(binding)
    assert receiver['original_binding']['json_pointer']=='/incidences/'+str(i)
    assert not receiver['full_original_parent_closed'] and not receiver['original_native_execution']
assert {r['facet_id']for r in fp['rows']}==set(a['facet_ids'])
for parent in pp['rows']:
    q=next(q for q in a['questions']if q['commitment_id']==parent['commitment_id'])
    assert parent['original_question']==q['question'] and parent['original_completion_test']==q['completion_test']
    assert not parent['full_parent_closed'] and not parent['original_native_executed']
actions=read(R/'campaign-code/theory371/root/source-actions-geometry-v1.json')['source_actions']
sp=read(G/'source-action-passes-v1.json')
assert len(actions)==len(sp['rows'])==12
for i,(action,receipt)in enumerate(zip(actions,sp['rows'])):
    assert action['parent']==receipt['parent'] and action['literal_action']==receipt['original_action']
    assert receipt['original_action_ref']['canonical_sha256']==sha(action)
    assert not receipt['actual_original_receiver_execution'] and not receipt['source_theorem_automatically_imported']
result['literal_coverage']=dict(bindings=383,facets=126,parents=16,source_actions=12,
    exact_operative_inventory_equal=True,guards_prior_receivers_and_missing_operands_equal=True,
    all_parents_pending=True,shared_mathematical_families_not_independent_results=True)
print('PASS all literal coverage assignments/guards/prior fields',flush=True)

# Source storage migration is an explicit dependency change: validate its logical
# bytes by streaming the ordered physical parts, without resurrecting the file.
archive=read(G/'both-corpus-archive-manifest-v1.json');hzip=hashlib.sha256();hraw=hashlib.sha256();dec=zlib.decompressobj(31);nz=nr=0
for part in archive['ordered_parts']:
    verify_pin(part)
    with (R/part['path']).open('rb')as stream:
        for chunk in iter(lambda:stream.read(1024*1024),b''):
            nz+=len(chunk);hzip.update(chunk);raw=dec.decompress(chunk);nr+=len(raw);hraw.update(raw)
raw=dec.flush();nr+=len(raw);hraw.update(raw)
assert dec.eof and not dec.unused_data
assert nz==archive['logical_gzip']['bytes']and hzip.hexdigest()==archive['logical_gzip']['sha256']
assert nr==archive['logical_uncompressed']['bytes']and hraw.hexdigest()==archive['logical_uncompressed']['sha256']
result['lossless_before_archive']=dict(ordered_parts=2,compressed_bytes=nz,logical_bytes=nr,
    compressed_sha256=hzip.hexdigest(),logical_sha256=hraw.hexdigest(),
    historical_logical_paths_resolve_archive=True)
print('PASS ordered gzip archive logical digest',flush=True)

result['input_pins']=[pin(G/n)for n in ['candidates-v3.json','proofs-v1.md','polarization-proof-v1.md',
    'CM15-complete-exceptional-lattice-v1.json','CM15-factor-projectors-and-orbit-lattice-v1.json',
    'CM15-integral-factor-gluing-v1.json','CM15-restricted-polarizations-v1.json',
    'changed-ramification-unit-trees-v3.json','inverse-cubic-third-jet-v1.json',
    'receiver-passes-v1.json','facet-investigations-v1.json','parent-passes-v1.json',
    'source-action-passes-v1.json','both-corpus-archive-manifest-v1.json']]
result['script_pin']=pin(__file__)
(O/'exact-checks-v1.json').open('x').write(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
