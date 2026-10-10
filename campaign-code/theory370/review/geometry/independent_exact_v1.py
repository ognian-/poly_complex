"""Independent skeptical checks. Writes only this review directory.

This does not import or execute a producer checker. Sage parses the literal
cubic anew; chart coefficients and Jacobians are independently differentiated.
The ramified checker uses a degree-e quotient basis, not producer digit carry.
"""
from pathlib import Path
import json, math, itertools, hashlib, gzip, datetime
from sage.all import ZZ, QQ, GF, matrix, vector, PolynomialRing, CyclotomicField

ROOT = Path('/home/ogi-agent/github/poly_complex')
OUT = ROOT / 'campaign-code/theory370/review/geometry'
P = ROOT / 'campaign-code/theory370/geometry'

def read(name): return json.loads((P / name).read_text())
def pin(path):
    b = Path(path).read_bytes()
    return {'path': str(path), 'bytes': len(b), 'sha256': hashlib.sha256(b).hexdigest()}

result = {'schema': 'Theory370FreshGeometryIndependentExactReview-v1',
          'automatic_promotions': 0, 'authoritative_mutations': 0,
          'checked_utc': datetime.datetime.now(datetime.timezone.utc).isoformat()}
manifest = read('advisory-manifest-v1.json')
pins = []
for entry in manifest['artifact_inventory']:
    actual = pin(ROOT / entry['path'])
    assert actual['sha256'] == entry['sha256'] and actual['bytes'] == entry['bytes']
    pins.append(actual)
result['complete_packet_digest_checks'] = len(pins)
source_checks = []
for name, key in [('source-proposals-frozen-v1.json', 'source_primary_packets'),
                  ('CM15-ball-source-before-adapter-v1.json', 'source_packets')]:
    for packet in read(name)[key]:
        fp = ROOT / packet['file']['path']; actual = pin(fp)
        assert actual['sha256'] == packet['file']['sha256']
        assert actual['bytes'] == packet['file']['bytes']
        lines = fp.read_text().splitlines()
        for anchor in packet['anchors']:
            assert lines[anchor['start_line']-1:anchor['end_line']] == anchor['literal_lines']
        source_checks.append({'file': actual, 'exact_anchor_count': len(packet['anchors'])})
result['source_digest_and_literal_anchor_checks'] = source_checks

