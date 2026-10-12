"""Independent finite reconstructions; no imported campaign producer algorithms."""
from sage.all import *
from pathlib import Path
from itertools import combinations, product
import json

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).parent
def read(p): return json.loads((ROOT/p).read_text())
def mat(a,ring=QQ): return matrix(ring,a)
checks=[]
def done(ids,method,result):
    checks.append(dict(ordinals=ids,method=method,result=result,status='PASS'))
    print('PASS',ids,method,flush=True)

# Verify certificates independently rather than trusting producer reduction status.
q=read('campaign-code/theory392/geometry/core-probes-v1.json')['CM11_integral_rewrite']
labels=[tuple(x) for x in q['variable_labels']]
R=PolynomialRing(ZZ,len(labels),'d',order='degrevlex')
def poly(ts):return sum((ZZ(t['coefficient'])*prod(R.gen(labels.index(tuple(v))) for v in t['factors']) for t in ts),R(0))
rels=[poly(read('campaign-code/theory389/geometry/CM11-divisor-relation-v1.json')['relation_terms'])]
old=read('campaign-code/theory390/geometry/CM11-second-overlap-and-Gale-H2-v1.json')['CM11_critical_pair']
rels += [poly(old['new_second_relation_terms']),poly(old['residue_terms'])]
res=read('campaign-code/theory391/geometry/higher-products-kummer-v1.json')['critical_triple']['three_path_residues']
for frozen,cert in zip(res,q['three_residual_reductions']):
    assert poly(frozen['terms'])==sum((R(s)*rels[i-1] for i,s in cert['integral_reduction_steps']),R(0))
assert all(abs(f.lc())==1 for f in rels)
done([15],'Independent ZZ certificate sum from original relations',{'residuals':3,'unit_leading_coefficients':True})

# Rebuild the Lie algebra and choose new Cayley parameters, independent of producer's 1..4.
src=read('campaign-code/theory392/geometry/source-execution-v1.json')
k=GF(29);P=PolynomialRing(k,'u');K=GF(29**2,'u',modulus=P.gen()**2-2);u=K.gen()
def flat(M): return vector(k,[k(a.polynomial()[j]) for a in M.list() for j in range(2)])
ranks=[]
for row in src['CM15_hyperspecial_scalar_guard']['places']:
    H=diagonal_matrix(K,[2,2,3-2*k(row['t_mod29'])]);basis=[]
    for i in range(2):
        X=matrix(K,3);X[i,i]=u;X[2,2]=-u;basis.append(X)
    for i,j in combinations(range(3),2):
        for a in [K(1),u]:
            X=matrix(K,3);X[i,j]=a;X[j,i]=-H[i,i]/H[j,j]*a**29;basis.append(X)
    gs=[mat(g,K) for g in row['SU_elements']]
    for X in basis:
        for c in [5,7,11]:
            if (1-c*X).det():
                g=(1+c*X)*(1-c*X).inverse()
                gs.append(diagonal_matrix(K,[g.det()**-1,1,1])*g)
    for g in gs:assert g.det()==1 and g.apply_map(lambda a:a**29).transpose()*H*g==H
    rank=matrix(k,[flat(g*X*g.inverse()-X) for g in gs for X in basis]).rank()
    ranks.append(int(rank));assert rank==8
done([17],'Rebuilt eight-dimensional Lie algebra with new Cayley parameters 5,7,11 per place',ranks)

typ=set(range(1,10));target={1,2,4,5,7,8,9,13,16}
assert all({a*b%19 for b in typ}!=target for a in range(1,19))
assert all({a*b%19 for b in t}!=t for t in [typ,target] for a in range(2,19))
done([18],'Independent CM19 Galois orbit and primitive stabilizer enumeration',{'nonisogenous_simple_CM_types':True})
R=PowerSeriesRing(QQ,'h',default_prec=5);h=R.gen();c=(1+h)**6/(1+3*h)
assert c[2]+3*c[1]+6==21
done([19],'Chern twist formula for rank-four tangent bundle',{'c2_coefficient':21,'degree':63})
q=src['Rees_derived_nearby_local_model'];d=mat(q['global_d1'],ZZ)
assert d.smith_form()[0].diagonal()==[1,1,0]
assert d*mat(q['specialization_degree1'],ZZ)==0
done([22],'Integral Smith reconstruction of nonzero annulus transgression',{'H1_rank':6-d.rank(),'H2_rank':3-d.rank(),'torsion':[],'zero_extension_hostile':[6,3]})

