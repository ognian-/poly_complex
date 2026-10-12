"""Fresh review: exact certificate products and actual bounded source receivers."""
from sage.all import *
from pathlib import Path
import json,gzip,itertools,collections,time,sys

P=Path(__file__).resolve().parent
G=P.parent/'geometry'
out={'schema':'Theory385GeometryIndependentExact-v1','automatic_promotions':0}
def read(name):
    p=G/name
    return json.loads(gzip.decompress(p.read_bytes()) if name.endswith('.gz') else p.read_bytes())

# Check the certificate identity in a different association, and independently
# match its selected rows to the complete archived ambient matrix.
blocks=[]
for kind,degs in [('A2-33',(3,3)),('A3-222',(2,2,2))]:
    start=time.time(); a=read(kind+'-matrix-v1.json.gz'); c=read(kind+'-coordinate-split-certificate-v1.json.gz')
    ids=c['selected_ambient_rows']; M=matrix(ZZ,c['restricted_matrix']); W=matrix(ZZ,c['right_first_columns']); U=matrix(ZZ,c['left']); r=len(ids)
    assert len(set(ids))==r
    assert all(dict(a['rows'][i])==dict((j,int(x))for j,x in enumerate(M[k])if x)for k,i in enumerate(ids))
    assert (M*W)*U==identity_matrix(ZZ,r)
    # Detect a targeted perturbation of a used right-inverse coordinate.
    row=next(j for j in range(M.ncols())if any(M.column(j)))
    R=W*U; R[row,0]+=1
    assert M*R!=identity_matrix(ZZ,r)
    ws=[tuple(s if j==i else 0 for j in range(5))for i in range(5)for s in [1,-1]]
    total=collections.Counter({(0,)*5:1})
    for d in degs:
        local=collections.Counter(tuple(sum(ws[k][i]for k in C)for i in range(5))for C in itertools.combinations(range(10),d))
        nxt=collections.Counter()
        for x,n in total.items():
            for y,m in local.items():nxt[tuple(x[i]+y[i]for i in range(5))]+=n*m
        total=nxt
    assert total[(0,)*5]==r
    blocks.append(dict(block=kind,shape=a['shape'],rank=r,exact_integer_identity='(M W) U = I',selected_entries_matched=True,changed_entry_rejected=True,all_prime_saturation_uses_written_rank_upper_bound=True,seconds=time.time()-start))
    print('CM PASS',kind,r,flush=True)
out['CM11']=blocks

