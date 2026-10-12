"""Exact C10 augmentation extension, Milnor-square controls and actual NS map."""
from pathlib import Path
from math import gcd
from fractions import Fraction
import json
from sage.all import QQ,ZZ,matrix,vector
R=Path(__file__).resolve().parents[3]
OUT=Path(__file__).with_name('experiments')
def enc(A):return [[str(x) for x in row] for row in A.rows()]
def main():
    n=10;shift=matrix(ZZ,n,n,lambda i,j:int(i==(j+1)%n))
    I=matrix(ZZ,n,n-1,lambda i,j:int(i==j+1)-int(i==0))
    T=I.solve_right(shift*I).change_ring(ZZ);Id=matrix.identity(ZZ,n-1)
    assert T**n==Id
    smith=[abs(int(x)) for x in (T-Id).smith_form()[0].diagonal()]
    assert sorted(smith)==[1]*8+[10]
    e=vector(ZZ,[1]+[0]*9)
    cocycles=[shift**k*e-e for k in range(n)]
    assert all(cocycles[(a+b)%n]==cocycles[a]+shift**a*cocycles[b] for a in range(n) for b in range(n))
    restrictions=[]
    for order,power in [(2,5),(5,2)]:
        U=T**power;N=sum((U**k for k in range(order)),matrix(ZZ,9))
        K=N.right_kernel().basis_matrix().transpose()
        M=K.solve_right(U-Id).change_ring(ZZ)
        ss=[abs(int(x)) for x in M.smith_form()[0].diagonal() if x]
        assert sorted(ss)==[1]*(len(ss)-1)+[order]
        restrictions.append(dict(order=order,generator_power=power,kernel_rank=K.ncols(),H1_smith=ss))
    # The p-adic/torsion-free pullback must NOT be inferred from reduction:
    # R=Z/p^r has a nonzero kernel R[10]*Sigma in the claimed fibre square.
    finite=[]
    for p in (2,3,5):
        for r in (1,2,4):
            m=p**r;g=gcd(n,m);k=m//g
            witness=[k%m]*n
            assert sum(witness)%m==0
            finite.append(dict(prime=p,power=r,modulus=m,naive_Milnor_square_kernel_size=g,
                nonzero_norm_kernel_witness=witness if g>1 else None,
                integral_padic_extension_splits=(gcd(p,n)==1)))
    # Source22560's explicit unit formula over Z_p, proved for any commutative
    # coefficient ring with u,v units and retained (u-v)/10 integrality.
    units=[]
    for p,u,v in [(2,11,1),(5,11,1),(2,1,-1),(5,1,-1),(5,6,1),(2,6,1)]:
        q=Fraction(u-v,n);unit=(u%p!=0 and v%p!=0);integral=(q.denominator%p!=0)
        row=dict(prime=p,u=u,v=v,coefficient=str(q),unit_inputs=unit,coefficient_integral=integral,accepted=unit and integral)
        if unit and integral:
            a=[q+int(i==0)*v for i in range(n)]
            z=(Fraction(1,u)-Fraction(1,v))/n
            b=[z+int(i==0)*Fraction(1,v) for i in range(n)]
            conv=[sum(a[j]*b[(i-j)%n] for j in range(n)) for i in range(n)]
            assert conv==[1]+[0]*9;row['exact_inverse_convolution']=True
        units.append(row)
    q=json.load(open(R/'campaign-code/theory389/geometry/CM11-kernel-quotient-v1.json'))
    p=json.load(open(R/'campaign-code/theory388/geometry/CM11-order-pairing-v1.json'))
    L=matrix(QQ,q['divisor_lattice_basis']);A=matrix(QQ,q['divisor_action']);G=matrix(QQ,p['rosati_gram'])
    oldtheta=vector(QQ,[1]+[0]*24);oldB=vector(QQ,[0,-1]+[0]*23)
    theta=oldtheta*L.inverse();B=oldB*L.inverse();functional=G.row(0)*L.transpose()
    assert all(x in ZZ for x in list(theta)+list(B)+list(functional))
    assert A**5==matrix.identity(QQ,25) and sum((B*A**k for k in range(5)),vector(QQ,25))==theta
    assert functional.dot_product(B)==1 and functional.dot_product(theta)==5
    Phi=matrix(ZZ,50,10)
    for k in range(10):
        v=B*A**k
        for j in range(25):Phi[25*(k%2)+j,k]=v[j]
    target=matrix.block([[matrix(QQ,25),A.transpose()],[A.transpose(),matrix(QQ,25)]])
    assert target*Phi==Phi*shift
    f=matrix(QQ,1,50,list(functional)+list(functional))
    assert f*Phi==matrix(QQ,1,10,[1]*10)
    norm=Phi*vector(ZZ,[1]*10)
    assert norm==vector(QQ,list(theta)+list(theta))
    phi_smith=[abs(int(x)) for x in Phi.smith_form()[0].diagonal() if x]
    invariant_basis=(target-matrix.identity(QQ,50)).change_ring(ZZ).right_kernel().basis_matrix().transpose()
    invariant_values=list((f*invariant_basis).row(0));image=0
    for value in invariant_values:image=gcd(image,abs(int(value)))
    assert image>0 and 10%image==0
    # A primitive embedded regular G-lattice has an integral G-retraction:
    # extend its coefficient-at-identity functional, then coinduce that row.
    ds,us,vs=Phi.smith_form()
    plain_left=vs*matrix.block([[matrix.identity(ZZ,10),matrix(ZZ,10,40)]])*us
    assert plain_left*Phi==matrix.identity(ZZ,10)
    lam=plain_left.row(0)
    retract=matrix(ZZ,[lam*target**(-k) for k in range(10)])
    assert retract*Phi==matrix.identity(ZZ,10) and retract*target==shift*retract
    projector=Phi*retract
    assert projector**2==projector and projector*target==target*projector
    trace_compatible=matrix(QQ,1,10,[1]*10)*retract==f
    # Independently test whether some coefficient extension can preserve
    # the specified actual Abel trace, not just the regular-submodule image.
    norm_target=sum((target**k for k in range(10)),matrix(QQ,50))
    constraints=Phi.augment(norm_target).transpose().change_ring(ZZ)
    rhs=vector(ZZ,[1]+[0]*9+list(f.row(0)))
    dd,uu,vv=constraints.smith_form();rhsd=uu*rhs;rk=constraints.rank()
    trace_solution=all(rhsd[i]%dd[i,i]==0 for i in range(rk)) and all(v==0 for v in rhsd[rk:])
    trace_retract=None
    if trace_solution:
        yy=vector(ZZ,50)
        for i in range(rk):yy[i]=rhsd[i]//dd[i,i]
        ll=vv*yy
        trace_retract=matrix(ZZ,[ll*target**(-k) for k in range(10)])
        assert trace_retract*Phi==matrix.identity(ZZ,10)
        assert trace_retract*target==shift*trace_retract
        assert matrix(QQ,1,10,[1]*10)*trace_retract==f
    result=dict(schema='Theory391CompletedAugmentation-v1',automatic_promotions=0,
        actual_receiver='c0(N,Z_p[C10]), with order2 and order5 actions sigma^5 and sigma^2',
        augmentation_basis=enc(I),augmentation_action=enc(T),H1_smith=smith,
        connecting_cocycle='delta(m)(sigma^k)=m*(e_k-e_0)',connecting_class='H1(C10,I_p)=c0(N,Z_p)/10c0(N,Z_p)',
        restrictions=restrictions,finite_reduction_controls=finite,padic_unit_controls=units,
        geometric_square=dict(source='actual C10 group-ring coefficients',target='Z[C2] tensor full actual CM11 NS lattice over F3',
            B=list(map(str,B)),theta=list(map(str,theta)),Abel_functional=list(map(str,functional)),
            marked_map=enc(Phi),equivariance_checked=True,Abel_trace_composite_is_augmentation=True,norm_image='(e0+e1) tensor Theta',
            target_invariant_rank=invariant_basis.ncols(),target_invariant_Abel_image_generator=image,
            target_connecting_class_order=image,source_connecting_class_order=10,
            geometric_connecting_map_preserves_full_order=(image==10),
            marked_map_rank=int(Phi.rank()),marked_map_nonzero_smith=phi_smith,
            integral_map_primitive=(len(phi_smith)==10 and all(v==1 for v in phi_smith)),
            equivariant_integral_retraction=enc(retract),regular_summand_projector_rank=int(projector.rank()),
            first_retained_retraction_preserves_Abel_trace=trace_compatible,
            Abel_trace_preserving_equivariant_retraction_exists=trace_solution,
            Abel_trace_preserving_retraction=enc(trace_retract) if trace_solution else None,
            original_CM15_H1_map=False,equivariant_extension_splitting_claimed=False),
        guards=['Infinite c0 and H1 arguments supplied by written proof; bounded finite reductions are controls only.',
                'The augmentation extension is nonsplit as a module with retained group action, but has a nonequivariant chosen-child section.',
                'Milnor pullback reconstruction requires10 torsion-free coefficients; finite p-power rings at2/5 violate that premise.',
                'Target uses an actual divisor lattice map, not a claimed isomorphism or original H1 map.',
                'Local unit formula does not identify the full unit group or Swan subgroup.'])
    (OUT/'completed-augmentation-v1.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print(json.dumps(dict(H1_smith=smith,restrictions=restrictions,finite_cases=len(finite),unit_cases=len(units),geometric_square=True,target_connecting_order=image,marked_map_smith=phi_smith,trace_preserving_retraction=trace_solution)))
if __name__=='__main__':main()