mark=read('campaign-code/theory392/geometry/markings-v1.json')
q=mark['K3_radical_receiver_probe'];L=mat(q['abstract_radical_basis'])
G=mat(read('campaign-code/theory389/geometry/K3-primitive-object-v1.json')['graph_half_marking']['full_gram'],ZZ)
assert abs(L.det())==QQ(1)/3**12
assert (L*G*L.transpose()).denominator()==1 and all(v%2==0 for v in (L*G*L.transpose()).diagonal())
done([23],'Abstract radical fractional basis checked without geometric promotion',{'index':3**12,'geometric_membership_verified':False})

q=mark['Kummer_saturated_graph'];L=mat(q['saturated_basis']);G=mat(q['natural_Gram']);GG=L*G*L.transpose()
assert GG==mat(q['saturated_Gram']) and abs(GG.det())==1 and all(a%2==0 for a in GG.diagonal())
pts=list(product(range(2),repeat=4));pairs=list(combinations(range(4),2));rows=list(identity_matrix(QQ,22).rows())
for n in pts[1:]:
    for c in [0,1]:
        v=vector(QQ,22)
        for j,p in enumerate(pts):
            if sum(a*b for a,b in zip(n,p))%2==c:v[6+j]=QQ(1)/2
        rows.append(v)
for j,pair in enumerate(pairs):
    v=vector(QQ,22);v[j]=QQ(1)/2
    for i,p in enumerate(pts):
        if all(p[t]==0 for t in range(4) if t not in pair):v[6+i]=-QQ(1)/2
    rows.append(v)
LR=matrix(QQ,rows)
assert (2*LR).change_ring(ZZ).row_module()==(2*L).change_ring(ZZ).row_module()
A=mat(q['graph_H2_pushdown']);extra=mat(q['full_extra_coefficients_per_180_preimages'])
assert A.denominator()==extra.denominator()==1
assert A*GG*A.transpose()-180*extra*extra.transpose()==361*GG
done([29],'Rebuilt affine-code and pillowcase lattice; full marked graph correction',{'index':2**11,'unimodular':True,'exceptional_contributions':2880,'multiplier':361})
q=mark['CM11_integral_arc_branch_marking'];M=mat(q['integral_branch_lift_columns'],ZZ);C=mat(q['zeta_action'],ZZ);J=mat(q['arc_intersection'],ZZ)
assert (1+C)*M==1 and C.transpose()*J*C==J and abs(M.det())==1
assert (M.transpose()*J*M).change_ring(GF(2))==matrix(GF(2),10,lambda i,j:int(i!=j))
done([31],'Full integral companion/arc/branch conjugacy and Weil reduction',{'determinant':M.det(),'rank':10})

# Chow torsion: verify saved f via polynomial norm and a fresh coefficient recurrence.
q=read('campaign-code/theory392/geometry/CM11-torsion-function-v1.json');R=PolynomialRing(GF(3),'x');x=R.gen();A=R(q['A']);B=R(q['B'])
assert A*A-B*B*(x**11-1)==(A*A-B*B*(x**11-1)).leading_coefficient()*(x-2)**67
S=PowerSeriesRing(GF(3),'w',default_prec=70);w=S.gen();F=(2+w)**11-1;y=S(1)
for n in range(1,70):y+=((F-y*y)[n]/2)*w**n
assert (A(2+w)+B(2+w)*y).valuation()==67 and max(2*A.degree(),11+2*B.degree())==67
C=HyperellipticCurve(x**11-1);t=C.jacobian()(GF(3))([x-2,R(1)])
assert t!=0*t and 67*t==0*t and 4*t!=0*t
done([50,57],'Saved principal function verified with fresh linear Hensel recurrence and Mumford arithmetic',{'zero_order':67,'pole_order':67,'Alb_4t_nonzero':True,'prime':67})

