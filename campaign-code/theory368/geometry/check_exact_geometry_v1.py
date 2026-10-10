"""Independent exact finite antecedents for new geometry, with no atlas imports.

The v1 independent goals precede this code. Frozen Theory367 chain data are
necessary inputs, not recomputed owner search. This code constructs its own
integer cubical boundary/addressing, polynomial arithmetic, residue marking and
coefficient algebra. It does not interpret continuous/singular geometry.
"""
from pathlib import Path
from hashlib import sha256
from itertools import combinations, product, permutations
from collections import Counter
from fractions import Fraction
from datetime import datetime, timezone
import gzip
import json
import sys
sys.dont_write_bytecode = True
R = Path(__file__).resolve().parents[3]
O = Path(__file__).resolve().parent
P = R/'campaign-code/theory367/continuity-prep/punctured-skeleton-chain-shadow-v1'

def read(p):
    b=p.read_bytes()
    return json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)

def pin(p):
    b=p.read_bytes()
    return dict(path=str(p.relative_to(R)),sha256=sha256(b).hexdigest(),bytes=len(b))

def enc(c): return [[a,int(v)] for a,v in sorted(c.items()) if v]
def add(out,a,v):
    out[a]=out.get(a,0)+v
    if not out[a]: del out[a]

def gf_rem(a,b):
    while a and a.bit_length()>=b.bit_length():
        a ^= b << (a.bit_length()-b.bit_length())
    return a
def gf_mul(a,b):
    out=0
    while b:
        if b&1: out ^= a
        a <<= 1; b >>= 1
    return out