cm = []
for m in (11, 15):
    U = [u for u in range(1,m) if math.gcd(u,m)==1]
    W = matrix(ZZ, [[int(1 <= u*j % m <= (m-1)//2) for j in range(1,m)] for u in U])
    H = 2*W - matrix(ZZ, len(U), m-1, [1]*(len(U)*(m-1)))
    receipt = read('cm-character-kernel-exact-v1.json')['calculations'][0 if m==11 else 1]
    assert W.rows() == [vector(ZZ,r) for r in receipt['reflex_matrix']]
    assert W.rank() == receipt['reflex_rank'] and H.rank() == receipt['hodge_sign_rank']
    L = matrix(ZZ, receipt['saturated_kernel_basis' if m==11 else 'source_relation_basis'])
    assert W*L.transpose() == 0 and L.rank() == (m-1)-W.rank()
    smith = L.smith_form()[0]
    assert all(abs(x)==1 for x in smith.diagonal() if x)
    row = {'m':m,'reflex_rank':int(W.rank()),'hodge_sign_rank':int(H.rank()),
           'saturated_kernel_rank':int(L.rank()),
           'kernel_Smith': [int(abs(x)) for x in smith.diagonal()]}
    if m==11:
        row['raw_modular_ranks'] = {str(p): [int(W.change_ring(GF(p)).rank()),int(H[:,:5].change_ring(GF(p)).rank()),int(L.change_ring(GF(p)).rank())] for p in (2,3,5,7,13)}
    else:
        degree2=[]; degree4=[]
        for size, supports in [(2,degree2),(4,degree4)]:
            for labels in itertools.combinations(range(1,m),size):
                v=vector(ZZ,[int(j in labels) for j in range(1,m)])
                if H*v==0: supports.append(list(labels))
        assert degree2==[[i,m-i] for i in range(1,(m+1)//2)]
        row['degree2_invariants']=degree2
        row['degree4_invariant_count']=len(degree4)
        row['degree4_exceptional_invariants']=[a for a in degree4 if not all(m-i in a for i in a)]
    cm.append(row)
result['CM_character_reconstruction']=cm

physical=[]
for m in (11,15):
    n=m-1; K=CyclotomicField(m); z=K.gen()
    J=matrix(ZZ,n,n,lambda i,j: int(j==i+1)-int(i==j+1))
    S=matrix(ZZ,n,n)
    for j in range(n-1): S[j+1,j]=1
    for i in range(n): S[i,n-1]=-1
    assert J.det()==1 and S.transpose()*J*S==J and S**m==matrix.identity(ZZ,n)
    B=-J.inverse(); E=matrix(K,[[z**(a*j) for j in range(n)] for a in range(1,m)])
    assert E.det()!=0
    for a in range(1,m):
        v=E.row(a-1)
        assert S.transpose()*v==z**a*v
        for b in range(1,m):
            got=v*B*E.row(b-1)
            want=K(m)/(z**a-z**(-a)) if (a+b)%m==0 else K(0)
            assert got==want
    physical.append({'m':m,'intersection_determinant':1,
                     'all_eigenvectors_and_all_cup_entries_checked':True,
                     'topological_realization_authority':'written independent review, not certified by matrix equalities'})
result['physical_marking_algebra']=physical

# Independent exact field determinants of every coordinate of the CM15 trace.
K=CyclotomicField(15); z=K.gen(); labels=(1,7,10,12)
coeff={}
for js in itertools.combinations(range(14),4):
    determinant=matrix(K,[[z**(a*j) for j in js] for a in labels]).det()
    trace=ZZ(determinant.trace())
    if trace: coeff[js]=int(trace)
g=math.gcd(*(abs(v) for v in coeff.values()))
assert len(coeff)==396 and g==15
receipt=read('composite15-rational-Hodge-target-v1.json')
listed={tuple(a['dual_cycle_indices']):a['Galois_trace_coefficient'] for a in receipt['primitive_integral_Hodge_vector']}
assert coeff==listed
assert all(coeff[tuple(a['dual_cycle_indices'])]//15==a['primitive_coefficient'] for a in receipt['primitive_integral_Hodge_vector'])
assert coeff[(0,1,2,3)]//15==-4
assert math.gcd(*(abs(v//15) for v in coeff.values()))==1
units=[u for u in range(1,15) if math.gcd(u,15)==1]
supports={tuple(sorted(a*u %15 for a in labels)) for u in units}
assert len(supports)==8 and all(any(15-i not in supp for i in supp) for supp in supports)
result['CM15_full_actual_integral_coordinate_reconstruction']={
    'method':'1001 exact determinants over Q(zeta15), followed by field trace; no Ramanujan trace table imported',
    'all1001_coordinates_match':True,'nonzero_coordinates':len(coeff),
    'trace_gcd':g,'primitive_first_coefficient':-4,'eight_distinct_exceptional_supports':[list(x) for x in sorted(supports)],
    'class_is_a_Chow_cycle_claimed':False}
print('CM and full CM15 coordinates checked',flush=True)

# Fresh literal cubic parser and ten coefficient equations in every open chart.
source=json.loads((ROOT/'theory329-scroll-receiver.json').read_text())
RX=PolynomialRing(ZZ, names=['x'+str(i) for i in range(6)]); xs=RX.gens()
F=RX(source['integral_cubic'].replace('^','**'))
seed_source=json.loads((ROOT/'campaign-code/theory369/review/geometry/corrected-Grassmann-successor-seeds-v1.json').read_text())['all_full_chart_lifts']
old_trees=read('hensel-all-kernel-trees-v1.json')['seeds']
Q=PolynomialRing(ZZ,names=['a'+str(i) for i in range(9)]+['u','v','w']); aa=Q.gens()[:9]; uvw=Q.gens()[9:]
mono_order=sorted({tuple(sorted(x)) for x in itertools.product(range(3),repeat=3)})
chart_cache={}
def chart(pivots):
    key=tuple(pivots)
    if key in chart_cache:return chart_cache[key]
    positions=[(i,j) for i in range(3) for j in range(6) if j not in pivots]
    R=[[Q(0) for j in range(6)] for i in range(3)]
    for i,j in enumerate(pivots):R[i][j]=1
    for a,(i,j) in zip(aa,positions):R[i][j]=a
    substitutions=[sum(R[i][j]*uvw[i] for i in range(3)) for j in range(6)]
    full=Q(0)
    for exp,c in F.dict().items():
        mon=Q(c)
        for x,e in zip(substitutions,exp):mon*=x**e
        full+=mon
    equations=[]
    for inds in mono_order:
        exp=tuple(inds.count(i) for i in range(3))
        eq=Q(0)
        for powers,c in full.dict().items():
            if tuple(powers[9:])==exp:
                eq+=Q(c)*math.prod(a**int(e) for a,e in zip(aa,powers[:9]))
        equations.append(eq)
    terms=[[(tuple(int(v) for v in exp[:9]),int(c)) for exp,c in eq.dict().items()] for eq in equations]
    chart_cache[key]=(positions,equations,terms)
    return chart_cache[key]
def scalar_eval(terms,values):
    return [sum(c*math.prod(v**e for v,e in zip(values,exp)) for exp,c in row) for row in terms]
def solve_all(J,rhs,p):
    field=GF(p); J=matrix(field,J); b=vector(field,rhs)
    try:base=J.solve_right(b)
    except ValueError:return []
    ker=J.right_kernel().basis()
    return sorted([tuple(int(x) for x in base+sum((c*v for c,v in zip(cs,ker)),vector(field,9))) for cs in itertools.product(field,repeat=len(ker))])
unramified=[]; subsystems=[]
for si,seed in enumerate(seed_source):
    p=seed['p']; R=seed['reduction_RREF']; piv=seed['pivots']
    positions,equations,terms=chart(piv)
    vals=[R[i][j] for i,j in positions]
    J=[[int(eq.derivative(a)(*(vals+[0,0,0])))%p for a in aa] for eq in equations]
    assert J==seed['firstorder_jacobian']
    states=[tuple(vals)]; counts=[]; rank=int(matrix(GF(p),J).rank())
    for k in range(1,9):
        children=[]
        for state in states:
            cs=scalar_eval(terms,state)
            assert all(c%(p**k)==0 for c in cs)
            for d in solve_all(J,[-c//p**k for c in cs],p):
                child=tuple(v+p**k*int(a) for v,a in zip(state,d))
                assert all(c%(p**(k+1))==0 for c in scalar_eval(terms,child))
                children.append(child)
        children=sorted(children);level=old_trees[si]['levels'][k-1]
        actual=sorted(tuple(T[i][j] for i,j in positions) for T in level['all_compatible_matrices'])
        assert children==actual and len(children)==level['compatible_states']
        counts.append([k+1,len(children)]);states=children
        if not states:break
    assert not states
    unramified.append({'seed':si,'p':p,'rank':rank,'counts':counts,'all_branch_matrices_match':True})
    if rank==9:
        rows=matrix(GF(p),J).transpose().pivots()
        minor=matrix(ZZ,[J[i] for i in rows])
        assert minor.det()%p
        subsystems.append({'seed':si,'equation_rows':list(map(int,rows)),
                           'minor_det_mod_p':int(minor.det()%p),
                           'ramified_exclusion':'formal etale subsystem + independent terminal incompatible tenth equation'})
result['complete_all9_unramified_reconstruction']=unramified
result['rank9_unit_subsystems']=subsystems
print('All eight unramified trees independently rebuilt',flush=True)

# Ring O_e/(pi^N) in the basis 1,pi,...,pi^(e-1). This is independent
# of the producer's length-N coefficient-carry implementation.
def ring_ops(p,e,N):
    mods=[p**max(0,(N-r+e-1)//e) for r in range(e)]
    def norm(a):return tuple(x%m for x,m in zip(a,mods))
    def add(a,b):return norm([x+y for x,y in zip(a,b)])
    def mul(a,b):
        c=[0]*e
        for r,x in enumerate(a):
            for s,y in enumerate(b):
                q,t=divmod(r+s,e);c[t]+=x*y*p**q
        return norm(c)
    def convert(digits):
        c=[0]*e
        for k,d in enumerate(digits[:N]):c[k%e]+=d*p**(k//e)
        return norm(c)
    zero=(0,)*e; one=norm([1]+[0]*(e-1))
    def evaluate(terms,values):
        maxpows=[[one,v,mul(v,v),mul(mul(v,v),v)] for v in values]
        outputs=[]
        for row in terms:
            total=zero
            for ex,c in row:
                product=norm([c]+[0]*(e-1))
                for j,k in enumerate(ex):
                    if k:product=mul(product,maxpows[j][k])
                total=add(total,product)
            outputs.append(total)
        return outputs
    return convert,evaluate
ramified=json.loads(gzip.decompress((P/'ramified-pure-Eisenstein-trees-v1.json.gz').read_bytes()))['probe_rows']
ramchecks=[]
for row in ramified:
    si=int(row['seed_id'][4:]); seed=seed_source[si];p=row['p'];e=row['ramification_index']
    positions,equations,terms=chart(seed['pivots']);J=seed['firstorder_jacobian']
    N=2*e+3;states=[tuple(tuple([seed['reduction_RREF'][i][j]]+[0]*(N-1)) for i,j in positions)]
    for k,level in enumerate(row['levels'],start=1):
        convert,evaluate=ring_ops(p,e,k+1);children=[]
        for state in states:
            cs=evaluate(terms,[convert(v) for v in state])
            # Reduction modulo pi^k is zero; the remaining pi^k digit
            # is the exact affine obstruction used to enumerate children.
            digit=[]
            for value in cs:
                r=k%e;q=k//e
                assert all(x==0 for j,x in enumerate(value) if j!=r)
                assert value[r]%(p**q)==0
                digit.append((value[r]//p**q)%p)
            for d in solve_all(J,[-a for a in digit],p):
                child=tuple(tuple(list(v[:k])+[int(a)]+list(v[k+1:])) for v,a in zip(state,d))
                assert all(all(x==0 for x in v) for v in evaluate(terms,[convert(v) for v in child]))
                children.append(child)
        actual=sorted(tuple(tuple(T[i][j]) for i,j in positions) for T in level['all_compatible_series'])
        assert sorted(children)==actual and len(children)==level['compatible_states']
        states=children
    assert bool(states)==(not row['all_branches_dead'])
    ramchecks.append({'seed':si,'p':p,'e':e,'all_terminal_and_intermediate_series_match':True,
                      'final_exponent':row['final_exponent'],'terminal_count':len(states),
                      'all_branches_dead':row['all_branches_dead'],'budget_stopped':row['budget_stopped']})
    print('Ramified',si,p,e,'checked',len(states),'terminal states',flush=True)
result['complete_bounded_pure_Eisenstein_reconstruction']=ramchecks
result['status']='PASS_EXACT_RECONSTRUCTION_WITH_WRITTEN_GEOMETRY_GUARDS'
(OUT/'independent-exact-receipt-v1.json').write_text(json.dumps(result,indent=2)+'\n')
print('Exact receipt written',flush=True)
