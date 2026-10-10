"""Independent bounded review of frozen Theory373 geometry evidence.

Reads stored tree witnesses; never searches beyond a submitted bound. Polynomial
substitution is in characteristic-zero quotient number fields, unlike producer
carry reduction. Full affine digit sets are reconstructed with Sage linear algebra.
"""
import pathlib,json,gzip,hashlib,itertools,math,datetime,os
from sage.all import *
P=pathlib.Path(__file__).parent
os.chdir(P.parents[2])
G=P.parent/'geometry'
def read(p):
    p=pathlib.Path(p);b=p.read_bytes()
    return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
    p=pathlib.Path(p);b=p.read_bytes()
    return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def canon(v):return json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':'))
results={}

# An independent cyclotomic realization checks original coefficients, not signs.
Z=PolynomialRing(QQ,'z');z=Z.gen();E=NumberField(cyclotomic_polynomial(15),'zeta');zeta=E.gen()
t=zeta+zeta**-1;delta=zeta-zeta**-1;bar=E.hom([zeta**-1],E)
A=t+1;B=2*t-1;C=2*t-3;x=t**3-t*t-4*t+3;u=t*t-6;v=3*t**3-11*t+1
assert t**4-t**3-4*t*t+4*t+1==0
assert x*x+C*(4-t*t)==A and u*u+C*v*v==A*B
old=read('campaign-code/theory372/geometry/CM15-principal3-surface-and-both-switch-inputs-v1.json')
original={a['label']:sum(E(c)*t**i for i,c in enumerate(a['coefficient_vector']))for a in old['theta_line_coefficients']}
assert original=={1:-A*B*C,6:-A*B,5:-B*C,2:-B,4:-E(1),3:-C}
mats=[matrix(E,[[x,delta],[C*delta,x]]),matrix(E,[[-C*v,u],[u,v]])]
pair=[]
for labels,M in zip([(1,6,5,2),(1,6,4,3)],mats):
    source=diagonal_matrix(E,[original[i]for i in labels[:2]])
    target=diagonal_matrix(E,[original[i]for i in labels[2:]])
    assert M.apply_map(bar).transpose()*target*M==source
    inverse_den=int(lcm(c.denominator()for a in M.inverse().list()for c in a))
    index=int(abs(M.det().norm()))
    pair.append(dict(labels=labels,exact=True,integral_entries=all(c.denominator()==1 for a in M.list()for c in a),inverse_denominator=inverse_den,index=index,wrong_transpose_nonzero=bool(M.transpose()*target*M-source)))
assert [r['inverse_denominator']for r in pair]==[5,155]
assert [r['index']for r in pair]==[25,24025]
results['original_pair_isometries']=pair

# Integral push/pull and both polarizations in the retained marking.
j=read(G/'C5-actual-Jacobian-Symn-Abel-Jacobi-v1.json');Q=matrix(ZZ,j['Q_H1']);Tr=matrix(ZZ,j['T_H1']);J5=matrix(ZZ,j['principal_polarization_Gram'])
J15=matrix(ZZ,14,14)
for i in range(13):J15[i,i+1]=1;J15[i+1,i]=-1
assert Q*Tr==3*identity_matrix(ZZ,4)
assert Tr.transpose()*J15*Tr==3*J5
assert J5.det()==1 and Tr[:4,:]==identity_matrix(ZZ,4)
results['q5_marked_lattice']={'push_pull':3,'principal_type':[1,1],'embedded_type':[3,3],'primitive_transfer_minor':1}