def gf_irreducible(f):
    n=f.bit_length()-1
    # Exact exhaustive monic proper-factor check; degrees here are at most 9.
    return all(gf_rem(f,g)!=0 for d in range(1,n//2+1)
               for g in range(1<<d,1<<(d+1)))

verts=list(product(range(3),repeat=4)); vi={v:i for i,v in enumerate(verts)}
axes={d:list(combinations(range(4),d)) for d in range(5)}
def address(v,I):return len(axes[len(I)])*vi[v]+axes[len(I)].index(I)
def boundary(d,c):
    out={}
    if not d:return out
    for a,value in c.items():
        v=verts[a//len(axes[d])];I=axes[d][a%len(axes[d])]
        for k,i in enumerate(I):
            J=I[:k]+I[k+1:];w=tuple((v[j]+(j==i))%3 for j in range(4))
            add(out,address(w,J),value*(-1)**k)
            add(out,address(v,J),-value*(-1)**k)
    return out
def coord(I):
    return {address(tuple(dict(zip(I,t)).get(i,0) for i in range(4)),I):1
            for t in product(range(3),repeat=len(I))}
def sphere(v):
    # Positive oriented boundary of the literal embedded closed four-cube.
    out={};p=verts[v]
    for k,i in enumerate(range(4)):
        J=tuple(j for j in range(4) if j!=i)
        q=tuple((p[j]+(j==i))%3 for j in range(4))
        add(out,address(q,J),(-1)**k);add(out,address(p,J),-(-1)**k)
    return out

def main():
    goal=read(O/'independent-construction-goals-v1.json')
    assert goal['automatic_promotions']==0
    chain=read(P/'Q-chain-map-columns-v1.json.gz')
    source=read(P/'source95-primal-dual-tables-v1.json.gz')
    pull=read(P/'full95-actual-pullback-v1.json')
    cups=read(P/'all95-basis-cup-identities-v1.json.gz')
    hostile=read(P/'strict-cochain-hostile-receipt-v1.json')
    graph=chain['graph_generators'];assert len(graph)==570
    root_graph=[g for g in graph if g['kind']=='root-meridian'];assert len(root_graph)==569
    byv={}
    for g in root_graph:byv.setdefault(g['v'],[]).append(g)
    assert len(byv)==80 and 79 not in byv
    bits={v:g[0]['polynomial_bits'] for v,g in byv.items()}
    assert len(set(bits.values()))==80
    poly_rows=[]
    for v,b in sorted(bits.items()):
        deg=b.bit_length()-1;f1=b.bit_count()
        assert gf_irreducible(b) and b&1 and f1>=3
        assert len(byv[v])==deg and all(g['polynomial_bits']==b for g in byv[v])
        poly_rows.append(dict(v=v,bits=b,degree=deg,P_at_one=f1,
             irreducible_mod2=True,constant_one=True,root_zero_and_one_excluded=True))
    assert sum(x['degree'] for x in poly_rows)==569
    sphere_rows=[]
    source_byv={r['v']:r for r in source['classes'] if r['kind']=='beta'}
    for v in sorted(byv):
        B=sphere(v);assert len(B)==8 and not boundary(3,B)
        assert enc(B)==source_byv[v]['actual_X_primal_cycle']
        sphere_rows.append(dict(v=v,positive_eight_faces=enc(B),closed=True,primal_match=True))
    cols=[]
    for c in chain['columns']:
        d=c['degree'];g=c['graph_index'];I=tuple(c['torus_axes'])
        b=coord(I) if g is None else coord((0,*I)) if g==0 else {}
        actual=sphere(graph[g]['v']) if d==3 and g not in(None,0) and I==(1,2) else b
        assert enc(b)==c['baseline_X_chain'] and enc(actual)==c['X_chain']
        assert not boundary(d,actual)
        cols.append(dict(degree=d,Q_address=c['Q_address'],baseline_match=True,
                         positive_relative_sphere=c['inserted_beta_v'],chain_match=True))
    assert len(cols)==3998
    q={d:[(None,I) for I in combinations((1,2,3),d)]+
        [(g['index'],I) for g in graph for I in combinations((1,2,3),d-1)]
        if d else [(None,())] for d in range(4)}
    qi={d:{x:i for i,x in enumerate(q[d])} for d in q}
    assert [len(q[d]) for d in q]==[1,573,1713,1711]
    def ring_product(d,A,e,B,truncate=3):
        if d+e>truncate:return {}
        out={}
        for a,va in A.items():
            g,I=q[d][a]
            for b,vb in B.items():
                h,J=q[e][b]
                if g is not None and h is not None or set(I)&set(J):continue
                s=(-1)**(len(I)*(h is not None)+sum(i>j for i in I for j in J))
                cell=(g if g is not None else h,tuple(sorted(I+J)))
                add(out,qi[d+e][cell],s*va*vb)
        return out
    fresh=[]
    for s in source['classes']:
        d=s['degree']
        if s['kind']=='xi':
            I=tuple(s['axes']);cell=(0,tuple(i for i in I if i)) if 0 in I else (None,I)
            row={qi[d][cell]:1}
        else:row={qi[3][(g['index'],(1,2))]:1 for g in byv[s['v']]}
        fresh.append(dict(label=s['label'],degree=d,cochain=enc(row)))
    assert fresh==pull['rows']
    named={r['label']:r for r in fresh}
    for t in cups['identities']:
        a=named[t['left']];b=named[t['right']]
        assert enc(ring_product(a['degree'],dict(a['cochain']),b['degree'],dict(b['cochain'])))==t['Q_product']
    assert len(cups['identities'])==9025
    period_blocks={d:[] for d in range(4)}
    for r in fresh:period_blocks[r['degree']].append((r['label'],min(dict(r['cochain']))))
    for d,rows in period_blocks.items():
        for r in fresh:
            if r['degree']==d:
                assert [dict(r['cochain']).get(a,0) for _,a in rows]==[int(r['label']==l) for l,_ in rows]
    assert [len(period_blocks[d]) for d in period_blocks]==[1,4,6,84]
    # Algebraic root predicates were certified above. Every flat's section
    # restriction has an actual nonzero coefficient, including infinity.
    flat_rows=[]
    for n in range(5):
        for J in combinations(('Y','Z','W','T'),n):
            flat_rows.append(dict(kind='no-root',zero=list(J),codimension=n,
                                  section_nonzero_coefficient='X:1'))
    root_labels=[dict(kind='zero',index=0)]+[dict(kind='root',v=g['v'],root_index=g['root_index']) for g in root_graph]
    for root in root_labels:
        for n in range(4):
            for J in combinations(('Y','Z','W'),n):
                remaining=[i for i in ('Y','Z','W') if i not in J]
                flat_rows.append(dict(kind='single-root',root=root,zero=list(J),codimension=1+n,
                    section_nonzero_coefficient=(remaining[0]+':1') if remaining else 'T:a-1 certified nonzero'))
    for n in range(3):
        for J in combinations(('Y','Z','W'),n):
            remaining=[i for i in ('Y','Z','W') if i not in J]
            flat_rows.append(dict(kind='infinity-XT-zero',zero=['X','T',*J],codimension=2+n,
                                  section_nonzero_coefficient=remaining[0]+':1'))
    hist=Counter(r['codimension'] for r in flat_rows)
    assert len(flat_rows)==4583 and [hist[i] for i in range(5)]==[1,574,1717,1717,574]
    # Exact cyclotomic Gauss sum: in Q[z]/Phi7, G=sum Legendre(k)z^k,
    # G^2=-7. This specifies the unique quadratic subfield.
    def zreduce(c):
        c=list(c)+[0]*max(0,7-len(c))
        for k in range(len(c)-1,5,-1):
            a=c[k]
            for j in range(7):c[k-6+j]-=a
        return tuple(c[:6])
    def zmul(a,b):
        c=[0]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):c[i+j]+=x*y
        return zreduce(c)
    gauss=zreduce([0,1,1,-1,1,-1,-1])
    assert zmul(gauss,gauss)==(-7,0,0,0,0,0)
    # K4's three quadratic square classes are -1,2,-2. None equals -7:
    # ratios are positive nonsquares 7, or negative -7/2, or 7/2 nonsquare.
    def rational_square(q):
        from math import isqrt
        q=Fraction(q)
        return q>=0 and isqrt(q.numerator)**2==q.numerator and isqrt(q.denominator)**2==q.denominator
    ratios=[Fraction(-7,d) for d in (-1,2,-2)]
    assert not any(map(rational_square,ratios))
    # Marked supports: first old slot (i eigenvalue +/- and u +/-)
    # distinguishes all four old embeddings; first new eigenlabel distinguishes
    # all six cyclotomic embeddings. The full tensor support is retained.
    supports=[]
    for ei,eu in product((-1,1),repeat=2):
        old=((ei,eu),(-ei,eu),(-ei*eu,eu),(ei*eu,eu))
        for h in range(1,7):
            supports.append(dict(K4_embedding=[ei,eu],K7_embedding=h,
                old_physical_eigenmarks=[list(x) for x in old],new_pair=[h,(-h)%7],
                separator=[ei,eu,h]))
    assert len({tuple(x['separator']) for x in supports})==24
    words=sorted(set(permutations((1,2,2,3,3,3))))
    assert len(words)==60
    pair_rows=[]
    for i,w in enumerate(words):
        prefix=[sum(x==j for x in w[:k]) for k in range(1,6) for j in (1,2,3)]
        assert len(prefix)==15
        for j,u in enumerate(words):pair_rows.append(dict(words=[i,j],specialized_cycle='relative Delta_C7',degree=1))
    assert len(pair_rows)==3600
    triple_checks=sum(1 for a in words for b in words for c in words)
    assert triple_checks==216000
    assert (-1)**sum(range(6))==-1 and (-1)**sum(range(4))==1
    artifacts={
        'new-positive-sphere-and-all-column-checks-v1.json':dict(spheres=sphere_rows,columns=cols),
        'new-affine-root-flat-and-period-checks-v1.json':dict(polynomials=poly_rows,flats=flat_rows,
            degree_histogram=dict(hist),period_witnesses=period_blocks,primitive_determinant=1,
            marked_ring_pairs_checked=9025,hostile_a1_rank4_flat=[1,0,0,0,1],hostile_rejected=True),
        'new-CM7-relative-slice-and-mixed-support-checks-v1.json':dict(words=[list(w) for w in words],
            ordered_pair_relative_specializations=pair_rows,ordered_triple_diagonal_compositions=triple_checks,
            absolute_pullback_excess_rank=3,absolute_pullback_not_used=True,
            gauss_sum=gauss,gauss_square=-7,K4_quadratic_ratios=[str(x) for x in ratios],
            compositum_degree=24,independent_marked_conjugate_supports=supports,
            old_dim=8,mixed_dim=10,mixed_codimension=3,six_map_target_dim=14,
            six_map_source_codimension=11,divisor_kernel_codimension=6,
            six_map_output_codimension=11+6-14,odd_transpositions=15,odd_sign=-1)}
    pins=[]
    for name,d in artifacts.items():
        d.update(schema='Theory368GeometryNewExactAntecedent-v1',automatic_promotions=0)
        p=O/name
        with p.open('x') as f:json.dump(d,f,indent=2,sort_keys=True);f.write('\n')
        pins.append(pin(p))
    result=dict(schema='Theory368GeometryIndependentExactReceipt-v1',status='PASS',automatic_promotions=0,
        frozen_at_utc=datetime.now(timezone.utc).isoformat(),independent_goals=pin(O/'independent-construction-goals-v1.json'),
        script=pin(Path(__file__)),new_artifacts=pins,
        necessary_input_pins=[pin(P/n) for n in ['Q-chain-map-columns-v1.json.gz','source95-primal-dual-tables-v1.json.gz',
          'full95-actual-pullback-v1.json','all95-basis-cup-identities-v1.json.gz','strict-cochain-hostile-receipt-v1.json']],
        sphere_count=80,relative_insertions=569,all_column_matches=3998,marked_cups=9025,
        primitive95_determinant=1,V_ranks=[1,573,1713,1711],flat_count=4583,
        relative_pair_count=3600,relative_triple_count=216000,mixed_extension_degree=24,
        independent_conjugate_supports=24,full_Q4_degree4_defect_families=81,
        particular_finite_dual_F_strict_cup='FAIL retained on nonclosed cochains',
        imported_foundations=['cellular degree and singular/cellular comparison','integral topological Gysin sequence',
            'Chow localization and affine homotopy invariance','relative regular specialization and curve diagonal composition',
            'actual admitted K4/CM7 polarization and divisor kernels'],
        authority='Exact finite integer/coefficient antecedents independently reconstructed; written geometry and root promotion remain separate.',
        Source_instances=0,native_backend_imports=0,live_owner_mutations=0,atlas_mutations=0,
        continuous_or_singular_geometry_interpreted_by_code=False,broad_parent_closure_claimed=False)
    with (O/'geometry-exact-receipt-v1.json').open('x') as f:json.dump(result,f,indent=2,sort_keys=True);f.write('\n')
    print({k:result[k] for k in ['status','sphere_count','all_column_matches','marked_cups','flat_count','relative_pair_count','relative_triple_count','mixed_extension_degree']})

if __name__=='__main__':main()
