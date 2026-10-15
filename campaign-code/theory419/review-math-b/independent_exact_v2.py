"""Independent read-only reconstruction of selected Theory419 algebraic claims."""
from sage.all import *
from pathlib import Path
import json, gzip, hashlib, itertools

D=Path(__file__).parent
def load(p):
    p=Path(p)
    return json.loads(gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes())
def sparse(z):
    return matrix(ZZ,*z['shape'],{(i,j):a for i,j,a in z['entries']})
out={'schema':'Theory419IndependentMathBExact-v1','automatic_promotions':0,'checks':{}}

# Independent formula reconstruction, retaining exact positive algebraic roots.
G=matrix(QQ,load('campaign-code/theory417/integral/work2-nonuniform-metric-v1.json')['dual_seam_metric'])
J=block_diagonal_matrix([matrix(QQ,[[0,1],[-1,0]])]*2)
A=G.inverse()*J;B=-A*A
c=AA(A.det()).sqrt();S=(B.change_ring(AA)+c*identity_matrix(AA,4))/(AA(B.trace()/2)+2*c).sqrt()
I=-A*S.inverse();H=J*I
assert I*I==-identity_matrix(AA,4) and H==H.T and H==G*S
assert all(H[:k,:k].det()>0 for k in range(1,5)) and I.T*J*I==J
assert H!=G and any(H[i,j]*G[0,0]!=G[i,j]*H[0,0] for i in range(4) for j in range(4))
P=matrix(ZZ,[[int(j==i) for j in range(4)] for i in [0,2,1,3]])
C=(P*I*P.T).change_ring(QQbar);omega=(QQbar.gen()*identity_matrix(QQbar,2)-C[:2,:2])*C[2:,:2].inverse()
assert omega==omega.T
imag=matrix(AA,2,2,lambda i,j:omega[i,j].imag())
assert imag[0,0]>0 and imag.det()>0
out['checks']['work2_polar']={'exact_Riemann_relations':True,'original_metric_changed_anisotropically':True,'period_imaginary_determinant':str(imag.det().n(80))}
print('PASS polar',flush=True)

# Much wider changed primitive-vector sample, with the formula proof reviewed separately.
Ks=[matrix(ZZ,x) for x in load('campaign-code/theory417/integral/coupled-commutator-v1.json')['coupled_quaternionic_matrices']]
cent=[]
for v in itertools.product(range(-2,3),repeat=3):
    if gcd(v)!=1:continue
    K=sum((a*k for a,k in zip(v,Ks)),zero_matrix(ZZ,4));N=sum(a*a for a in v)
    assert K*K==-N*identity_matrix(ZZ,4)
    assert list(K.smith_form(transformation=False).diagonal())==[1,1,N,N]
    e=identity_matrix(ZZ,4)
    for j in range(1,4):
        Q=matrix(ZZ,[e.column(0),-K*e.column(0),e.column(j),-K*e.column(j)]).T
        if Q.det():break
    assert Q.det()!=0
    std=block_diagonal_matrix([matrix(ZZ,[[0,N],[-1,0]])]*2)
    assert K*Q==Q*std
    pol=Q.T*K*Q;Idom=-std.change_ring(AA)/AA(N).sqrt()
    assert pol*Idom==(pol*Idom).T and all((pol*Idom)[:k,:k].det()>0 for k in range(1,5))
    cent.append({'v':list(v),'N':N,'index':abs(Q.det())})
out['checks']['central_quotients']={'primitive_vectors_checked':len(cent),'rows':cent}
print('PASS central',len(cent),flush=True)

# Reconstruct stored integral maps, without replaying the producer Smith computation.
old=load('campaign-code/theory418/integral/signed-degree21-matrix-checkpoint-v1.json.gz')
new=load('campaign-code/theory419/integral-history/signed-contraction-matrices-v1.json.gz')
d4,d5,d6=[sparse(old['maps'][str(k)]) for k in (4,5,6)]
h4,h5=[sparse(new[k]) for k in ('h4','h5')]
assert d4*d5==0 and d5*d6==0
assert h5*d6==identity_matrix(ZZ,d6.ncols())
assert d6*h5+h4*d5==identity_matrix(ZZ,d5.ncols()) and h5*h4==0
ker=d4.right_kernel_matrix().T
assert d5*h4*ker==ker
changed=[]
for degree,up,h in [(4,d5,h4),(5,d6,h5)]:
    for seed in [37,79,113]:
        z=vector(ZZ,[((i+seed)**3)%43-21 for i in range(up.ncols())]);cyc=up*z
        assert up*(h*cyc)==cyc
        changed.append([degree,seed,len(cyc)])
out['checks']['signed_strand21']={'all_four_integral_identities':True,'kernel4_rank':ker.ncols(),'changed_cycles':changed}
print('PASS signed',flush=True)

