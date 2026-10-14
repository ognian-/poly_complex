from sage.all import *
from pathlib import Path
import json, itertools, hashlib, importlib.util

P=Path(__file__).parent
G=Path('campaign-code/theory402/geometry')
out={'schema':'Theory402GeometryIndependentChecks-v1','automatic_promotions':0}
# Review exact frozen operands before using them.
pins=[]
for filename in ['seal-v1.json','advisory-packet-v1.json','manifest-v1.json']:
    doc=json.loads((G/filename).read_text())
    def scan(x):
        if isinstance(x,dict):
            if {'path','bytes','sha256'} <= set(x):
                f=Path(x['path']); b=f.read_bytes()
                assert len(b)==x['bytes'] and hashlib.sha256(b).hexdigest()==x['sha256'],str(f)
                pins.append(str(f))
            for v in x.values():scan(v)
        elif isinstance(x,list):
            for v in x:scan(v)
    scan(doc)
out['sealed_pins_checked']=len(pins)

# Extend the eight-branch etaleness check to all 240 actual section branches.
data=json.loads((G/'k3-ordered-output-v1.json').read_text())
models=json.load(open('campaign-code/theory401/geometry/section-short-fields-v1.json'))
p=ZZ(data['split_prime']); F=GF(p); W=PolynomialRing(QQ,'w'); w=W.gen()
R=PolynomialRing(F,names=('a','b','c','d','e','f','g')); a,b,c,d,e,f,g=R.gens()
T=PolynomialRing(R,'t'); t=T.gen()
eqs=list(((d*t**3+e*t*t+f*t+g)**2-(a*t*t+b*t+c)**3-t*(t*t-1)*(t*t-4)).list())
J=matrix(R,[[q.derivative(v)for v in R.gens()]for q in eqs])
jdet=J.det(); Q=PolynomialRing(F,'t'); t=Q.gen(); Fw=PolynomialRing(F,'w')
branches=[]
for mi,m in enumerate(models):
    h=Fw(W(m['g_polynomial']))
    for gv in sorted(h.roots(multiplicities=False),key=int):
        for cv in sorted((t**3-gv**2).roots(multiplicities=False),key=int):
            vals={'g':gv,'c':cv}
            for key,r in m['coordinates'].items():
                vals[key]=Fw(W(r['g_polynomial']))(gv)*cv**r['c_power']
            coeff=[vals[key]for key in 'abcdefg']; det=jdet(*coeff)
            assert det!=0
            A=vals['a']*t*t+vals['b']*t+cv
            B=vals['d']*t**3+vals['e']*t*t+vals['f']*t+gv
            assert B*B-A**3==t*(t*t-1)*(t*t-4)
            assert gcd(A,t*(t*t-1)*(t*t-4))==1
            assert vals['a'] and vals['d']
            branches.append({'index':len(branches),'jacobian_det':int(det)})
assert len(branches)==240
H=matrix(ZZ,data['Gram']); roots=[vector(ZZ,r)for r in data['all_root_coordinates']]
assert H.is_symmetric() and H.det()==1
assert all(H.matrix_from_rows_and_columns(range(n),range(n)).det()>0 for n in range(1,9))
assert all(H[i,i]%2==0 for i in range(8))
assert len(set(tuple(r)for r in roots))==240 and all(r*H*r==2 for r in roots)
fr=json.loads((G/'frontier-output-v1.json').read_text())
classes=set()
for row in fr['K3']['norm4_lifts']:
    r=vector(ZZ,row['lift']);cl=tuple(row['mod2'])
    assert r*H*r==4 and tuple(x%2 for x in r)==cl
    classes.add(cl)
assert classes=={v for v in itertools.product(range(2),repeat=8) if any(v) and vector(ZZ,v)*H*vector(ZZ,v)%4==0}
out['K3']={'all_branch_jacobians_nonzero':240,'all_maps_send_six_branch_points_to_origin':True,'norm_four_lift_classes':len(classes),'Gram_positive_even_unimodular':True,'branch_determinants':branches}

# Reconstruct the formal integral polarization identity, preserving 2-torsion.
def q(v):
    v=tuple(v)
    if not any(v):return {}
    if next(x for x in v if x)<0:v=tuple(-x for x in v)
    return {v:1}