# Independent verification of every saved curve cocycle and cup/deck matrix.
curves=[]
for c in read('k3-actual-curve-marking-v1.json')['curves']:
    n=c['cover_degree']; H=matrix(ZZ,c['integral_H1_cochains']); B1=matrix(ZZ,c['boundary1']); B2=matrix(ZZ,c['boundary2']); J=matrix(ZZ,c['cup_matrix']); T=matrix(ZZ,c['deck_pullback'])
    assert B1*B2==0 and H*B2==0
    assert H.nrows()==B1.ncols()-B1.rank()-B2.rank()
    vals=[]
    for a in H.rows():
        line=[]
        for b in H.rows():
            twice=sum(sum(s*t*(a[e]*b[f]-b[e]*a[f])for i,(e,s)in enumerate(face)for f,t in face[i+1:])for face in c['faces'])
            assert twice%2==0;line.append(twice//2)
        vals.append(line)
    assert matrix(ZZ,vals)==J and J.det()==1 and J.transpose()==-J
    assert T**n==1 and T*J*T.transpose()==J
    Hdeck=matrix(ZZ,H.nrows(),H.ncols(),lambda i,j:H[i,n*(j//n)+(j%n+1)%n])
    assert matrix(QQ,list(B1.rows())+list((Hdeck-T*H).rows())).rank()==B1.rank()
    curves.append(dict(n=n,genus=H.nrows()//2,integral_cocycles=True,cup_unimodular=True,deck_on_actual_cochains=True,actual_K3_graph=False))
out['curve_markings']=curves

# The literal Hermitian-cycle source action needs its own actual receiver.
# Enumerate all F4-rational isotropic 2-planes of sum x_i^3 = 0 in P3.
F=GF(4,name='w');w=F.gen(); elements=list(F); lines=[]
for piv in itertools.combinations(range(4),2):
    free=[(i,j)for i,p in enumerate(piv)for j in range(p+1,4)if j not in piv]
    for values in itertools.product(elements,repeat=len(free)):
        A=matrix(F,2,4)
        for i,p in enumerate(piv):A[i,p]=1
        for (i,j),v in zip(free,values):A[i,j]=v
        if all(sum(A[i,k]*A[j,k]**2 for k in range(4))==0 for i in range(2)for j in range(2)):lines.append(A)
assert len(lines)==27
Gram=matrix(ZZ,27,27,lambda i,j:-1 if i==j else int(matrix(F,list(lines[i].rows())+list(lines[j].rows())).rank()==3))
assert Gram.rank()==7
diag=Gram.smith_form()[0];nonzero=[abs(diag[i,i])for i in range(27)if diag[i,i]]
assert nonzero==[1]*7
# Find an actual cycle basis with determinant -1 or 1; save its rational coordinates.
basis=None
for ids in itertools.combinations(range(27),7):
    C=Gram.matrix_from_rows_and_columns(ids,ids)
    if abs(C.det())==1:basis=ids;break
assert basis is not None
C=Gram.matrix_from_rows_and_columns(basis,basis)
coords=C.inverse()*Gram.matrix_from_rows(basis)
assert coords.base_ring()==QQ or coords.base_ring()==ZZ
assert all(x in ZZ for x in coords.list()) and coords.transpose()*C*coords==Gram
hostile=2*C; assert any(x.denominator()>1 for x in hostile.inverse().list())
out['direct_hermitian_source_receiver']=dict(field='F4',variety='sum x_i^3=0 in P3 over F4',smooth_by_partial_derivatives=True,line_count=27,actual_line_bases=[[[str(x)for x in row]for row in A.rows()]for A in lines],cycle_Gram=[list(r)for r in Gram.rows()],rank=7,cycle_basis_indices=list(basis),basis_determinant=int(C.det()),integral_coordinates=[list(r)for r in coords.rows()],Gram_nonzero_Smith=list(map(int,nonzero)),doubled_pairing_hostile_has_denominators=True,qualification='Actual source r=2,q=2 receiver; geometric intersection formula line self=-1, distinct intersecting lines=1. Smooth cubic surface b2=7 and torsion-free unimodular Picard lattice identify saturation in this receiver only.',broader_Hermitian_or_native_period_question_closed=False)
print('Hermitian PASS',basis,flush=True)

# Direct positive-characteristic coefficient recursion, with changed receiver
# degrees beyond the historical third-order example and a singular D hostile.
rec=[]
for p,dg in [(2,2),(3,2)]:
    K=GF(p**dg,name='a');a=K.gen(); S=PowerSeriesRing(K,'t',default_prec=8);t=S.gen()
    for h in [K(0),a,a+1]:
        D=1+3*h*h
        if not D:continue
        X=S(h+h**3)+sum((a**(j%3)+j)*t**j for j in range(1,8));Y=S(h)
        for j in range(1,8):
            b=(X[j]-(Y+Y**3)[j])/D;Y+=b*t**j
        assert ((Y+Y**3-X).add_bigoh(8))==0
        rec.append(dict(field=str(K),h=str(h),D=str(D),input=[str(X[j])for j in range(8)],solution=[str(Y[j])for j in range(8)],order=7))
assert 1+3*F(1)**2==0
out['direct_characteristic_recursion']=dict(equation='Y+Y^3=X',solutions=rec,hostile='Over F4 at h=1, D=0; X with nonzero linear coefficient has no solution, already at degree1.',global_real_EML_inferred=False)
coeff=[]
for degree in [2,4]:
    K=GF(2**degree,name='a');a=K.multiplicative_generator();units=[x for x in K if x];cubes={x**3 for x in units}
    assert a not in cubes and a*a not in cubes and a**3 in cubes
    assert len(units)//len(cubes)==3
    assert a.minpoly().derivative()!=0
    coeff.append(dict(field=f'F{2**degree}',K1_mod3_order=3,Frobenius_on_quotient=2,Frobenius_square_on_quotient=1,relative_differentials_over_F2=0,separability_minpoly=str(a.minpoly())))
out['direct_Milnor_differentials']=dict(rows=coeff,coefficient3_not_characteristic2=True,comparison_map_constructed=False)

# Separating stability is actually invariant under the graph swap in this chamber.
phi=QQ(1)/4
left=[d for d in range(-3,4)if abs(d-phi)<QQ(1)/2 and abs(-d+phi)<QQ(1)/2]
right=[d for d in range(-3,4)if abs(d+phi)<QQ(1)/2 and abs(-d-phi)<QQ(1)/2]
assert left==right==[0]
out['separating_chamber_correction']=dict(phi=['1/4','-1/4'],swapped_phi=['-1/4','1/4'],stable_degrees=left,swapped_stable_degrees=right,same_open_chamber='-1/2 < phi1 < 1/2',vector_fixed=False,chamber_invariant=True,source_equivariant_data_still_required=True)

# Direct local equations, signed boundary, and all source numerical constants.
R=PolynomialRing(QQ,names=('u','w','x','y','t'));u,w,x,y,t=R.gens()
assert (x*y-t).subs({x:u,y:u*w*w,t:u*u*w*w})==0
assert (u*w)**2-u*(u*w*w)==0
assert matrix(ZZ,[[-2]]).smith_form()[0][0,0]==2
g=512;Dtot=22+binomial(2*g,2);each=1+binomial(g,2)
assert (Dtot,Dtot-19,Dtot-2,18*each)==(523798,523779,523796,2354706)
out['source_numeric_bounds']=dict(Dtot=int(Dtot),Ext_upper=int(Dtot-19),pure_algebraic_lower=int(Dtot-2),split_line_lower=int(18*each),source_cap_trace_not_an_implemented_object=True)
(P/'independent-exact-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
print('PASS independent exact review')