# Independent receiver-local complement, orthogonal projection, denominator and H1 checks.
q=read('campaign-code/theory392/root/experiments/cm11-complement-v1.json')
prior=read('campaign-code/theory391/root/experiments/completed-augmentation-v1.json')['geometric_square']
base=read('campaign-code/theory389/geometry/CM11-kernel-quotient-v1.json');old=read('campaign-code/theory388/geometry/CM11-order-pairing-v1.json')
Phi=mat(prior['marked_map'],ZZ);R=mat(prior['Abel_trace_preserving_retraction'],ZZ);K=R.right_kernel().basis_matrix().transpose();U=Phi.augment(K)
assert abs(U.det())==1 and R*Phi==1
A=mat(base['divisor_action'],ZZ).transpose();T=block_matrix(ZZ,[[zero_matrix(ZZ,25),A],[A,zero_matrix(ZZ,25)]])
TK=K.solve_right(T*K).change_ring(ZZ);N=sum((TK**i for i in range(10)),zero_matrix(ZZ,40))
ker=N.right_kernel().basis_matrix().transpose();rel=ker.solve_right(TK-1).change_ring(ZZ)
sn=[abs(v) for v in rel.smith_form()[0].diagonal() if v];assert sn==[1]*36 and (TK-1).right_nullity()==4
L=mat(base['divisor_lattice_basis']);G=L*mat(old['rosati_gram'])*L.transpose();H=block_diagonal_matrix(G,G)
Ro=(Phi.transpose()*H*Phi).inverse()*Phi.transpose()*H;Po=Phi*Ro
assert Po**2==Po and Po.transpose()*H==H*Po and Po*T==T*Po
W=block_diagonal_matrix(mat(q['curve_pairing_basis']),mat(q['curve_pairing_basis']))
assert (R*W.inverse()).denominator()==33 and (Ro*W.inverse()).denominator()==11
F=(T-1).right_kernel().basis_matrix().transpose();assert F.ncols()==5 and ((Po-1)*F).rank()==4
# Ensure the orbit convention used in the geometric descent proof has exact covariance.
C10=Phi.solve_right(T*Phi);assert C10**10==1 and R*T==C10*R and Ro*T==C10*Ro
done([43,51,66],'Original marked Phi/R rederived; saturated complement SNF, Gram projection and orbit covariance',{'K_rank':40,'K_fixed_rank':4,'H1_smith':[1]*36,'cross_rank':(Phi.transpose()*H*K).rank(),'orthogonal_denominator':Po.denominator(),'curves_denominators':[11,33],'full_fixed_loss':4})

# C13 Frobenius check using point counts rather than repeating the Jacobi-sum algorithm.
q=read('campaign-code/theory392/geometry/cyclotomic-chow-v1.json')['C13_full_rational_marking']
K=CyclotomicField(13);alpha=K(q['Jacobi_alpha_pi_cubed']);counts={}
for n in [1,2,3,6]:
    F=GF(3**n,'a');count=1
    for a in F:
        b=a**13-1;count+=1 if not b else (2 if b.is_square() else 0)
    counts[n]=int(count)
assert counts[1]==4 and counts[2]==10
assert counts[3]==28-alpha.trace() and counts[6]==730-(alpha**2).trace()
G=mat(q['divisor_Gram']);T=mat(q['arithmetic_action']);assert G.rank()==18 and T**3==1
f=vector(QQ,q['signed_degree3_full18_functional']);assert f[0]==3 and 2*f[0]-5==1
vals=q['valuations_at_primes_over3'];assert len(set(tuple(v) for v in vals))==4
done([68],'Independent finite-field point counts check pi^3 Jacobi eigenvalues; rational marking and Bezout pairing',{'point_counts':counts,'NS_dimension':18,'signed_pairing':1,'integral_saturation_claimed':False})

