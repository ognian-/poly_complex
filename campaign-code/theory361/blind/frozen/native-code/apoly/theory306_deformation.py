"""Native marked-ruler deformation complex and second-order obstruction.

Actual polynomial relations are checked before they create degree-two arrows.
No Jacobian kernel is identified with an integrable motion.
"""
import sympy as s
from theory304_native import _rational

X,Y,T=s.symbols('X Y t',real=True)
VARIABLES=(X,Y,T)

def constraints(R=s.Rational(1,2),rho=s.Integer(1),a=s.Rational(1,2),b=-s.Rational(3,2)):
    u,v=T-s.Rational(1,2),T+s.Rational(1,2)
    return s.Matrix([u*u+R*R+a-2*rho*(u*X-R*Y),
                     v*v+R*R+b-2*rho*(R*X+v*Y),X*X+Y*Y-1])

def complex_at(F,point,direction,relation=None):
    if len(point)!=3 or len(direction)!=3:raise ValueError('three coordinates required')
    p=dict(zip(VARIABLES,point));v=s.Matrix(direction)
    if any(s.simplify(f.subs(p))!=0 for f in F):raise ValueError('native zero required')
    L=s.eye(3).col_join(s.Matrix([[X,Y,0]]))
    G=L*F
    S=s.Matrix([[-X,-Y,0,1]]) if relation is None else s.Matrix(relation)
    if S.shape!=(1,4) or any(s.expand(z)!=0 for z in S*G):
        raise ValueError('supplied polynomial relation is false')
    J=G.jacobian(VARIABLES).subs(p);D=S.subs(p)
    if D*J!=s.zeros(1,3):raise AssertionError('chain square failed')
    if J*v!=s.zeros(4,1):raise ValueError('direction is not infinitesimally tangent')
    r=s.Matrix([(v.T*s.hessian(f,VARIABLES).subs(p)*v)[0]/2 for f in G])
    assert D*r==s.zeros(1,1)
    left=J.T.nullspace()
    values=[s.factor((ell.T*r)[0]) for ell in left]
    solvable=J.row_join(-r).rank()==J.rank()
    J0=F.jacobian(VARIABLES).subs(p);L0=L.subs(p)
    assert J==L0*J0
    Q=(L0.T*L0).inv()*L0.T
    P=L0*Q
    W=Q.T*Q+s.eye(4)-P
    assert L0.T*W*L0==s.eye(3)
    assert J.T*W*J==J0.T*J0
    assert all(W[:i,:i].det()>0 for i in range(1,5))
    return {'F':F,'G':G,'J':J,'d1':D,'direction':v,'quadratic_residual':r,
      'obstruction_covectors':left,'obstruction_values':values,
      'second_order_lift_exists':solvable,
      'cohomology_dimensions':[3-J.rank(),4-D.rank()-J.rank(),1-D.rank()],
      'constraint_embedding':L0,'constraint_retraction':Q,'compatible_metric':W,
      'raw_metric_hessian_difference':J.T*J-J0.T*J0}

def serial(x):
    if isinstance(x,s.MatrixBase):return [[str(z) for z in row] for row in x.tolist()]
    if isinstance(x,dict):return {k:serial(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [serial(v) for v in x]
    if isinstance(x,s.Basic):return str(x)
    return x

def construct(packet):
    if type(packet)!=dict or set(packet)!={'R','rho','a','b','point','direction'}:
        raise ValueError('exact parameters, point and direction required')
    pars=[_rational(packet[k]) for k in ('R','rho','a','b')]
    R,rho,a,b=pars
    if R<0 or rho<=0 or rho*rho-a<=0 or rho*rho-b<=0:raise ValueError('geometric circle guards')
    for key in ('point','direction'):
        if type(packet[key]) is not list or len(packet[key])!=3:raise ValueError('three coordinates required')
    point=[_rational(z) for z in packet['point']]
    direction=[_rational(z) for z in packet['direction']]
    data=complex_at(constraints(*pars),point,direction)
    return {'schema':'Theory306MarkedRulerDeformation-v1','data':serial(data),
      'degrees':[0,1,2],'ambient_geometric_dimension':2,
      'supplied_relation_complete_resolution':False,'actual_motion_inferred':False,
      'automatic_promotions':0}

def receipt():
    c=complex_at(constraints(),[1,0,1],[0,1,1])
    assert c['cohomology_dimensions']==[1,1,0] and not c['second_order_lift_exists']
    # A direct cokernel witness avoids basis-dependent normalization.
    ell=s.Matrix([3,1,2,0]);assert ell.T*c['J']==s.zeros(1,3)
    assert (ell.T*c['quadratic_residual'])[0]==4
    ep=s.symbols('epsilon',real=True)
    F=constraints();path={X:1,Y:ep,T:1+ep}
    residual=F.subs(path).applyfunc(s.expand)
    assert residual==s.Matrix([ep**2,-ep**2,ep**2])
    # Eliminate X,Y nonlinearly and compare the obstructed residual.
    u,v=T-s.Rational(1,2),T+s.Rational(1,2);q=u*v+s.Rational(1,4)
    a=u*u+s.Rational(3,4);b=v*v-s.Rational(5,4)
    xs=(v*a+b/2)/(2*q);ys=(-a/2+u*b)/(2*q)
    g=s.factor(xs*xs+ys*ys-1)
    assert s.simplify(g-(T*T-1)**2/(2*T*T))==0
    assert s.limit(g/(T-1)**2,T,1)==2
    return {'schema':'Theory306DeformationChecks-v1','singular':serial(c),
      'fixed_cokernel_witness':[3,1,2,0],'obstruction_pairing':4,
      'affine_path_residual':serial(residual),'reduced_nonlinear_residual':str(g),
      'reduced_second_order_coefficient':2,'automatic_promotions':0,
      'authority':'exact identities and written second-order deformation argument; pending independent review'}

if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('theory306-deformation.json',json_data(receipt()))
