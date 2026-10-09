"""Exact integral Heisenberg PBW/central/bar and named native comparison data."""
from pathlib import Path
from itertools import product
from math import comb
from functools import lru_cache
from collections import defaultdict
import json
from sage.all import ZZ,QQ,matrix,vector
OUT=Path(__file__).resolve().parent
E=(0,0,0);X=(1,0,0);Y=(0,1,0);Z=(0,0,1)
def mul(g,h):
    a,b,c=g;d,e,f=h
    return a+d,b+e,c+f+a*e
def inv(g):
    a,b,c=g;return -a,-b,a*b-c
def word(w):
    g=E
    for v in w:
        z=X if abs(v)==1 else Y if abs(v)==2 else E
        g=mul(g,z if v>0 else inv(z))
    return g
def add(*terms):
    d=defaultdict(int)
    for a,t in terms:
        for k,v in a.items():d[k]+=v*t
    return {k:v for k,v in d.items() if v}
def grprod(a,b):
    d=defaultdict(int)
    for g,c in a.items():
        for h,e in b.items():d[mul(g,h)]+=c*e
    return {k:v for k,v in d.items() if v}
def power(a,n):
    d={E:1}
    for i in range(n):d=grprod(d,a)
    return d
def choose(a,n):
    d=1
    for i in range(n):d=d*(a-i)//(i+1)
    return d