# The finite local tree check is necessary to adjudicate the newly extended death.
# All residuals are computed directly in the field pi^e=2(u+v*pi).
receiver=read('theory329-scroll-receiver.json');R=PolynomialRing(QQ,6,names=['x'+str(i)for i in range(6)])
F=R(receiver['integral_cubic']);seed=read('campaign-code/theory369/review/geometry/corrected-Grassmann-successor-seeds-v1.json')['all_full_chart_lifts'][2]
positions=[tuple(p)for p in seed['all_nine_positions']]
base=GF(2);J=matrix(base,seed['firstorder_jacobian']);kernel=J.right_kernel().basis()
assert len(positions)==9 and J.rank()==8 and len(kernel)==1
monos=sorted(set(tuple(sorted(z))for z in itertools.product(range(3),repeat=3)))
tot={'residual_coefficients':0,'parents':0,'children':0,'dead':0};out=[]
def field_residual(series,L,pi,W=None):
    if W is None: entries=[[sum(L(a)*pi**k for k,a in enumerate(s))for s in row]for row in series]
    else: entries=[[sum((L(a[0])+L(a[1])*W)*pi**k for k,a in enumerate(s))for s in row]for row in series]
    S=PolynomialRing(L,3,names=['r0','r1','r2']);gs=S.gens()
    cols=[sum(entries[i][c]*gs[i]for i in range(3))for c in range(6)]
    f=sum(L(c)*prod(cols[i]**a for i,a in enumerate(exp))for exp,c in F.dict().items())
    return [f.monomial_coefficient(prod(gs[i]for i in m))for m in monos]
def integral_2(a):return all(c.denominator()%2 for c in a)
def flat_pair(a):return [QQ(c)for b in a for c in b]
def check_tree(row,initial,quadratic=False):
    e=row['e'];unit=row.get('u',1);linear=row.get('v',0)
    H=PolynomialRing(QQ,'h');h=H.gen()
    if quadratic:
        K=NumberField(h*h+h+1,'w');W=K.gen();H=PolynomialRing(K,'h');h=H.gen();L=K.extension(h**e-2,'pi');pi=L.gen();W=L(W);residue=GF(4,'ww');ww=residue.gen();JJ=matrix(residue,seed['firstorder_jacobian']);ker=JJ.right_kernel().basis()
    else:
        L=NumberField(h**e-2*(unit+linear*h),'pi');pi=L.gen();W=None;residue=base;JJ=J;ker=kernel
    states=initial;levels=[]
    for lev in row['levels']:
        N=lev['exponent'];pred=[];dead=0
        assert len(states)==lev['input_states']
        for s in states:
            cs=field_residual(s,L,pi,W);qs=[c/pi**(N-1)for c in cs]
            for q in qs:
                assert integral_2(flat_pair(q))if quadratic else integral_2(q)
            if quadratic:
                rhs=vector(residue,[-(residue(q[0][0])+residue(q[0][1])*ww)for q in qs])
            else: rhs=vector(residue,[-residue(q[0])for q in qs])
            try:a=JJ.solve_right(rhs)
            except ValueError:dead+=1;tot['dead']+=1;continue
            for pars in itertools.product(list(residue),repeat=len(ker)):
                d=a+sum((b*v for b,v in zip(pars,ker)),vector(residue,9))
                child=json.loads(json.dumps(s))
                for (i,k),b in zip(positions,d):
                    while len(child[i][k])<N:child[i][k].append([0,0]if quadratic else 0)
                    if quadratic:
                        poly=list(b.polynomial());child[i][k][N-1]=[int(poly[0])if poly else 0,int(poly[1])if len(poly)>1 else 0]
                    else:child[i][k][N-1]=int(b)
                # Canonical comparison ignores padding beyond the active modulus.
                pred.append([[(c[:N]+[[0,0]if quadratic else 0]*(N-len(c[:N])))for c in rr]for rr in child])
                tot['children']+=1
            tot['parents']+=1
        stored=lev['all_series']if quadratic else lev['all_compatible_series']
        normalized=[[[c[:N]+[[0,0]if quadratic else 0]*(N-len(c[:N]))for c in rr]for rr in s]for s in stored]
        assert len(pred)==len(stored)==lev['compatible_states']
        if {canon(z)for z in pred}!={canon(z)for z in normalized}:
            print('MISMATCH',e,unit,linear,N,flush=True)
            print('PRED_ONLY',next(iter({canon(z)for z in pred}-{canon(z)for z in normalized})),flush=True)
            print('STORED_ONLY',next(iter({canon(z)for z in normalized}-{canon(z)for z in pred})),flush=True)
            raise AssertionError('Independent affine digit set differs from submitted set')
        for s in stored:
            cs=field_residual(s,L,pi,W)
            for c in cs:
                q=c/pi**N
                assert integral_2(flat_pair(q))if quadratic else integral_2(q)
                tot['residual_coefficients']+=1
        expected_dead=len(lev['failures'])if quadratic else lev['killed_states']
        assert dead==expected_dead
        levels.append([N,len(stored),dead]);states=stored
    return levels
