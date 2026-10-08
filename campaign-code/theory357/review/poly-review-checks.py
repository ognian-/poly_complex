"""Independent reconstruction of frozen Theory357 poly/Work2 advisory claims.

Does not import the reviewed Theory357 constructor. Frozen native cell services
are inputs; fresh signed graph, incidence, matrix, and serialized-cochain checks
supply independent companions to the written review, not analytic proof casts.
"""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict, deque, Counter
from itertools import combinations, product, permutations
import json, hashlib
import sympy as S
from sympy.matrices.normalforms import smith_normal_form
import theory348_integral as I
import theory348_metric as M
import theory349_integral as P

ROOT=Path(__file__).resolve().parents[3]
BASE=ROOT/'campaign-code/theory357/poly-work2'
OUT=ROOT/'campaign-code/theory357/review/poly-review-checks.json'

def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def decode(rows):return {a:F(c) for a,c in rows}
def reduce_word(w):
    stack=[]
    for x in w:
        if stack and stack[-1]==-x:stack.pop()
        else:stack.append(x)
    return stack

def main():
    manifest=json.loads((BASE/'manifest.json').read_text())
    pins=[]
    for row in manifest['files']:
        p=ROOT/row['path']; actual=digest(p)
        assert actual==row['sha256'],row['path']
        pins.append({'path':row['path'],'sha256':actual})
    for rel in ('evidence/Work2-native-prism-incidence-v1.json','evidence/Work2-native-prism-homology-v1.json','apoly/theory348_integral.py','apoly/theory348_metric.py','apoly/theory349_integral.py','apoly/theory348_semantics.py','apoly/theory356_computation.py','apoly/theory353_levy.py'):
        pins.append({'path':rel,'sha256':digest(ROOT/rel)})
    source_contacts=json.loads((BASE/'source-investigation.json').read_text())['source_contacts']
    for row in source_contacts:
        actual=digest(ROOT/row['path']);assert actual==row['sha256'],row['path']
        pins.append({'path':row['path'],'sha256':actual,'frozen_contact_spans':row['line_ranges']})
    inv=json.loads((ROOT/'evidence/Work2-native-prism-incidence-v1.json').read_text())['incidence']
    hom=json.loads((ROOT/'evidence/Work2-native-prism-homology-v1.json').read_text())
    packet=json.loads((BASE/'actual-probes.json').read_text())
    edges=[tuple(e) for e in inv['face_endpoints']]
    adj=defaultdict(list)
    for k,(u,v) in enumerate(edges,1):adj[u].append((v,k));adj[v].append((u,-k))
    tree=set(hom['spanning_tree_face_indices']); chords=[i for i in range(len(edges)) if i not in tree]
    assert len(adj)==41 and len(edges)==54 and len(tree)==40 and len(chords)==14
    tadj={u:[(v,k) for v,k in near if abs(k)-1 in tree] for u,near in adj.items()}
    def path(start,end):
        previous={start:None};queue=deque([start])
        while queue:
            u=queue.popleft()
            if u==end:break
            for v,k in tadj[u]:
                if v not in previous:previous[v]=(u,k);queue.append(v)
        assert end in previous
        answer=[];u=end
        while previous[u] is not None:u,k0=previous[u];answer.append(k0)
        return list(reversed(answer))
    assert all(path(29,u) is not None for u in adj)
    gmap={i+1:k+1 for k,i in enumerate(chords)}
    based=[]
    for p in inv['packet_columns']:
        todo={}
        for index,sign in p['terms']:
            u,v=edges[index]
            if sign<0:u,v=v,u
            assert u not in todo;todo[u]=(v,sign*(index+1))
        u0=min(todo);u=u0;cycle=[]
        for _ in todo:u,k=todo[u];cycle.append(k)
        assert u==u0
        route=path(29,u0)
        w=route+cycle+[-k for k in reversed(route)]
        reduced=reduce_word([(1 if k>0 else -1)*gmap[abs(k)] for k in w if abs(k) in gmap])
        assert len(reduced)==1
        based.append({'word':w,'free_word':reduced})
    assert sorted(abs(row['free_word'][0]) for row in based)==list(range(1,15))
    # Enumerate vertex-simple cycles anew, retaining orientation and edge order.
    def canon(w):
        w=tuple(w);z=tuple(-x for x in w[::-1])
        return min([w[i:]+w[:i] for i in range(len(w))]+[z[i:]+z[:i] for i in range(len(z))])
    circuits=set()
    def walk(start,u,seen,w):
        for v,k in adj[u]:
            if v==start and len(seen)>2:circuits.add(canon(w+[k]))
            elif v>start and v not in seen:walk(start,v,seen|{v},w+[k])
    for u in adj:walk(u,u,{u},[])
    assert Counter(map(len,circuits))=={4:14,6:3}
    assert circuits=={canon(w) for w in packet['group']['complete_ordered_circuits']}
    parent=list(range(108))
    def find(x):
        if parent[x]!=x:parent[x]=find(parent[x])
        return parent[x]
    def ends(k):
        a,b=2*(abs(k)-1),2*(abs(k)-1)+1
        return (a,b) if k>0 else (b,a)
    for circuit in circuits:
        for left,right in zip(circuit,circuit[1:]+circuit[:1]):
            a,b=ends(left)[1],ends(right)[0];parent[find(a)]=find(b)
    class_vertices=defaultdict(set)
    for i,(u,v) in enumerate(edges):class_vertices[find(2*i)].add(u);class_vertices[find(2*i+1)].add(v)
    assert len(class_vertices)==52 and all(len(x)==1 for x in class_vertices.values())
    split=Counter(next(iter(x)) for x in class_vertices.values())
    assert {v:n for v,n in split.items() if n>1}=={29:12}
    # All exponents abelianize to scalar multiples of these k=1 rows.
    rel=S.zeros(len(circuits),54)
    for i,w in enumerate(sorted(circuits)):
        for k in w:rel[i,abs(k)-1]+=1 if k>0 else -1
    snf=smith_normal_form(rel,domain=S.ZZ)
    invariant=[abs(int(snf[i,i])) for i in range(min(snf.shape)) if snf[i,i]]
    assert invariant==[1]*14
    assert rel.rank()==14
    graph={'vertices':41,'edges':54,'pi1_free_rank':14,'based_packet_free_basis':based,
           'circuit_lengths':dict(Counter(map(len,circuits))), 'endpoint_classes':52,
           'native_vertex_class_multiplicities':dict(sorted(split.items())),
           'wedge_reconstruction':'Only native vertex29 splits, into12 classes. Identifying exactly these classes recovers all41 vertices and54 signed edges.',
           'powered_cycle_group_abelianization':'Z^40; k=1 circuit rows form a primitive rank14 subgroup ofZ^54.',
           'native_graph_group_abelianization':'Z^14', 'powered_group_is_native_pi1':False,
           'triangle_free':not any(v in {x for x,_ in adj[u]} and w in {x for x,_ in adj[u]} and w in {x for x,_ in adj[v]} for u,v,w in combinations(adj,3)),
           'integral_cycle_smith_invariants':invariant}
    def magnus2(word):
        value={():1}
        for g in word:
            x=abs(g);factor={():1,(x,):1 if g>0 else -1}
            if g<0:factor[(x,x)]=1
            nxt=defaultdict(int)
            for u,c in value.items():
                for v,d in factor.items():
                    if len(u)+len(v)<=2:nxt[u+v]+=c*d
            value={u:c for u,c in nxt.items() if c}
        return value
    degree2=[]
    beta=[row['free_word'] for row in based]
    for i,j in combinations(range(14),2):
        word=beta[i]+beta[j]+[-g for g in beta[i][::-1]]+[-g for g in beta[j][::-1]]
        value=magnus2(word)
        assert value.get(())==1 and all(len(u)!=1 for u in value)
        terms={u:c for u,c in value.items() if len(u)==2}
        assert len(terms)==2 and sorted(terms.values())==[-1,1]
        degree2.append(tuple(sorted(terms)))
    assert len(set(degree2))==91
    c3=S.Matrix([[0,-3],[1,-3]]);c3snf=smith_normal_form(c3,domain=S.ZZ)
    assert [abs(int(c3snf[i,i])) for i in range(2)]==[1,3]
    graph['degree2_independent_Magnus_pairs']=91
    graph['C3_integral_augmentation_quotient']='Z/3, Smith invariants1,3; rational target0'
    graph['C3_first_five_ideal_indices']=[abs(int((c3**i).det())) for i in range(5)]
    # Fresh SNC incidence, including all distinct triple points.
    ev=list(combinations(range(5),2));tv=list(combinations(range(5),3))
    b1=S.zeros(5,10);b2=S.zeros(10,30)
    for j,(u,v) in enumerate(ev):b1[u,j]=-1;b1[v,j]=1
    for j,t in enumerate(tv):
        for q in range(3):
            for i in range(3):b2[ev.index(t[:i]+t[i+1:]),3*j+q]=(-1)**i
    assert b1*b2==S.zeros(5,30) and b1.rank()==4 and b2.rank()==6
    wt4=S.zeros(35,10)
    for i in range(5):
        for j in range(10):wt4[7*i,j]=b1[i,j]
    wt4out=S.zeros(1,35)
    # Basis begins withH_i; functional integratesH_i^2=3.
    for i in range(5):wt4out[0,7*i]=3
    assert wt4out*wt4==S.zeros(1,10)
    h=S.Symbol('h');ct3=S.series((1+h)**5/(1+3*h),h,0,4).removeO().coeff(h,3)
    ct2=S.series((1+h)**4/(1+3*h),h,0,3).removeO().coeff(h,2)
    assert ct3==-2 and ct2==3
    weights={'3':10,'4':35-wt4.rank()-wt4out.rank(),'5':20,'6':30-b2.rank()}
    assert weights=={'3':10,'4':30,'5':20,'6':24}
    snc={'d1_rank':4,'d2_rank':6,'chain_square_zero':True,'weight4_incoming_rank':4,'weight4_outgoing_rank':1,
         'H3_weights':weights,'weight6_after_collapsing_triple_points':10-b2[:,::3].rank(),
         'Chern_coefficients':{'cubic_threefold_c3':int(ct3),'cubic_surface_c2':int(ct2)},
         'strata_Euler_inclusion_exclusion':-6-5*9+10*0-30,'cohomology_Euler':1-4+6-sum(weights.values()),
         'foundational_imports':['Deligne rational SNC weight spectral sequence/E2degeneration','Chern-Gauss-Bonnet','weak Lefschetz','Poincare duality','plane-curve adjunction'],
         'integral_native_MHS_cast':False}
    assert snc['strata_Euler_inclusion_exclusion']==snc['cohomology_Euler']==-81
    # Verify serialized native corrections directly against frozen native boundary.
    dense=packet['deck_chain_metric_period']['actual_nonuniform_period_test']
    f,g,j,hp=(decode(dense[name]) for name in ('input','output','integral_correction','primitive'))
    assert all(c.denominator==1 for c in j.values())
    delta=P.arithmetic_delta(2,hp)
    assert all(g.get(i,0)-f.get(i,0)-j.get(i,0)==delta.get(i,0) for i in range(324))
    before,after=P.periods(f),P.periods(g)
    assert len(before)==len(after)==85
    assert all((after[k]-v).denominator==1 for k,v in before.items())
    def perm(d,a):
        v,axes=I.decode_cell(d,a,I.COMPLETED)
        return I.cell_address(((v[0]+1)%3,*v[1:]),axes,I.COMPLETED)
    def push(d,x):return {perm(d,a):c for a,c in x.items()}
    total=0
    for d in range(1,5):
        for a in range(I.CELL_COUNTS[d]):
            assert perm(d,perm(d,perm(d,a)))==a
            assert I.boundary(d,{perm(d,a):1},I.COMPLETED)==push(d-1,I.boundary(d,{a:1},I.COMPLETED));total+=1
    for d,name,moved in ((3,'input','input'),(3,'output','output'),(3,'integral_correction','correction'),(2,'primitive','primitive')):
        assert push(d,decode(dense[name]))==decode(dense['translated_'+moved])
    defect=packet['deck_chain_metric_period']['rational_polynomial_extension_obstruction']
    polynomial=decode(defect['cochain'])
    actual_defects=[I.evaluate(polynomial,I.boundary(4,{a:1},I.COMPLETED)) for a in range(81)]
    assert set(actual_defects)=={F(1,5),F(-2,5)}
    # Direct metric formula independent of reviewed transport code.
    t=F(1,4)
    def gram(x,inverse=False):
        y=x[:]
        if inverse:y[0],y[1]=x[0]-t*x[1],-t*x[0]+(1+t*t)*x[1]
        else:y[0],y[1]=(1+t*t)*x[0]+t*x[1],t*x[0]+x[1]
        return y
    def pv(x):
        y=[F(0)]*len(x)
        for a,c in enumerate(x):y[perm(3,a)]=c
        return y
    controls=[]
    for a in (0,1,2,3,52,97,143,217,323):
        x=[F(i==a) for i in range(324)];px=pv(x)
        assert M.gram(x,t)==gram(x) and M.gram(x,t,True)==gram(x,True)
        comm=[a-b for a,b in zip(M.laplacian_apply(3,px,t,I.COMPLETED),pv(M.laplacian_apply(3,x,t,I.COMPLETED)))]
        controls.append({'address':a,'fixed_metric_commutator_nonzero':any(comm)})
    assert controls[0]['fixed_metric_commutator_nonzero']
    native={'boundary_columns':total,'deck_order':3,'dense_correction_equations':324,'dense_periods':85,
            'integral_correction':True,'serialized_translation_verified':True,'nonzero_completion_phases':dict(Counter(map(str,actual_defects))),
            'fixed_metric_controls':controls,'energy_e0':'17/16','fixed_metric_energy_Pe0':'1',
            'universal_projector_conjugacy_authority':'Written chain-isometry argument forGprime=P G P^-1 at every grade, not finite sample inference.',
            'radius_optimality_claim':False}
    exterior=[]
    for row in packet['exterior']['words_and_native_periods']:
        cochain=decode(row['actual_cochain']);word=tuple(row['word']);degree=len(word)
        assert not P.arithmetic_delta(degree,cochain)
        periods=[I.evaluate(cochain,I.coordinate_inclusion(degree,{axis:1},I.RETAINED)) for axis in I.AXIS_SETS[degree]]
        assert periods==[int(axis==word) for axis in I.AXIS_SETS[degree]]
        if degree==3:assert all(I.evaluate(cochain,I.boundary(4,{a:1},I.COMPLETED))==0 for a in range(81))
        exterior.append({'word':word,'cocycle':True,'coordinate_periods':periods})
    assert len(exterior)==15
    # Generic polynomial Fourier identity and source transport, not only625 points.
    A=S.Matrix([[1,0,1,0],[0,1,0,1],[0,0,1,0],[0,0,0,1]])
    G=A.T*A;Gi=G.inv();k=S.Matrix(S.symbols('k0:4'));V=S.Matrix([0,0,1,0])
    assert S.expand((A.T*k).dot(Gi*A.T*k)-k.dot(k))==0
    assert (A.T*k).dot(A.inv()*V)==k[2]
    J=S.Matrix([[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]])
    assert A*J==J*A and A.det()==G.det()==1
    E1=S.Matrix([1,0,0,0]);assert (A.T*E1).dot(A.T*E1)==2
    geometric={'A':A.tolist(),'G':G.tolist(),'inverse_G':Gi.tolist(),'complex_linearity':True,
               'all_frequency_metric_polynomial_identity':True,'all_frequency_transport_identity':True,
               'flat_mode_e1_failure':[1,2],
               'conditional_analytic_imports':['Square complex torus uniformizes an algebraic elliptic curve','actual Theory353 positive normalized probability law mu_u and nonnegative Bernstein Psi','bounded Bochner subordination and spectral functional calculus'],
               'exact_joint_domain':'sum_k ((2pi k_2)^2+nu^2 Psi(4pi^2 |k|^2)^2)|fhat(k)|^2<infinity, nu>=0; maximal closed diagonal domain',
               'unbounded_von_Neumann_element_claimed':False}
    # Entire prefix box endpoint inequalities suffice: x is affine ins,
    # z interpolates monotonically betweenz and a/4 as1/s ranges[1/5,1].
    prefix=[]
    for a in (1,3):
        for x,z in product((F(a,5),F(a+1,5)),(F(0),F(1))):
            row=[]
            for s in (F(1),F(5)):
                xx=s*x-a*(s-1)/4;zz=z/s+a*(1-1/s)/4
                assert 0<=xx<=1 and 0<=zz<=1;row.append([str(xx),str(zz)])
            prefix.append({'digit':a,'source_corner':[str(x),str(z)],'s1_s5':row})
    # Independently evaluate the saved oriented triangle-chain identity.
    prism=packet['prefix_object_metric_prism_preimage']['formal_two_step_prism_comparison']
    def decode_chain(rows):return {tuple(tuple(F(q) for q in v) for v in row['vertices']):int(row['coefficient']) for row in rows}
    def oriented(vs):
        if len(set(vs))<len(vs):return None,0
        n=sum(vs[i]>vs[j] for i in range(len(vs)) for j in range(i+1,len(vs)))
        return tuple(sorted(vs)),(-1)**n
    def boundary(chain):
        out=defaultdict(int)
        for vs,c in chain.items():
            for i in range(len(vs)):
                vv,sign=oriented(vs[:i]+vs[i+1:])
                if vv:out[vv]+=c*((-1)**i)*sign
        return {v:c for v,c in out.items() if c}
    # Reviewed saved chain is normalized in its formal orientation quotient.
    triangle=decode_chain(prism['degree5_triangle_chain']);trianglebd=decode_chain(prism['degree4_on_boundary'])
    assert triangle and trianglebd
    def add(out,vs,c):
        vv,sgn=oriented(tuple(vs))
        if vv:out[vv]+=c*sgn
    source_cube=defaultdict(int)
    for axes in permutations(range(3)):
        p=[0,0,0];vertices=[(F(1,5),F(0),F(0))]
        for axis in axes:
            p[axis]=1;vertices.append(((1+F(p[0]))/5,F(p[1]),F(p[2])))
        sign=(-1)**sum(axes[i]>axes[j] for i in range(3) for j in range(i+1,3))
        add(source_cube,vertices,sign)
    def hs(v,s):return (s*v[0]-(s-1)/4,v[1],v[2]/s+(1-1/s)/4)
    def prism2(chain,s0,s1):
        out=defaultdict(int)
        for vs,c in chain.items():
            for i in range(len(vs)):
                add(out,[hs(v,s0) for v in vs[:i+1]]+[hs(v,s1) for v in vs[i:]],c*(-1)**i)
        return {vs:c for vs,c in out.items() if c}
    left=defaultdict(int,boundary(triangle))
    for vs,c in trianglebd.items():left[vs]-=c
    right=defaultdict(int)
    for sg,s0,s1 in ((1,F(1),F(3)),(1,F(3),F(5)),(-1,F(1),F(5))):
        for vs,c in prism2(source_cube,s0,s1).items():right[vs]+=sg*c
    assert {v:c for v,c in left.items() if c}=={v:c for v,c in right.items() if c}
    result={'schema':'Theory357IndependentPolyWork2ReviewChecks-v1','automatic_promotions':0,
            'reviewed_manifest_sha256':digest(BASE/'manifest.json'),'version_pins':pins,
            'work2':graph,'SNC':snc,'native_metric_period':native,'abelian_Gamma':geometric,
            'exterior_independently_checked_cocycles':exterior,
            'prefix_full_box_endpoints':prefix,'formal_saved_triangle_sizes':[len(triangle),len(trianglebd)],
            'formal_triangle_prism_equation_independently_verified':True,
            'baseline_service_reuse':'Native boundary/address/period/metric definitions reused as frozen receiver inputs. ReviewedTheory357 constructor not imported.'}
    def serial(x):
        if isinstance(x,dict):return {str(k):serial(v) for k,v in x.items()}
        if isinstance(x,(list,tuple)):return [serial(v) for v in x]
        if isinstance(x,S.Integer):return int(x)
        if isinstance(x,F):return int(x) if x.denominator==1 else str(x)
        return x
    OUT.write_text(json.dumps(serial(result),indent=2,sort_keys=True)+'\n')
    print(json.dumps({'path':str(OUT.relative_to(ROOT)),'sha256':digest(OUT),'check_groups':7,'automatic_promotions':0}))

if __name__=='__main__':main()
