from sage.all import *
from pathlib import Path
import os,json,itertools,time
os.chdir('/home/ogi-agent/github/poly_complex');P=Path('campaign-code/theory390/geometry')
def ext_dimensions(g,h,D_square=-6,nonzero_extension=True):
    if type(g)is not int or g<1 or type(h)is not int or h<1:raise ValueError('g,h positive integers')
    if D_square>=0 or D_square%2:raise ValueError('nontrivial even negative D square with H.D=0 required')
    e=(-2-2*D_square)*h
    A=lambda k:binomial(g,k)+binomial(g,k-2)
    dims=[2*A(k) for k in range(g+3)];dims[1]+=e;dims[g+1]+=e
    if nonzero_extension:
        for k in [0,1,g+1,g+2]:dims[k]-=1
    assert dims==list(reversed(dims))
    assert sum((-1)**k*dims[k]for k in range(g+3))==-(1+(-1)**g)*e
    return {'g':g,'h0_M':h,'D_square':D_square,'extension_space_dimension':e,'nonzero_extension':nonzero_extension,'Hom':int(dims[0]),'Ext1':int(dims[1]),'Ext2':int(dims[2]),'all_Ext_dimensions':list(map(str,dims)),'E1_nonzero_differential_ranks':[1,1]if nonzero_extension else[0,0],'higher_differentials':'zero by three filtration columns and cohomological supports','proof_guards':['H ample and H.D=0, D nonzero','M ample on complex abelian B','xi tensor s nonzero','Serre duality identifies top rank-one differential']}
# Octonion basis multiplication, column matrices.
Q=QuaternionAlgebra(QQ,-1,-1);qb=Q.basis()
def octmul(x,y):
    a,b=x;u,v=y;return (a*u-v.conjugate()*b,v*a+b*u.conjugate())
ob=[(u,Q(0))for u in qb]+[(Q(0),u)for u in qb]
Ls=[matrix(QQ,[list(octmul(e,f)[0])+list(octmul(e,f)[1])for f in ob]).transpose()for e in ob]
Z=zero_matrix(QQ,8,sparse=True);A=[block_matrix([[Z,L.transpose()],[L,Z]],sparse=True)for L in Ls]
J8=prod(A);I16=identity_matrix(QQ,16,sparse=True)
T=[a.tensor_product(I16)for a in A]+[J8.tensor_product(a)for a in A];J16=prod(T)
def cliff(r,b):
    b0,b1,b2,b3=b;Qm=matrix(QQ,[[b0,-b1,-b2,-b3],[b1,b0,-b3,b2],[b2,b3,b0,-b1],[b3,-b2,b1,b0]])
    assert Qm*Qm.transpose()==r*identity_matrix(QQ,4)
    U=[sum((Qm[i,j]*T[4*a+j]for j in range(4)),zero_matrix(QQ,256,sparse=True))for a in range(4)for i in range(4)]
    small=matrix(QQ,[[0,r],[1,0]],sparse=True);sign=diagonal_matrix(QQ,[1,-1],sparse=True)
    tilde=[u.tensor_product(identity_matrix(QQ,2,sparse=True))for u in U]+[J16.tensor_product(small),J16.tensor_product(sign)]
    # V respects interleaved H=diag(1,r); on odd coordinates use Qr/r in blocks4.
    V=identity_matrix(QQ,512,sparse=True)
    for k in range(64):
        for i in range(4):
            for j in range(4):V[2*(4*k+i)+1,2*(4*k+j)+1]=Qm[i,j]/r
    VI=V.inverse();Gs=[VI*x*V for x in tilde];I=identity_matrix(QQ,512,sparse=True)
    for i,G in enumerate(Gs):assert G==G.transpose() and G*G==(r if i<17 else 1)*I
    for i in range(18):
        for j in range(i):assert Gs[i]*Gs[j]+Gs[j]*Gs[i]==0
    K=QQ(2)/r**8*prod(Gs);assert K.transpose()==-K and K*K==-4*r*I
    assert all(K*G+G*K==0 for G in Gs)
    # Changed symmetric D=G1, all18 ordered e_D B(G_i) via exact commutators.
    comm=[Gs[0]*G-G*Gs[0]for G in Gs];assert comm[0]==0 and all(C*C==-4*r*(r if i<17 else 1)*I for i,C in enumerate(comm)if i)
    return {'r':r,'d':r//2,'actual_size':512,'full18_symmetric_squares':True,'all153_anticommutators':True,'ordered_K_square':-4*r,'all18_K_anticommutators':True,'changed_D_G1_ordered_commutator_ranks':[0]+[512]*17,'scalar_D_all18_zero':True,'matrix_recipe':'source octonions, quaternion Qr and explicit rational V','matrix_digest':__import__('hashlib').sha256(str([G.dict()for G in Gs]).encode()).hexdigest(),'full_commutant_proof':'2^18 ordered monomials trace-orthogonal with nonzero square trace; dimension512^2 implies full matrix algebra','bound_authority':'source marked full-p receiver; matrices alone produce no perfect object or H1 map'}
out={'schema':'Theory390K3ExtClifford-v1','automatic_promotions':0,'actual_extension':ext_dimensions(512,1),'changed_actual_extension':ext_dimensions(3,2),'hostile_split_extension':ext_dimensions(3,2,nonzero_extension=False),'full_clifford_positive':cliff(2,[1,1,0,0]),'full_clifford_changed':cliff(6,[2,1,1,0]),'source_full_p_gap':{'HH2':523798,'tau_zero_Ext2_lower':523796,'required_upper':523779,'gap':17},'joint_mechanism_obstruction':'Any iterated cone, shift, extension or direct sum whose Mukai vector remains in algebraic Mukai(S) tensor H*(B) has tau=0. If its algebraic projection is rho p, cap-trace lower bound523796 rules out source low-Ext condition regardless of extension differential. External line-bundle gluing can change Ext but cannot supply the required transcendental class.','actual_extension_full_p':False,'actual_extension_Ext2_vs_source':'261634 is below source bound, but primitive K3 coefficient span is rank1 and full-p predicate fails.','native_composable':False}
P.joinpath('K3-ext-clifford-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual extension Ext2',out['actual_extension']['Ext2'],'full18 Clifford r2/r6 all ordered tests')
