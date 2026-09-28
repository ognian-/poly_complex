"""Exact noncentral-unit transition companions; written proof is all-order."""
import sympy as s

def audit():
    theta=s.diag(0,1);u=s.eye(2)-2*theta;delta=1
    B=s.Matrix([[2,1],[1,1]])
    # s=0 commutes with theta; A=-B theta, X=2A+B.
    # This test checks the quadratic identity, not native field embeddings.
    A=-B*theta;X=2*A+B;d=X*theta-theta*X
    assert d==(u*B*u-delta*B)/2
    assert u*d*u==-d
    c=B*d
    for n in range(1,9):
        word=B**n
        for j in range(n-1,-1,-1):word=word*B**(-j)*d*B**j
        assert word==c**n
    assert c**2!=B**2*d**2
    # The all-order word identity holds for arbitrary units independently
    # of commutation between A,B, which this hostile model does not assume.
    return {'schema':'Theory295NativeTransition-v1',
      'quadratic_identity':'d=(uBu-delta B)/2',
      'involution':'Ad_u; sigma(B)=B+2d/delta; sigma(d)=-d',
      'ordered_transition_orders_checked':list(range(1,9)),
      'all_orders_authority':'native word induction in theory295-solid.md',
      'matrix_is_native_field_model':False,
      'noncentral_power_hostile_rejected':True,
      'joint_PBW_proved':False,'solid_comparison':False,'automatic_promotions':0}

if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('theory295-solid.json',json_data(audit()))