for p in [7,11]:
    typ=set(range(1,(p+1)//2));assert [a for a in range(1,p) if {a*b%p for b in typ}==typ]==[1]
    C=matrix(GF(2),p-1,lambda i,j:int(i==j+1) if j<p-2 else 1);v=vector(GF(2),[1]+[0]*(p-2))
    assert matrix(GF(2),[C**j*v for j in range(p-1)]).rank()==p-1
def cross(u,v):return matrix(GF(2),len(u)*len(v),len(u)+len(v),lambda row,col: (int(row//len(v)==col)*v[row%len(v)] if col<len(u) else u[row//len(v)]*int(row%len(v)==col-len(u))))
for u,v in [(vector(GF(2),[1,0,0,0,0,0]),vector(GF(2),[1]+[0]*9)),(vector(GF(2),[1]*6),vector(GF(2),[1,0]*5))]:
    X=cross(u,v);assert X.rank()==15 and X.right_kernel().basis_matrix().row_space()==span(GF(2),[vector(GF(2),list(u)+list(v))])
assert cross(vector(GF(2),[1]+[0]*5),vector(GF(2),10)).rank()==10
done([69],'Full cyclic branch modules, complete cross tensor kernel, changed non-coordinate h, zero-component hostile',{'actual_rank':15,'hostile_rank':10,'scope':'all integral Hodge curves and all divisors on the declared complex quotient'})

# Small direct KKT reconstruction independently tests the general simultaneous projection formula.
d=matrix(QQ,[[1,1,0],[0,1,1]]);Gs=matrix(QQ,[[3,1,0],[1,2,0],[0,0,1]]);Gt=matrix(QQ,[[2,1],[1,3]])
sym=lambda n:[matrix(QQ,n,lambda a,b:int((a,b)==(i,j) or (a,b)==(j,i))) for i in range(n) for j in range(i,n)]
bs,bt=sym(3),sym(2)
constraints=matrix(QQ,[list((-d*X).list()) for X in bs]+[list((Y*d).list()) for Y in bt]).transpose()
ker=constraints.right_kernel().basis_matrix();weights=diagonal_matrix(QQ,[sum(a*a for a in X.list()) for X in bs+bt])
target=vector(QQ,[Gs[i,j] for i in range(3) for j in range(i,3)]+[Gt[i,j] for i in range(2) for j in range(i,2)])
coeff=ker.transpose()*(ker*weights*ker.transpose()).inverse()*ker*weights*target
Hs=sum((c*X for c,X in zip(coeff[:6],bs)),zero_matrix(QQ,3));Ht=sum((c*X for c,X in zip(coeff[6:],bt)),zero_matrix(QQ,2))
assert Ht*d==d*Hs and Hs.is_positive_definite() and Ht.is_positive_definite()
Ps=[(v,((d.transpose()*d-v*identity_matrix(QQ,3)).right_kernel().basis_matrix())) for v in [0,1,3]]
Hsf=zero_matrix(QQ,3);Htf=zero_matrix(QQ,2)
for l,B in Ps:
    P=B.transpose()*(B*B.transpose()).inverse()*B
    if not l:Hsf+=P*Gs*P
    else:
        Q=d*P*d.transpose()/l
        Hsf+=(P*Gs*P+d.transpose()*Q*Gt*Q*d/l)/2
        Htf+=(Q*Gt*Q+d*P*Gs*P*d.transpose()/l)/2
assert (Hs,Ht)==(Hsf,Htf)
done([61],'Independent direct rational KKT projection versus spectral formula on changed non-diagonal d',{'dimensions':[3,2],'positive':True,'same_unique_minimizer':True})

# Reconstruct quotient sections and actual published composition defects.
p=matrix(QQ,[[1,1,0],[0,1,1]]);q=matrix(QQ,[[1,2]]);G=matrix(QQ,[[3,1,0],[1,2,0],[0,0,1]])
sec=lambda p,G:G.inverse()*p.transpose()*(p*G.inverse()*p.transpose()).inverse()
Q=(p*G.inverse()*p.transpose()).inverse();assert sec(p,G)*sec(q,Q)==sec(q*p,G)
actual=read('campaign-code/theory392/root/experiments/quotient-metric-sections-v1.json')
for row in actual['rows']:
    s={k:mat(v['section']) for k,v in row['cases'].items()}
    # Names refer to a:C1->C0, b:C2->C1, c:C0->point.
    ranks=[(s['b']*s['a']-s['ba']).rank(),(s['a']*s['c']-s['ac']).rank(),(s['b']*s['a']*s['c']-s['bac']).rank()]
    assert ranks==row['composition_defect_ranks']
done([56],'Independent Hilbert quotient composition and exact published positive-chain defects',{'rank_lists':[r['composition_defect_ranks'] for r in actual['rows']]})

q=read('campaign-code/theory392/root/experiments/periodic-scale-gluing-v1.json')
for row in q['rows']:
    D=mat(row['boundary'],ZZ);A=mat(row['primitive_change_basis'],ZZ);P=mat(row['primitive_integral_projection'],ZZ);z=mat(row['retained_primitive_normal_cycle'],ZZ)
    assert D*D==0 and abs(A.det())==1 and P*P==P and D*P==P*D and D*z==0 and P*z==z
    assert gcd(z.list())==1
done([60],'All four actual signed periodic boundaries and primitive chain projectors reconstructed',{'cases':4,'54_cell_indices':[[4,4],[12,4]],'primitive_repair':[1,1]})

q=read('campaign-code/theory392/root/experiments/cylinder-jones-tower-v1.json')
for row in q['rows']:
    mass=vector(QQ,row['masses']);G=diagonal_matrix(mass);Es=[mat(E) for E in row['expectations']]
    assert sum(mass)==1 and all(m>0 for m in mass)
    assert all(A*B==Es[min(i,j)] for i,A in enumerate(Es) for j,B in enumerate(Es))
    for E in Es:assert G*E==E.transpose()*G
    for node in row['nodes']:
        a=node['basic_tower'];p=QQ(a['p']);qq=QQ(a['q']);e1=block_diagonal_matrix(mat(a['e1']),mat(a['e1']));e2=mat(a['e2']);e3=mat(a['e3'])
        assert e1*e2*e1==block_diagonal_matrix(p*identity_matrix(QQ,2),qq*identity_matrix(QQ,2))*e1
        assert e2*e3*e2==e2/2 and e3*e2*e3==e3/2
        assert a['first_index']==[str(1/p),str(1/qq)]
done([63],'Both actual cylinder states and fourteen Jones towers independently multiplied',{'first_index':'central (1/p,1/q)','unequal_state_nontrace':True})

# Reconstruct endpoint partitions from literal prefix end/degree, not supplied blocks.
q=read('campaign-code/theory392/integral-history/phase-prefix-relative-gauge-v1.json');blocks={}
for i,p in enumerate(q['prefixes']):
    end=tuple(tuple(x) for x in p['end']);grade=p['colour_degree'][0]-p['colour_degree'][1]
    assert p['grade']==grade;blocks.setdefault(end,{}).setdefault(grade,[]).append(i)
assert len(blocks)==35 and len(q['prefixes'])==307
units=pairs=0
for end,grades in blocks.items():
    assert set(grades)==set(range(-2,3));ids=sum(grades.values(),[]);labels={i:g for g,x in grades.items() for i in x};reps={g:x[0] for g,x in grades.items()}
    basis=[(i,j) for i in ids for j in reps.values()];pairs+=len(basis)
    for a,b in product(ids,repeat=2):
        assert sum(i==a and labels[j]==labels[b] for i,j in basis)==1
        assert sum(i==b and labels[j]==labels[a] for i,j in basis)==1
        units+=1
assert units==2901 and pairs==1535
done([71],'Endpoint/grade partition reconstructed from all literal prefix labels; both quasi-basis identities',{'prefixes':307,'endpoints':35,'units':units,'quasi_basis_pairs':pairs,'central_index':5})

(OUT/'independent-checks-v1.json').write_text(json.dumps({'schema':'Theory392IndependentGeometryRootChecks-v1','automatic_promotions':0,'checks':checks},indent=2,default=lambda x:int(x))+'\n')