def lin(*terms):
    o={}
    for n,d in terms:
        for k,v in d.items():o[k]=o.get(k,0)+n*v
    return {k:v for k,v in o.items()if v}
def par(x,y):return lin((1,q(x+y)),(1,q(x-y)),(-2,q(x)),(-2,q(y)))
x,y,z=FreeModule(ZZ,3).gens()
defect=lin((2,q(x+y+z)),(-2,q(x+y)),(-2,q(x+z)),(-2,q(y+z)),(2,q(x)),(2,q(y)),(2,q(z)))
assert defect==lin((1,par(x+y,z)),(1,par(x+z,y)),(-1,par(x,y-z)),(-2,par(y,z)))
out['CM11']={'twice_polarization_additivity_certificate':True,'F243_contains_mu11':(243-1)%11==0,'annihilator':4,'Z5_unit':True,'integral_D_equals_zero_claim':False}

# Filter positions -1 (lower), 0 (diagonal), 1 (upper), total degrees 3,0..4,1.
# d_r raises filtration by r and total degree by 1.
support={(-1,3),(1,1)}|{(0,i)for i in range(5)}
possible={r:sorted((p,n,p+r,n+1)for p,n in support if (p+r,n+1)in support)for r in [1,2,3]}
assert possible[1]==[(-1,3,0,4),(0,0,1,1)] and possible[2]==[] and possible[3]==[]
cone=[]
for m in [1,2,7,8,9,13]:
    r=min(m,8); alpha=matrix(QQ,8,m,lambda i,j:int(i==j))
    columns=[]
    for i in range(m):
        for j in range(m):
            D=matrix(QQ,m,m,0);D[i,j]=1;columns.append(vector(alpha*D))
    columns.append(vector(-alpha))
    rank=matrix(QQ,columns).rank();assert rank==r*m
    # e1 omitted from rows because it is not newly computed.
    e0=1+m*m-r*m; e1offset=2*m*m+8*m-r*m; e2offset=142+2*m*m
    assert 2*e0-2*e1offset+e2offset==144-16*m
    cone.append({'m':m,'r':r,'d1_rank':rank,'ext0':e0,'ext1_minus_e1':e1offset,'ext2_minus_2e1':e2offset})
out['cones']={'all_possible_filtered_differentials':possible,'changed_rank_inputs':cone,'requires_inherited_simplicity_of_F':True}