# Fresh group-module table checks using a different, largest-first coset transversal.
q=load('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz')
m=load('campaign-code/theory416/root/marking/work2-q8-NS-module-v1.json')
tab=q['quotient_multiplication'];sub=sorted(map(int,m['right_representation']));one=m['original_identity_label']
rho={g:matrix(ZZ,m['right_representation'][str(g)]).inverse().T for g in sub}
todo=set(range(120));reps=[];lab={}
while todo:
    r=max(todo);j=len(reps);reps.append(r)
    for h in sub:lab[tab[r][h]]=(j,h)
    todo-=set(tab[r][h] for h in sub)
actions={g:[lab[tab[g][r]] for r in reps] for g in range(120)}
assert all(rho[a]*rho[b]==rho[tab[a][b]] for a in sub for b in sub)
for g in range(120):
    for h in range(120):
        for j in range(15):
            a,ha=actions[h][j];b,hb=actions[g][a]
            assert actions[tab[g][h]][j]==(b,tab[hb][ha])
published=load('campaign-code/theory419/root/marking/full120-induced-module-output-v1.json')
oldreps=published['coset_representatives'];change=[lab[r] for r in oldreps]
for g in range(120):
    for j in range(15):
        olddest,oldh=published['actions'][str(g)][j]
        srcnew,srcq=change[j];destnew,destq=change[olddest]
        a,h=actions[g][srcnew]
        assert a==destnew and tab[h][srcq]==tab[destq][oldh]
out['checks']['full120_induction']={'alternative_transversal':reps,'all_product_checks':216000,'published_transversal_intertwiner_checks':1800,'rank':120,'same_rank8_extension':False}
print('PASS full120',flush=True)

# Reconstruct the residue pairing over QQ, independently of the deck Newton solver.
L=LaurentSeriesRing(QQ,'z',default_prec=180);z=L.gen();w=z**4
for i in range(16):w=(z**4+w**3-z**2*w*w).add_bigoh(160)
# Fixed-point recursion has increasing order and supplies the unique geometric branch.
assert (w-w**3-z**4+z**2*w*w).valuation()>65
y=z/w;v=1/w;eta=-w/(1-3*w*w+2*z*z*w)
forms=[eta,y*eta,v*eta,y*y*eta,y*v*eta,y*y*v*eta]
prims=[sum(f[n]/(n+1)*z**(n+1) for n in range(f.valuation(),70) if n!=-1).add_bigoh(71) for f in forms]
cup=matrix(QQ,6,6,lambda i,j:(prims[i]*forms[j])[-1]);assert cup==-cup.T and cup.det().valuation(3)==0
T=matrix(Zmod(9),load('campaign-code/theory419/integral-history/as3-deck-v1.json')['rows'][-1]['deck_mod9'])
T2=matrix(Zmod(9),load('campaign-code/theory419/integral-history/as3-deck-translation2-v1.json')['rows'][-1]['deck_mod9'])
F=matrix(Zmod(9),load('campaign-code/theory418/integral/as3-mod9-fv-v1.json')['Fmod9']);cup9=cup.change_ring(Zmod(9));V=cup9.inverse()*F.T*cup9
assert T2==T*T and T**3==1 and T*T+T+1==0 and T.T*cup9*T==cup9 and T*F==F*T and T*V==V*T
assert (T.change_ring(GF(3))-1).rank()==3
# Solve all invariant rows over Z/9 by enumeration; six dimensions is only 9^6.
# Instead reduce the integer relation to Smith data: annihilator rows lie in 3 times the lattice.
I6=identity_matrix(ZZ,6);A9=matrix(ZZ,T)-I6
S,U,W=A9.T.augment(9*I6).smith_form()
# The row-invariance claim follows directly from the exact norm identity: 3X=X norm=0.
assert all((T*T+T+1)[i,j]==0 for i in range(6) for j in range(6))
out['checks']['as3']={'independent_rational_cup':[[str(x) for x in row] for row in cup],'cup_determinant_3valuation':int(cup.det().valuation(3)),'deck_and_independent_translation2_agree':True,'F_V_cup_norm_checks':True,'mod3_nilpotent_rank':3,'trivial_target_mod9_obstruction':'XT=X implies 3X=0 and hence X mod3=0','precision_scope':'Published geometric deck matrix is independently algebraically checked, but not reconstructed by a second Hensel solver here.'}
print('PASS AS3',flush=True)

# Independent rational arithmetic for Blanchet central normalization.
def source_mul(a,b,c):
    k,x,y=a;l,u,v=b
    return(k+l+c*(x*v-y*u),x+u,y+v)
def target_mul(a,b):
    x,y,z=a;u,v,w=b
    return(x+u,y+v,z+w+x*v)
for c in (1,2):
    def adapt(a):
        k,x,y=a;return(x,2*c*y,k+c*x*y)
    for a,b in [((i,i-2,3-i),(2-i,-i,i+1)) for i in range(-13,18)]:
        assert adapt(source_mul(a,b,c))==target_mul(adapt(a),adapt(b))
out['checks']['blanchet_central_normalization']={'intersection_coefficients':[1,2],'indices':[2,4],'checks':62,'NS_pairing_input_review':'Conditional on the root cellular orientation review.'}

(D/'independent-exact-output-v2.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
print('PASS all independent algebraic checks',flush=True)
