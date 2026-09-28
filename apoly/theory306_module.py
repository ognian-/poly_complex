"""Actual right matrix-factor modules for the linearized deformation client."""
import sympy as s
from theory306_deformation import constraints,complex_at,serial
from theory304_native import _rational

def construct(packet):
    if type(packet)!=dict or set(packet)!={'matrix_size','projection_rank'}:raise ValueError('matrix_size and projection_rank required')
    n,k=packet['matrix_size'],packet['projection_rank']
    if type(n)!=int or type(k)!=int or not 1<=n<=8 or not 1<=k<=n:raise ValueError('1<=rank<=size<=8 required')
    p=s.diag(*([1]*k+[0]*(n-k)))
    data=complex_at(constraints(),[1,0,1],[0,1,1]);J,D=data['J'],data['d1']
    # p M_n has k*n ordinary complex matrix-entry coordinates. Tensoring a
    # scalar map is genuinely right-M_n-linear, not an arbitrary weighting.
    e=k*n;Jc=s.kronecker_product(J,s.eye(e));Dc=s.kronecker_product(D,s.eye(e))
    assert Dc*Jc==s.zeros(e,3*e)
    ordinary=[3*e-Jc.rank(),4*e-Dc.rank()-Jc.rank(),e-Dc.rank()]
    trace=[s.Rational(h,n*n) for h in ordinary]
    assert trace==[s.Rational(k,n),s.Rational(k,n),0]
    r=data['quadratic_residual'];ell=s.Matrix([3,1,2,0])
    assert (ell.T*r)[0]*p==4*p and p*p==p and p.T==p
    return {'schema':'Theory306FiniteModuleDeformation-v1','factor':f'M_{n}(C)',
      'projection':serial(p),'trace_normalization':f'Tr/{n}',
      'ordinary_chain_degree':[0,1,2],'ordinary_complex_dimensions':[3*e,4*e,e],
      'von_Neumann_chain_dimensions':[str(s.Rational(m*k,n)) for m in (3,4,1)],
      'ordinary_cohomology_dimensions':ordinary,'von_Neumann_cohomology_dimensions':[str(v) for v in trace],
      'obstruction_pairing':serial(4*p),'nonlinear_module_polynomial_lift_constructed':False,
      'meaning':'coefficient extension of an existing scalar deformation complex',
      'automatic_promotions':0}

def receipt():
    witness=construct({'matrix_size':2,'projection_rank':1})
    x=s.Matrix([[1,0],[0,0]]);a=s.Matrix([[0,1],[0,0]]);B=s.diag(1,2)
    assert (x*a)*B != (x*B)*a
    U=s.Matrix([[0,-1],[1,0]]);p=x;p2=U*p*U.T
    assert p2==s.diag(0,1) and U*(x*a)==(U*x)*a
    full=construct({'matrix_size':2,'projection_rank':2})
    return {'schema':'Theory306MatrixModuleChecks-v1','half_rank':witness,'full_rank_control':full,
      'right_multiplication_noncentral_fails_linearity':True,'unitary_left_transport_checked':True,
      'integer_chain_degree_replaced_by_fraction':False,'arbitrary_irrational_trace_constructed':False,
      'automatic_promotions':0}

if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('theory306-module.json',json_data(receipt()))