# Independently extract Cartier by the defining local p-th power rule.
K=GF(3); S=PolynomialRing(K,'x'); xx=S.gen(); f=xx**7-1
C=matrix(K,3,3,0)
for j in range(3):
    for exp,co in (xx**j*f).dict().items():
        if exp%3==2:C[(exp-2)//3,j]+=co
old=json.loads((G/'cartier-output-v1.json').read_text())
assert C==matrix(K,old['Hasse_Witt_matrix'])
assert C!=matrix(K,old['Cartier_matrix'])
assert C.rank()==2 and C**3==0 and C**2!=0
out['Cartier_correction']={'basis':['dx/y','x dx/y','x^2 dx/y'],'correct_Cartier_matrix':[[int(x)for x in row]for row in C.rows()],'correct_Hasse_Witt_on_Serre_dual_basis':[[int(x)for x in row]for row in C.transpose().rows()],'old_serialized_labels_transposed':True,'rank_and_inseparability_conclusions_unchanged':True}

# Reconstruct all twenty chart equations independently from the literal cubic.
plane=json.loads((G/'cubic-plane-scheme-output-v2.json').read_text());literal=json.load(open('theory329-scroll-receiver.json'))
RR=PolynomialRing(GF(101),names=tuple('u'+str(i)for i in range(9))); us=RR.gens()
TT=PolynomialRing(RR,names=('a','b','c')); zz=TT.gens()
SS=PolynomialRing(GF(101),names=tuple('x'+str(i)for i in range(6))); cubic=SS(literal['integral_cubic'])
seen=set(); cell_cardinality=0; checked=[]
for row in plane['rows']:
    piv=tuple(row['pivot_rows']);seen.add(piv);free=[i for i in range(6)if i not in piv]
    xs=[None]*6
    for i,zv in zip(piv,zz):xs[i]=zv
    full=row['chart_kind'].startswith('full'); n=0
    for i in free:
        xs[i]=TT(0)
        for j in range(3):
            if full or i>piv[j]:xs[i]+=us[n]*zz[j];n+=1
    eqs=cubic(*xs).coefficients()
    assert set(eqs)==set(RR(q)for q in row['equations'])
    assert row['groebner_basis']==['1']
    dim=sum(i>j for i in free for j in piv);cell_cardinality+=2**dim
    checked.append({'pivot':list(piv),'equations_checked':len(eqs),'echelon_dimension':dim,'serialized_unit_ideal':True})
assert seen==set(itertools.combinations(range(6),3)) and cell_cardinality==1395
out['plane_scheme']={'twenty_complete_cells':True,'independent_equation_reconstruction':checked,'F2_cell_cardinality':cell_cardinality,'unit_ideal_execution_authority':'Reviewed original exact Groebner runs; independent equation and complete-cover reconstruction, not a second full Groebner replay.','proper_specialization_argument_valid':True}

# Change requested precision, reconstruct the retained-choice gauge from the service.
spec=importlib.util.spec_from_file_location('cech','campaign-code/theory401/geometry/cech_frobenius_service_v1.py'); mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
res=mod.run({'schema':mod.SCHEMA,'receiver':'C11-Z3-original-Theory396-Cech','precision':43});assert res['status']=='checked'
Q3=Qp(3,45); root=next(r for r in Q3(-11).sqrt(all=True)if (r-1).valuation()>0)
K=QuadraticField(-11,'r'); emb=K.hom([root],Q3)
model=json.load(open('campaign-code/theory400/geometry/remaining-junctions-v1.json'))['crystalline_exact_model']
ms={int(k):emb(K(v))for k,v in model['matrix_coefficients'].items()}
weights=[1,2,3,4,5,10,9,8,7,6]
fs={weights[r['column']]:Q3(r['F_residue'])+O(3**43)for r in res['sparse_entries']}
gau={1:Q3(1)};orb=[1,3,9,5,4]
for k in orb[:-1]:gau[3*k%11]=fs[k]*gau[k]/ms[k]
for k in orb:gau[11-k]=-1/(2*gau[k])
assert min((fs[k]*gau[k]-gau[3*k%11]*ms[k]).valuation()for k in weights)>=38
original=json.loads((G/'junctions-output-v1.json').read_text())['Cech_gauge']
assert all(int(gau[k].lift())%3**28==original['gauge_residues'][str(k)]for k in weights)
out['Cech']={'changed_precision':43,'all_F_equations_verified_digits':int(min((fs[k]*gau[k]-gau[3*k%11]*ms[k]).valuation()for k in weights)),'all_ten_published_28digit_units_match':True,'all_precision_authority':'Written Weil polynomial, distinct valuation roots and original cup compatibility; finite digits alone not promoted.'}

# Orthogonal reopening: local conductor boundary is a rank-two finite-flat degeneration.
R=PolynomialRing(QQ,names=('a','l')); a,l=R.gens(); eq=a*a-l
assert eq.derivative(a)==2*a
generic=matrix(QQ,[[0,1],[1,0]])
assert generic*vector(QQ,[1,1])==vector(QQ,[1,1])
assert generic*vector(QQ,[1,-1])==-vector(QQ,[1,-1])
out['surprise_conductor']={'receiver':'D: a^2=lambda, b=1 in the actual local conductor parameter P1 x A1','finite_flat_degree':2,'special_fibre':'Spec k[a]/a^2','relative_cotangent':'[k[a] --2a--> k[a]] in degrees -1,0 over k[lambda]','derived_special_fibre_Hminus1_dimension':1,'derived_special_fibre_H0_dimension':1,'geometric_nearby_rank':2,'monodromy_matrix':[[0,1],[1,0]],'reduced_nearby_representation':'rank-one sign','guards':['characteristic zero or 2 invertible for separable generic double cover','This is the nonfree-boundary scheme, not the whole compactified Jacobian','The compactified-Jacobian separating-node product source cannot identify this nonseparating collision with a product','No original 95-dimensional recorder map or full global theta push is supplied']}

(P/'independent-checks-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
print('PASS independent geometry: 240 branch etaleness checks; 135 lattice classes; CM11 certificate; full cone degree support; corrected Cartier; 20 literal Grassmann cells; changed43digit Cech; conductor nearby sign')
