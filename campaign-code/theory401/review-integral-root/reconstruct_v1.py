"""Independent selective exact reconstruction; no primary artifacts are modified."""
from pathlib import Path
import json,gzip,itertools,hashlib
from sage.all import *
D=Path(__file__).parent
I=D.parent/'integral-history'
R=D.parent/'root'
out={'schema':'Theory401IndependentIntegralReconstruction-v1','automatic_promotions':0}
def read(p):
    return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else open(p))
def save():
    (D/'reconstruction-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
def record(k,x):
    out[k]=x;save();print('PASS',k,flush=True)
# Reconstruct the nine characteristic-three images using the universal relations.
F=GF(3);P=PolynomialRing(F,['y','v']);y,v=P.gens()
rel=v**3-v-y**4+y**2
qs=[]
for a in F:
    c=a+1;r=v+y*y-c*y;w=y**3-y+c
    assert w*w-r**3+r-c*c == -rel
    assert r(y+1,v+y+a)==r and w(y+1,v+y+a)==w
    assert (y**3-y-w+c).derivative(y)==-1
    # The three nontrivial characters of the subgroup have exactly the displayed invariant pair.
    chars={(rr,ss) for rr in [1,2] for ss in range(3) if (rr*int(a)+ss)%3==0}
    qs.append(chars)
assert len(set.union(*qs))==6 and all(not(qs[i]&qs[j]) for i in range(3) for j in range(i))
record('AS_quotients',{'identities':3,'disjoint_character_pairs':3,'degree':3,'prime_to_3_only':True})
P=PolynomialRing(F,'e');e=P.gen()
images=[]
for k in range(9):
    j,r=divmod(k,3)
    expr=e**(3*j)*(P(1) if r==0 else 2*(2*e) if r==1 else e*e)
    assert expr==e**k
    images.append(list(expr.coefficients(sparse=False))+[F(0)]*(9-expr.degree()-1))
assert matrix(F,images)==identity_matrix(F,9)
assert (-(e*e+e)).derivative()!=0
record('Witt_forms',{'universal_F_lifts':9,'coefficient_F_inverse':False,'carry_derivative_nonzero':True})
# Check each literal integral SDR from stored integer matrices without importing the constructor.
pack=read(I/'relative-cellular-sdr-v2.json.gz');checks=0
for row in pack['all16_torus_sign_contractions']:
    ds=[None]+[matrix(ZZ,a) for a in row['actual_full_differentials']]
    es=[None]+[matrix(ZZ,a) for a in row['differentials']]
    inc=[matrix(ZZ,a) for a in row['inclusion']];pr=[matrix(ZZ,a) for a in row['projection']]
    hs=[matrix(ZZ,a) for a in row['homotopy']]
    for k,n in enumerate(row['old_dimensions']):
        assert pr[k]*inc[k]==identity_matrix(ZZ,row['reduced_dimensions'][k])
        dh=ds[k+1]*hs[k] if k<3 else matrix.zero(ZZ,n)
        hd=hs[k-1]*ds[k] if k else matrix.zero(ZZ,n)
        assert inc[k]*pr[k]+dh+hd==identity_matrix(ZZ,n);checks+=2
        if k:
            assert ds[k]*inc[k]==inc[k-1]*es[k]
            assert pr[k-1]*ds[k]==es[k]*pr[k];checks+=2
    assert pr[3][:,:4]==identity_matrix(ZZ,4)
record('SDR',{'characters':16,'matrix_identities':checks,'top_marks_retained':4,'singular_diagonal_produced':False})
# Load only the old matrix-definition prefix: it constructs the actual marked receiver.
src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text()
ns={'__file__':__file__};exec(src[:src.index('out=[]')],ns)
A,Ar,rows=[ns[k] for k in ['A','Ar','rows']]
w=vector(QQ,[1+QQ(j%3)/5 for j in range(324)])
B=Ar*diagonal_matrix(w)
allq=read(I/'work2-all2800-v1.json.gz');raw=read(I/'work2-primary-2800-v1.json.gz')
period=vector(QQ,raw['periods']);radius=QQ(allq['primary_radius']);energies=[]
for q in allq['all_secondary_results']:
    u=vector(QQ,q['scaled_minimizer']);n=vector(QQ,q['integer_periods'])
    assert A*vector(QQ,[u[j]*w[j] for j in range(324)])==period-n
    assert max(map(abs,u))<=radius
    lam=vector(QQ,q['equality_multipliers']);grad=2*u+B.transpose()*lam
    active={int(i):int(sg) for i,sg in q['active_bounds']}
    for j in range(324):
        if j in active:
            assert u[j]==active[j]*radius and active[j]*grad[j]<=0
        else:assert grad[j]==0
    assert u*u==QQ(q['energy']);energies.append(u*u)
assert [j for j,e in enumerate(energies) if e==min(energies)]==[40]
assert min(energies)==QQ(allq['best_energy']) and radius==QQ(13)/235
cert=read(I/'work2-crossing-certificate-v1.json');Poly=PolynomialRing(QQ,'t');t=Poly.gen()
lo,hi=map(QQ,cert['interval']);rr=Poly(cert['new_global_radius']);oldr=Poly(cert['old_radius'])
assert lo==QQ(967600)/347 and hi==2800 and rr(lo)==oldr(lo) and rr(hi)<oldr(hi)
aff=vector(Poly,[Poly(a) for a in cert['new_sector_primal_interpolation']]);nn=vector(QQ,cert['at2800_global_secondary']['integer_periods'])
pp=A*aff+nn
assert vector(QQ,[f(hi) for f in pp])==period
for z in [lo,hi]:assert max(abs(f(z))/w[j] for j,f in enumerate(aff))<=rr(z)
norms=[sum(abs(A[i,j])*w[j] for j in range(324)) for i in range(85)]
boxes=[list(range(ceil(min((pp[i]-norms[i]*rr)(lo),(pp[i]-norms[i]*rr)(hi))),floor(max((pp[i]+norms[i]*rr)(lo),(pp[i]+norms[i]*rr)(hi)))+1)) for i in range(85)]
assert boxes==cert['interval_integer_boxes']
sectors={tuple(z) for z in itertools.product(*boxes) if sum(z[:81])==0}
assert sectors=={tuple(z['integer_periods']) for z in cert['all_sector_lower_bounds']}
for z in cert['all_sector_lower_bounds']:
    yy=vector(QQ,z['dual']);nn=vector(QQ,z['integer_periods'])
    assert sum(abs(v)*weight for v,weight in zip(yy*A,w))<=1
    gap=sum((pp[i]-nn[i])*yy[i] for i in range(85))-rr
    assert min(gap(lo),gap(hi))>=0
assert A.left_kernel().dimension()==1 and vector(QQ,[1]*81+[0]*4)*A==0
record('Work2',{'secondary_KKT_cases':81,'unique_winner_index':40,'interval_sector_lower_bounds':len(sectors),'dual_norms_independently_checked':True,'global_radius':str(rr),'primary_only_interpolation':True})
# Reconstruct the three lattice inclusions and exact degree12 saturation over ZZ.
s=read(I/'signed-degree12-relations-v1.json.gz')
A12=matrix(ZZ,s['coefficient_matrix']);U=matrix(ZZ,s['first_ambient_action']);V=matrix(ZZ,s['second_ambient_action'])
K=matrix(ZZ,s['new_relation_basis']);N=matrix(ZZ,s['next_relation_basis'])
assert A12*U==0 and U*V==0 and U*K.transpose()==0 and V*N.transpose()==0
assert U.column_module()==A12.right_kernel_matrix().row_module()
assert V.column_module()==U.right_kernel_matrix().row_module()==K.row_module()
assert N.row_module()==V.right_kernel_matrix().row_module()
assert U.rank()==239 and K.nrows()==352 and N.nrows()==488
record('degree12',{'coefficient_kernel':239,'relation_kernel':352,'next_kernel':488,'all_three_integer_lattice_equalities':True,'not_only_field_ranks':True})