def basis(N):return tuple((i,j,k) for k in range(N//2+1) for j in range(N+1) for i in range(N+1) if i+j+2*k<=N)
@lru_cache(None)
def expand(m):
    i,j,k=m
    return grprod(grprod(power({Y:1,E:-1},j),power({X:1,E:-1},i)),power({Z:1,E:-1},k))
def trunc_group(r,N):
    d=defaultdict(int)
    for (a,b,c),v in r.items():
        for i,j,k in basis(N):d[i,j,k]+=v*choose(a,i)*choose(b,j)*choose(c,k)
    return {m:v for m,v in d.items() if v}
def pprod(a,b,N):
    r=add(*[(expand(m),v) for m,v in a.items()]);s=add(*[(expand(m),v) for m,v in b.items()])
    return trunc_group(grprod(r,s),N)
def enc(d):return [[list(k),int(v)] for k,v in sorted(d.items())]

def pbw_probe(N=4):
    bs=basis(N);table={}
    for m in bs:
        if trunc_group(expand(m),N)!={m:1}:raise ArithmeticError('actual integral normal PBW basis')
        for r in bs:table[m,r]=pprod({m:1},{r:1},N)
    def fast(a,b):return add(*[(table[m,r],v*w) for m,v in a.items() for r,w in b.items()])
    for m,r,s in product(bs,repeat=3):
        if fast(table[m,r],{s:1})!=fast({m:1},table[r,s]):raise ArithmeticError('actual PBW associative multiplication')
    px=trunc_group({X:1},N);py=trunc_group({Y:1},N);pz=trunc_group({Z:1},N)
    if fast(px,py)!=fast(fast(py,px),pz):raise ArithmeticError('literal xy=yxz')
    for g in product(range(-2,3),repeat=3):
        pg=trunc_group({g:1},N);pi=trunc_group({inv(g):1},N)
        if fast(pg,pi)!={(0,0,0):1}:raise ArithmeticError('actual negative coordinate unit')
    cxy=add((fast({(1,0,0):1},{(0,1,0):1}),1),(fast({(0,1,0):1},{(1,0,0):1}),-1))
    if cxy!={(0,0,1):1,(0,1,1):1,(1,0,1):1,(1,1,1):1}:raise ArithmeticError('exact nonlinear Ore relation')
    return dict(schema='Theory361IntegralHeisenbergPBW-v1',automatic_promotions=0,coefficient_ring='Z[Heis(Z)]',truncation_weight=N,basis=[list(m) for m in bs],basis_order='Y^j X^i Z^k; m=(i,j,k), weight i+j+2k',multiplication_table=[[list(m),list(r),enc(table[m,r])] for m in bs for r in bs],exact_ore_relation=enc(cxy),associativity_checks=len(bs)**3,inverse_checks=125,graded_rank_formula='floor((n+2)^2/4)',tested_graded_ranks=[sum(1 for i,j,k in bs if i+j+2*k==n) for n in range(N+1)],written_all_degree_PBW_proof_required=True,formal_verification=False)

def central_and_native():
    comm=[1,2,-1,-2]
    if word(comm)!=Z:raise ArithmeticError('literal ordered noncommutator endpoint')
    for g,h,k in product([(0,0),(1,0),(0,1),(-1,2),(2,-1)],repeat=3):
        alpha=lambda s,t:s[0]*t[1]
        s=lambda s,t:(s[0]+t[0],s[1]+t[1])
        if alpha(g,h)+alpha(s(g,h),k)!=alpha(h,k)+alpha(g,s(h,k)):raise ArithmeticError('exact central cocycle')
    q=lambda g:g[0]*g[1]+2*g[2]
    polynomial_checks=[]
    for g,h in product([E,X,Y,Z,(2,-1,3),(-1,2,-4)],repeat=2):
        delta=q(h)-q(mul(g,h))+q(g)
        wanted=-3*g[0]*h[1]-h[0]*g[1]
        if delta!=wanted:raise ArithmeticError('coupled integral polynomial completed Stokes')
        polynomial_checks.append(dict(g=list(g),h=list(h),defect=delta))
    xy=mul(X,Y);yx=mul(Y,X);defect=q(yx)-q(xy)
    if defect!=-2:raise ArithmeticError('actual lifted bar2boundary versus central correction')
    # Native torus mapping-torus carrier; exact mapping-cone chain ranks/homology.
    F1=matrix(ZZ,[[1,0],[1,1]]);D2=matrix(ZZ,3,3,0);D2[2,1]=1
    if D2.rank()!=1:raise ArithmeticError('mapping torus Dehn shear rank')
    source=json.loads((OUT.parents[1]/'theory358/root/work2-poly-group-comparison.json').read_text())
    return dict(schema='Theory361HeisenbergCentralNative-v1',automatic_promotions=0,group_law='(a,b,c)(a2,b2,c2)=(a+a2,b+b2,c+c2+a*b2)',inverse='(-a,-b,a*b-c)',torsionfree_proof='g^n=(na,nb,nc+n(n-1)ab/2); nonzero n forces a=b=c=0',H_series='H1=Heis(Z), H2=<z>~Z, Hn=1 for n>=3',weighted_A='Delta^n for every n',dimension_subgroups='D1=G,D2=<z>,Dn=1 for n>=3',phi1='Z^2 embeds as primitive X,Y degree1',phi2='Z embeds as primitive Z=XY-YX in degree2 freeZ^4',rational_comparison='same PBW basis overQ; no finite-group averaging collapse',central_extension=dict(quotient='Z^2',kernel='Z',section='s(a,b)=y^b*x^a=(a,b,0)',factor_set='alpha(q,q2)=a*b2',normalized_bar_cycle='[u|v]-[v|u]',transgression='+z',theta_phi_kappa='Z=XY-YX nonzero',phi2_kernel='zero; nonzero transgression is not itself a dimension-subgroup obstruction',cocycle_exact_checks=125),original_work2=dict(source='actualbased41vertex54edge graphF14',source_chords=source['source_chords'],source_tree=source['source_tree'],generator_images=['x','y']+['identity']*12,commutator_word=comm,commutator_value=list(word(comm)),old_commutator_disk_extension=False,infinite_regular_cover=dict(vertex_rule='(g,v), g in Heis(Z), v actual41 source vertices',edge_rule='(g,u)->(g*q(edge),v), same54 source edges',deck_rule='leftmultiplication on g',kernel_group='free of countably infinite rank; explicit Schreier basis requires infinite transversal/spanningtree',finite105basis_transport=False)),native_carrier=dict(carrier='integerleft quotient Heis(Z)\\Heis(R), equivalently (T2x[0,1])/((p,0)~(F(p),1)) forF(b,c)=(b,c+b)',universal_cover='actualR3 hence contractible',face_maps=['a=0 to a=1: (b,c)->(b,c+b) moduloZ2; inverseupper-to-lower subtractsb','b=0 to b=1: identitygluing','c=0 to c=1: identitygluing'],pi2=0,integral_H1_rank=2,integral_H2_rank=2,integral_H3_rank=1,F1_matrix=[list(r) for r in F1],mapping_cone_boundary2=[list(r) for r in D2],chain_ranks=[1,3,3,1],actual_commuting_tori=['(u,v)->(u,0,v) gives xz torus','(u,v)->(0,u,v) gives yz torus'],prescribed_new_disks=['actual unit square in xz plane fills [x,z]','actual unit square in yz plane fills [y,z]'],original_completed_torus_map=False,higher_cells_authority='native mappingtorus geometry separately supplies carrier; homology matrix alone does not realize cells'),coupled_polynomial=dict(cochain_degree=1,polynomial='q(a,b,c)=a*b+2*c',horizontal='p(a,b)=a*b',group_comparison='pi:Heis->Z2, (a,b,c)->(a,b)',chain_comparison='normalizedbar functor pi in everydegree',coefficient_norms=dict(q=3,p=1,correction_2c=2,delta_q=4,delta_p=2,delta_2c=2),completed_defect='deltaq(g,h)=-3*a*b2-a2*b',correction_defect='delta(2c)=-2*a*b2',lifted_bar_chain='[x|y]-[y|x]',lifted_boundary='[yx]-[xy]',actual_stokes_defect=defect,horizontal_only_false_defect=0,exact_checks=polynomial_checks,original_Work2_degree3_extension_supplied=False))

def koszul_comparison():
    import theory359_work2 as w
    # Actual four-variable Laurent Koszul maps to two-variable one byT3=T4=1.
    def send(chain):
        result={}
        for (axes,exponent),v in chain.items():
            if any(a>=2 for a in axes):continue
            key=(axes,exponent[:2]);result[key]=result.get(key,0)+v
        return {k:v for k,v in result.items() if v}
    def d2(chain):
        terms=[]
        for (axes,exp),v in chain.items():
            for k,a in enumerate(axes):
                face=axes[:k]+axes[k+1:];shift=tuple(e+int(i==a) for i,e in enumerate(exp))
                terms.extend([({(face,shift):1},v*(-1)**k),({(face,exp):1},-v*(-1)**k)])
        return w.add_terms(*terms)
    from itertools import combinations
    checks=0
    for degree in range(5):
        for axes in combinations(range(4),degree):
            for exp in [(0,0,0,0),(1,-1,2,-2)]:
                chain={(axes,exp):1}
                if send(w.minimal_differential(chain))!=d2(send(chain)):raise ArithmeticError('actual declared LaurentKoszul chaincomparison')
                checks+=1
    return dict(schema='Theory361HeisenbergKoszulComparison-v2',automatic_promotions=0,actual_group_square='F14 ->Heis ->Z2 equals chosen F14 ->Z4 ->projectionfirst2',augmentation_ring_map='Z[Heis] ->Z[u+-1,v+-1], x->u,y->v,z->1',filtered=True,phi1_map='isomorphism on X,Y degree1',phi2_map='kills primitive integralZ commutator generator',actual_Koszul_chain_map='T3,T4->1; exteriorbasis containingaxis3/4->0; otherwise retained',exact_basis_checks=checks,equivalence=False,Nygaard_comparison='newproducer ordinaryfilteredring x->3,y->5,z->1 intoactualNygaarddegreezero; explicitpositive productgrades inheisenberg-actual-nygaard-ring-comparison.json; no higherfilteredcomplexmap',previous_receipt='heisenberg-koszul-comparison.json retains pre-unit-character discovery state',missing_maps=['Frobeniussemilinear/higherbar-derived native Heis comparison to actualNygaardpoint','original completed cubical Work2 ->Heis target; oldcommutator disk fails','integral higher nonabelian resolution compatible with originalkernelmodule beyond namedmappingtorus'])

def exterior_segment():
    masks=range(8)
    def wedge(a,b):
        if a&b:return None,0
        swaps=sum(1 for i in range(3) for j in range(3) if a>>i&1 and b>>j&1 and i>j)
        return a|b,(-1)**swaps
    M=matrix(ZZ,8,16,0)
    for col in range(16):
        mask=3 if col<8 else 6;scale=2 if col<8 else 1;out,sign=wedge(mask,col%8)
        if sign:M[out,col]=scale*sign
    K=M.right_kernel().basis_matrix()
    if K.nrows()!=13 or M*K.transpose()!=0:raise ArithmeticError('full integral nonKoszul exterior kernel')
    sx=vector(ZZ,[0]*16);sx[4]=1;sx[8+1]=-2
    wrong=vector(ZZ,[0]*16);wrong[4]=1;wrong[8+1]=-1
    if M*sx!=0 or M*wrong==0:raise ArithmeticError('coefficient2 syzygy hostile')
    smith=M.smith_form()[0];snf=[int(smith[i,i]) for i in range(8) if smith[i,i]]
    if snf!=[1,1,2]:raise ArithmeticError('actual exterior coefficient torsion')
    from sage.all import GF
    mod2_kernel=16-matrix(GF(2),M).rank()
    if mod2_kernel!=14:raise ArithmeticError('field2 nonflat kernel basechange')
    return dict(schema='Theory361NonKoszulIntegralExterior-v1',automatic_promotions=0,ring='exteriorZ(e0,e1,e2)',declared_map='E^2 ->E, (u,v)->(2e0e1)u+(e1e2)v; generators exteriordegree2',basis_masks=list(masks),matrix=[list(r) for r in M],kernel_rank=13,full_integral_kernel_basis=[list(r) for r in K],image_smith=snf,cokernel='Z^5 plus Z/2',primitive_cross_syzygy='(e2,-2e0)',coefficient1_replacement_residual='e0e1e2',sign_reversal='2e1e0 replaces2e0e1; crosssyzygy becomes(e2,+2e0)',mod2_kernel_dimension=mod2_kernel,Q_kernel_dimension=13,field_normalization_changes_integral_map=True,source_Schreyer_transport_claim=False,higher_topological_realization_claim=False)

def main():
    for name,fn in [('heisenberg-pbw',pbw_probe),('heisenberg-central-native',central_and_native),('heisenberg-koszul-comparison-v2',koszul_comparison),('nonkoszul-integral-exterior',exterior_segment)]:
        r=fn();(OUT/(name+'.json')).write_text(json.dumps(r,indent=2,default=int)+'\n');print(name,'ok',flush=True)
if __name__=='__main__':main()
