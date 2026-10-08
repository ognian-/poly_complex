"""Actual finite-field, Milnor-product and sphere-chart receivers.

Exact arithmetic and finite thickenings retain their geometric/source guards.
"""
from fractions import Fraction as Q
from math import gcd,isqrt
from itertools import product

def mul(a,b):
    v=0
    for i in range(2):
        if b>>i&1:v^=a<<i
    if v&4:v^=7
    return v
def rank(rows):
    a=[list(r)for r in rows];k=0
    for j in range(6):
        p=next((i for i in range(k,len(a))if a[i][j]),None)
        if p is None:continue
        a[k],a[p]=a[p],a[k];inv=next(x for x in range(1,4)if mul(a[k][j],x)==1)
        a[k]=[mul(x,inv)for x in a[k]]
        for i in range(len(a)):
            if i!=k:
                c=a[i][j];a[i]=[x^mul(c,y)for x,y in zip(a[i],a[k])]
        k+=1
        if k==len(a):break
    return k

def _zero(p):
    if type(p)is not dict or type(p.get('automatic_promotions'))is not int or p['automatic_promotions']!=0:raise ValueError('literal zero-promotion receiver required')

def hermitian(p):
    _zero(p)
    if set(p)!={'schema','automatic_promotions','field','receiver','planes','mode','thickness'}or p['schema']!='ActualHermitianFourfoldInput359'or p['field']!='F2[a]/(a^2+a+1)'or p['receiver']!='sum Z_i^3=0 in P5 over F4':raise ValueError('actual fixed Hermitian receiver operands required')
    planes=p['planes']
    if type(planes)is not list or len(planes)!=23:raise ValueError('23 literal marked planes required')
    for A in planes:
        if type(A)is not list or len(A)!=3 or any(type(r)is not list or len(r)!=6 or any(type(x)is not int or not 0<=x<4 for x in r)for r in A):raise ValueError('literal F4 rank3 frame required')
        if rank(A)!=3:raise ValueError('actual plane rank required')
        for x,y in product(A,repeat=2):
            h=0
            for a,b in zip(x,y):h^=mul(a,mul(b,b))
            if h:raise ValueError('full geometric Hermitian polynomial containment required')
    G=[[(1-(-2)**(6-rank(A+B)))//3 for B in planes]for A in planes]
    from sage.all import matrix,ZZ
    g=matrix(ZZ,G);D,U,V=g.smith_form();det=int(g.det())
    if g.rank()!=23:raise ValueError('independent marked cycle Gram required')
    assert U*g*V==D and abs(int(U.det()))==abs(int(V.det()))==1
    smith=[abs(int(D[i,i]))for i in range(23)]
    out=dict(accepted=True,output_sort='ActualHermitianFourfoldConstruction359',automatic_promotions=0,integral_intersection_gram=G,rank=23,determinant=det,smith=smith,source_betti_upper=23,source_betti_authority='written source-premised smooth cubic middle Betti formula; not finite-point count',possible_integral_overlattice_index_upper=isqrt(abs(det)),full_integral_saturation_claimed=False,characteristic_zero_comparison=False,native_benchmark_output=False)
    if p['mode']=='gram':
        if p['thickness']is not None:raise ValueError('no implicit thickness in gram mode')
    elif p['mode']=='finite-thickness':
        m=p['thickness']
        if type(m)is not int or not 1<=m<=8 or smith!=[1]*21+[2,2]:raise ValueError('actual21unit+2+2 Smith receiver and thickness1..8 required')
        q=2**m;kernels=[]
        for a,b in product((0,q//2),repeat=2):
            d=matrix(ZZ,23,1,[0]*21+[a,b]);x=V*d;kernels.append([int(x[i,0])%q for i in range(23)])
        assert len({tuple(x)for x in kernels})==4
        assert all(all(sum(G[i][j]*x[j]for j in range(23))%q==0 for i in range(23))for x in kernels)
        out.update(thickness=m,modulus=q,kernel_vectors=kernels,kernel_cardinality=4,cokernel_cardinality=4,left_basis=[list(map(int,r))for r in U.rows()],right_basis=[list(map(int,r))for r in V.rows()],smith_identity='U G V=D; cycle and dual basis changes distinct',reduction_of_kernel_to_previous_thickness_zero=True,declared_Z2_gram_kernel=0,infinite_prismatic_or_solid_bridge=False)
    else:raise ValueError('literal gram or finite-thickness mode required')
    return out

def milnor(p):
    _zero(p)
    if set(p)!={'schema','automatic_promotions','height','coefficient_prime','source_field','extension_field','symbol','residue_order'}or p['schema']!='ActualInseparableMilnorInput359'or p['source_field']!='F2(s,t)'or p['extension_field']!='F2(s,u)'or p['symbol']!=['s','t']or p['residue_order']!=['t','s']:raise ValueError('actual field and nonzero ordered Milnor symbol required')
    r,l=p['height'],p['coefficient_prime']
    if type(r)is not int or not 1<=r<=8 or type(l)is not int or not 3<=l<=97 or any(l%d==0 for d in range(2,isqrt(l)+1)):raise ValueError('bounded height and odd coefficient prime required')
    q=2**r;scalar=q*q%l;inv=pow(scalar,-1,l);wrong=pow(q,-1,l)
    return dict(accepted=True,output_sort='ActualInseparableMilnorConstruction359',automatic_promotions=0,height=r,extension_degree=q,inclusion='s->s,t->u^'+str(q),power_comparison='s->s^'+str(q)+',u->t',source_symbol=['s','t'],extension_symbol=['s','u'],iterated_tame_residue_mod_prime=1,nonzero_milnor_degree2=True,degree1_composite=q%l,degree2_composite=scalar,degree2_inverse=inv,correct_reconstruction=scalar*inv%l,wrong_degree1_inverse=wrong,wrong_reconstruction=scalar*wrong%l,wrong_inverse_detected_on_this_symbol=scalar*wrong%l!=1,source_algebraically_closed_reconstruction_theorem_imported=False,authority='exact finite coefficient arithmetic; written rational-function field maps, Milnor bilinearity and nonzero iterated residue certificate',guards=['char2 and prime-to2 coefficients','ordered symbol/residue signs retained','height differs from observer degree; coefficient coincidences retained','no full native field reconstruction or arbitrary observer grading'],native_benchmark_output=False)

def cube_prior(p):
    _zero(p)
    if set(p)!={'schema','automatic_promotions','dimension','scaled_chart_point','level','cell_indices','prior'}or p['schema']!='ActualUpperSphereCubePriorInput359'or p['dimension']!=2 or type(p['dimension'])is not int or p['prior']!='uniform direct upper graph chart cube':raise ValueError('actual source140 direct graph prior required')
    x=p['scaled_chart_point']
    if type(x)is not list or len(x)!=2 or any(type(t)is not str or len(t)>64 for t in x):raise ValueError('literal scaled chart point required')
    try:a=[Q(t)for t in x]
    except (ValueError,ZeroDivisionError):raise ValueError('rational chart point required')
    if any(str(t)!=s or not -Q(1,2)<=t<Q(1,2)or max(abs(t.numerator),t.denominator)>10**6 for t,s in zip(a,x)):raise ValueError('canonical half-open bounded chart cube required')
    J,k=p['level'],p['cell_indices']
    if type(J)is not int or not 0<=J<=16 or type(k)is not list or len(k)!=2 or any(type(t)is not int or not 0<=t<2**J for t in k):raise ValueError('actual dyadic indices required')
    bounds=[(-Q(1,2)+Q(t,2**J),-Q(1,2)+Q(t+1,2**J))for t in k]
    if any(not lo<=t<hi for t,(lo,hi)in zip(a,bounds)):raise ValueError('actual chart point must belong to supplied half-open prior cell')
    r2=sum(t*t for t in a)/2;G=[[Q(i==j)/2+a[i]*a[j]/(4*(1-r2))for j in range(2)]for i in range(2)]
    return dict(accepted=True,output_sort='ActualUpperSphereCubePriorConstruction359',automatic_promotions=0,chart='z=x/sqrt(2), upper graph(z,sqrt(1-|z|^2))',scaled_chart_point=x,point_in_supplied_cell=True,squared_radius=str(r2),full_chart_gram=[[str(t)for t in row]for row in G],gram_determinant=str(1/(4*(1-r2))),area_jacobian='1/(2*sqrt('+str(1-r2)+'))',prior_density_relative_spherical_area='2*sqrt('+str(1-r2)+')',cell_mass=str(Q(1,2**(2*J))),cell_bounds=[[str(lo),str(hi)]for lo,hi in bounds],thorin_or_gamma_law_mass=False,conditional_gaussian_kernel_supplied=False,authority='exact direct sphere chart metric/Jacobian and dyadic prior probability',guards=['direct upper graph, not radial projection','cube volume and spherical area distinct','actual labeled Gaussian Borel conditioning still required','no nativeGamma law-cell or original-poly measure cast'],native_benchmark_output=False)