packet=read(G/'full-continued-ramification-v1.json.gz');inherited=read(packet['necessary_terminal_input']['path'])['probe_rows']
for row in packet['probe_rows']:
    if row['kind']=='every-inherited-terminal':initial=inherited[row['input_row']]['levels'][-1]['all_compatible_series']
    else:initial=[[[[int(a)]for a in rr]for rr in seed['reduction_RREF']]]
    levels=check_tree(row,initial)
    assert not row['budget_stopped']and levels[-1][1]==0
    assert levels[-1][0]==(13 if row['e']==3 else 17)
    out.append(dict(kind=row['kind'],e=row['e'],u=row['u'],v=row['v'],input_count=len(initial),levels=levels))
    print('reviewed ramified',row['kind'],row['e'],row['u'],row['v'],flush=True)
results['ramified_trees']={'rows':out,'finite_only':True}
res=read(G/'unramified-quadratic-residue-v1.json.gz');out=[]
for row in res['rows']:
    initial=[[[[[int(a),0]]for a in rr]for rr in seed['reduction_RREF']]]
    levels=check_tree(row,initial,True)
    assert levels[-1][:2]==([7,64]if row['e']==3 else [9,256])
    out.append({'e':row['e'],'levels':levels})
    print('reviewed residue',row['e'],flush=True)
results['quadratic_residue_trees']={'rows':out,'finite_only':True,'coefficient_relation':'w^2+w+1=0 over Z2'}
results['tree_checks']=tot

# Exterior Pontryagin expansion and complex-oriented duality independently.
def wedge(a,b):
    if set(a)&set(b):return None,0
    return tuple(sorted(a+b)),(-1)**sum(i>j for i in a for j in b)
alpha={(2*i,2*i+1):1 for i in range(7)};power={():1}
for _ in range(5):
    nxt={}
    for a,c in power.items():
        for b,d in alpha.items():
            k,s=wedge(a,b)
            if s:nxt[k]=nxt.get(k,0)+s*c*d
    power=nxt
assert len(power)==21 and set(power.values())=={120}
dual={}
for s,vv in power.items():
    complement=tuple(i for i in range(14)if i not in s);_,sgn=wedge(s,complement);assert sgn==1;dual[complement]=vv//120
w5=read(G/'CM15-actual-effective-W5-theta-half-square-v1.json')
assert set(power)=={tuple(s)for s in w5['homology_supports']}
assert set(dual)=={tuple(s)for s in w5['cohomology_supports']}
results['W5_integral_Betti_class']={'supports':21,'generic_product_degree':120,'coefficient':1,'Chow_identity_asserted':False}

# Native homology projector: variance is not identified silently with cohomology.
np=read('campaign-code/theory373/root/primary-sources/native81-translation-projector-v1.json')
projector=matrix(QQ,np['projector_columns']).transpose()
assert projector*projector==projector and projector.rank()==4
assert projector[:,:80]==zero_matrix(QQ,84,80)
assert projector[80:,80:]==identity_matrix(QQ,4)
assert lcm(c.denominator()for c in projector.list())==3
assert matrix(GF(3),3*projector[:80,80:]).rank()==4
assert projector.transpose()*projector.transpose()==projector.transpose()
results['native_projector_interface']={'homology_rank':4,'homology_kernel_rank':80,'least_denominator':3,'boundary_mod3_rank':4,'cohomology_projector':'transpose in the explicitly dual integral basis','integral_equivariant_split':False,'native_ingress_changed':False}

results['inputs']=[pin(G/n)for n in ['seal-v2.json','supplement-seal-v1.json','CM15-explicit-both-switch-isometries-v1.json','full-continued-ramification-v1.json.gz','unramified-quadratic-residue-v1.json.gz','C5-actual-Jacobian-Symn-Abel-Jacobi-v1.json','CM15-actual-effective-W5-theta-half-square-v1.json']]
results['automatic_promotions']=0;results['status']='PASS';results['completed_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
(P/'independent-exact-checks-v1.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
print('PASS independent exact geometry review',flush=True)
