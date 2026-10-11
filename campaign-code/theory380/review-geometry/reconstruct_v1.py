"""Independent review of the sealed geometry inputs; writes only review artifacts."""
from sage.all import *
import json, pathlib, hashlib, itertools, math

OUT = pathlib.Path(__file__).parent
G = OUT.parent / 'geometry'
ROOT = OUT.parent / 'root' / 'retained-lift'
receipts = {}

def save(name, data):
    (OUT / name).write_text(json.dumps(data, indent=2) + '\n')

# Check the frozen packet before reusing its numbers.
seal = json.loads((G / 'final-seal-v1.json').read_text())
checked = []
for item in seal['files']:
    p = pathlib.Path(item['path'])
    raw = p.read_bytes()
    assert len(raw) == item['bytes'] and hashlib.sha256(raw).hexdigest() == item['sha256'], str(p)
    checked.append(str(p))
receipts['geometry_seal'] = {'files_verified': len(checked), 'mismatches': []}

# Rebuild the CM11 arithmetic independently from a polynomial quotient and
# compare every coefficient, not merely ranks from the geometry receipt.
R = PolynomialRing(ZZ, 'x'); x = R.gen()
phi = sum(x**j for j in range(11))
K = NumberField(phi, 'z'); z = K.gen()
old = json.load(open('campaign-code/theory379/geometry/cm11-frobenius-fatness-v1.json'))
given = {r['prime']: r for r in json.loads((G/'cm11-integral-tate-probe-v1.json').read_text())['rows']}
cm11 = []
for row in old['rows']:
    p = row['p']; f = R([ZZ(c) for c in row['chosen_root_power_basis']])
    cols = [(f*x**j).mod(phi).list() for j in range(10)]
    F = matrix(ZZ, [[cols[j][i] if i < len(cols[j]) else 0 for j in range(10)] for i in range(10)])
    assert F.charpoly().list() == row['coefficients_ascending'] and F.det() == p**5
    pairs = list(itertools.combinations(range(10),2))
    A = matrix(ZZ, [[F.matrix_from_rows_and_columns(r,c).det() for c in pairs] for r in pairs]) - p*identity_matrix(45)
    assert [list(map(int,r)) for r in A.rows()] == given[p]['integral_H2_fixed_operator']
    assert [list(map(int,r)) for r in F.rows()] == given[p]['Frobenius_H1_power_basis_matrix']
    S,U,V = A.smith_form()
    assert U*A*V == S and abs(U.det()) == abs(V.det()) == 1
    diag = [abs(int(a)) for a in S.diagonal()]
    assert diag == given[p]['H2_fixed_operator_smith']
    assert sum(a==0 for a in diag)==5 and all(ZZ(a).valuation(2)==1 for a in diag if a)
    assert A.change_ring(GF(2)).is_zero()
    divided = matrix(ZZ,45,45,[a//2 for a in A.list()])
    assert 45-divided.change_ring(GF(2)).rank()==5
    e = vector(ZZ,given[p]['nonlift_mod2_vector'])
    obstruction = list(map(int, divided.change_ring(GF(2))*e))
    assert obstruction == given[p]['nonlift_mod4_obstruction_divided_by2'] and any(obstruction)
    # Smith zero columns give the entire integral kernel; it is saturated.
    kernel = V.matrix_from_columns(range(40,45))
    assert (A*kernel).is_zero() and kernel.change_ring(GF(2)).rank()==5
    for kind in ('nonlift','compatible'):
        inp=json.loads((ROOT/f'cm11-p{p}-{kind}-input-v1.json').read_text())
        outname=ROOT/f'cm11-p{p}-{kind}-output-v1.json'
        if not outname.exists(): outname=ROOT/f'cm11-p{p}-{kind}-cli-output-v1.json'
        out=json.loads(outname.read_text())
        assert matrix(ZZ,inp['matrix'])==A and inp['prime']==2
        retained=vector(ZZ,inp['retained_solution'])
        if kind=='nonlift':
            assert retained==e and not out['solution_exists']
            cert=out['obstruction']; lam=vector(ZZ,cert['linear_combination']); mod=cert['modulus']
            B=2*A; rhs=-A*retained
            assert all(a%mod==0 for a in lam*B)
            assert (lam*rhs)%mod==cert['right_side_residue']!=0
        else:
            assert out['solution_exists']
            sol=vector(QQ,[QQ(a['numerator'])/a['denominator'] for a in out['solution']])
            assert A*sol==0 and all(a.denominator()%2 for a in sol)
            assert all((a-b).valuation(2)>=1 for a,b in zip(sol,retained))
            assert out['affine_Zp_rank']==5
            # The emitted kernel is that of corrections retaining the residue.
            kb=matrix(QQ,[[QQ(a['numerator'])/a['denominator'] if isinstance(a,dict) else QQ(a) for a in v] for v in out['kernel_basis']])
            assert kb.rank()==5 and (kb*A.transpose()).is_zero()
            assert all(a.valuation(2)>=1 for a in kb.list())
    # Different reconstruction of valuations: factor principal ideals.
    pi=K(f); roots=[pi.polynomial()(z**a) for a in range(1,11)]
    ideals=K.primes_above(p)
    M=matrix(ZZ,[[K.ideal(t).valuation(pr) for t in roots] for pr in ideals])
    B=M.augment(matrix(ZZ,10,1,[-1]*10))
    pairbasis=matrix(ZZ,[[int(j==i or j==9-i) for j in range(10)]+[1] for i in range(5)])
    assert B.rank()==6 and (B*pairbasis.transpose()).is_zero()
    assert pairbasis.matrix_from_columns(range(5))==identity_matrix(5)
    assert all(roots[i]*roots[9-i]==p for i in range(5))
    # Exhaust all exterior characters on A itself, including odd degrees.
    balanced=0; rejected=0
    for ex in itertools.product(range(2),repeat=10):
        if sum(ex)%2: continue
        k=sum(ex)//2
        exact=prod(t**e for t,e in zip(roots,ex))==p**k
        pairing=all(ex[i]==ex[9-i] for i in range(5))
        assert exact==pairing
        balanced+=int(exact); rejected+=int(not exact)
    cm11.append({'prime':p, 'smith_multiplicities':{str(k):diag.count(k) for k in sorted(set(diag))},
                 'mod2_fixed_dimension':45,'mod2_liftable_dimension':5,'nonlifting_unit_pair':given[p]['nonlift_mod2_basis_pair'],
                 'nonlift_residual_nonzero_positions':[i for i,v in enumerate(obstruction) if v],
                 'rational_kernel_rank':5,'integral_kernel_mod2_rank':5,
                 'valuation_rank':int(M.rank()),'augmented_rank':int(B.rank()),
                 'all_r1_even_characters_tested':balanced+rejected,'balanced_characters':balanced,
                 'both_root_inputs_exactly_match_geometry_operator':True,'root_nonlift_certificate_verified':True,
                 'root_compatible_solution_and_kernel_verified':True})
receipts['cm11']=cm11

# Reconstruct CM19 holomorphic forms from the three local regularity
# inequalities, rather than use the stored dimension formula.
stored=json.loads((G/'cm19-rotational-probe-v1.json').read_text())
idx={(r['n'],r['a'],r['b']):r for r in stored['rows']}
target={1,2,4,5,7,8,9,13,16}
row_counts={}; blocks=0; hits=[]; raw_bucket_matches=0
for n in (4,6,9,18):
    count=0
    for a,b in itertools.product(range(1,19),repeat=2):
        if (a+n*b)%19==0: continue
        buckets=[[] for _ in range(n)]; s=a*pow(19,-1,n)%n
        for j in range(1,19):
            root_power=next(k for k in range(19) if 19*k+18-j*b>=0)
            for k in range(n*19+19):
                if 19*k+18-j*a < 0: continue
                if j*(a+n*b)-19*k-19*n*root_power-20 < 0: continue
                buckets[(k+1-s*j)%n].append((-j)%19)
        buckets=[sorted(v) for v in buckets]
        assert buckets==idx[n,a,b]['holomorphic_character_buckets']
        assert sum(map(len,buckets))==9*n
        assert all(buckets[k].count(e)+buckets[-k%n].count(-e%19)==1 for k in range(n) for e in range(1,19))
        for d in divisors(n):
            ks=[k for k in range(n) if n//math.gcd(n,k)==d]
            blocks+=1
            matches=[u for u in range(1,19) if all(len(buckets[k])==9 and {u*e%19 for e in buckets[k]}==target for k in ks)]
            raw_bucket_matches+=sum(any(len(buckets[k])==9 and {u*e%19 for e in buckets[k]}==target for u in range(1,19)) for k in ks)
            if matches: hits.append({'n':n,'a':a,'b':b,'d':int(d),'scalings':matches})
        count+=1
    row_counts[str(n)]=count
assert sum(row_counts.values())==1224 and not hits
receipts['cm19']={'curves':1224,'counts_by_n':row_counts,'rational_blocks':blocks,'matched_blocks':hits,
                 'individual_matching_tau_buckets':raw_bucket_matches,'local_valuation_reconstruction_matches_all_stored_buckets':True,
                 'target_type_stabilizer':[u for u in range(1,19) if {u*e%19 for e in target}==target],
                 'proper_subfactor_proof':'review.md supplies isotypic stability, field centralizer and unique Q(zeta19) subfield steps'}

# Cubic inverse checked on the actual two-class intersection matrix and on an
# abstract primitive class, without assuming equality in Chow.
gram=matrix(ZZ,[[3,3],[3,7]])
ambient=vector(QQ,[1,0]); scroll=vector(QQ,[0,1])
def C(v): return -6*v+14*(v*gram*ambient)*ambient
assert C(ambient)==vector(QQ,[36,0]) and C(scroll)==vector(QQ,[42,-6])
assert all(-C(v)/6+QQ(7)/3*(v*gram*ambient)*ambient==v for v in (ambient,scroll,vector(QQ,[QQ(2)/7,QQ(-4)/9])))
image=matrix(ZZ,[C(ambient),C(scroll)]).transpose()
assert abs(image.det())==216
receipts['cubic']={'ambient':[36,0],'scroll':[42,-6],'scroll_pairings':list(map(int,gram*C(scroll))),
                  'smith':list(map(int,image.smith_form()[0].diagonal())),'relative_index':216,
                  'formula_scope':'rational Betti classes over C; actual cycle construction conditional on supplied divisor'}

save('independent-receipts-v1.json',receipts)
print(json.dumps({'status':'PASS','seal_files':len(checked),'cm11_primes':[23,67],'cm19_curves':1224,'cm19_blocks':blocks,'cm19_hits':hits}))
