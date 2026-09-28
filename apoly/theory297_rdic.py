"""Exact rational projection incidences, module witness, and chain leakage."""
import sympy as s

def matrix(data):
    a = s.Matrix(data)
    if not a.rows or not a.cols or max(a.shape)>24:
        raise ValueError('nonempty matrices at most24 per axis')
    if any(x.is_Rational is not True for x in a):
        raise ValueError('exact rational matrices required')
    return a

def incidence(projection, blocks):
    p=matrix(projection)
    if p.rows!=p.cols or p.T!=p or p*p!=p:
        raise ValueError('orthogonal rational target projection required')
    if not blocks or len(blocks)>8:raise ValueError('one to eight incidences')
    tt=[matrix(t) for t in blocks]
    if any(t.rows!=p.rows or p*t!=t for t in tt):
        raise ValueError('every incidence must land in the supplied target')
    B=s.Matrix.hstack(*tt)
    if B.cols>48:raise ValueError('total source width at most48')
    S=B*B.T;G=B.T*B;R=p-S;full=B.rank()==p.rank()
    out={'projection':p,'synthesis':B,'frame':S,'gram':G,'residual':R,
         'parseval':R==s.zeros(p.rows),'full_target_range':full,
         'target_rank':p.rank(),'source_dimension':B.cols,
         'kernel_dimension':B.cols-B.rank(),
         'weighted_traces':[s.trace(t.T*t) for t in tt]}
    if full:
        V=(S+s.eye(p.rows)-p).inv()*B;Q=B.T*V
        assert B*V.T==p and Q*Q==Q and Q.T==Q
        out.update(dual=V,initial_projection=Q)
    return out

def quaternion_units():
    I=s.Matrix([[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]])
    J=s.Matrix([[0,0,-1,0],[0,0,0,1],[1,0,0,0],[0,-1,0,0]])
    return I,J,I*J

def chain_residual(d1,d2,w0,w1,w2):
    d1,d2,w0,w1,w2=map(matrix,(d1,d2,w0,w1,w2))
    if d1*d2!=s.zeros(d1.rows,d2.cols):raise ValueError('source must be a chain')
    if any(w*w.T!=s.eye(w.rows) for w in (w0,w1,w2)):
        raise ValueError('coisometries required')
    q=w1.T*w1
    product=(w0*d1*w1.T)*(w1*d2*w2.T)
    leakage=-w0*d1*(s.eye(q.rows)-q)*d2*w2.T
    assert product==leakage
    return product

def quaternion_module_example():
    e=s.diag(1,0,0);p=s.kronecker_product(s.eye(4),e)
    a=s.Rational(3,5);b=s.Rational(4,5)
    # Source E is pM^4; zero columns embed it into the free ambient module.
    packet=incidence(p,[a*p,b*p])
    I,J,K=(s.kronecker_product(u,e) for u in quaternion_units())
    assert I*I==J*J==K*K==I*J*K==-p
    assert all(t*u==u*t for t in (a*p,b*p) for u in (I,J,K))
    return {'module_trace_rank':s.trace(p)/3,
            'source_module_trace_rank':2*s.trace(p)/3,
            'kernel_module_trace_rank':s.trace(p)/3,
            'weighted_trace_contributions':[s.trace(a*a*p)/3,s.trace(b*b*p)/3],
            'ordinary_complex_dimension':12,
            'parseval':packet['parseval'],'hamilton_intertwining':True}

def serialize(value):
    if isinstance(value,s.MatrixBase):return [[str(x) for x in row] for row in value.tolist()]
    if isinstance(value,dict):return {k:serialize(v) for k,v in value.items()}
    if isinstance(value,(list,tuple)):return [serialize(v) for v in value]
    if isinstance(value,s.Basic):return str(value)
    return value

def evidence():
    q=quaternion_module_example()
    # An actual d^2=0 source with nonzero compressed d^2.
    r=chain_residual([[1,1]],[[1],[-1]],[[1]],[[1,0]],[[1]])
    assert r==s.ones(1)
    equal_trace=incidence(s.eye(2),[s.diag(s.Rational(6,5),s.Rational(4,5))])
    # Equal trace is tested separately with two actual projections.
    p=s.diag(1,0);other=s.ones(2)/2
    assert p.trace()==other.trace() and p!=other and other*other==other
    return serialize({'schema':'Theory297ProjectionIncidence-v1',
       'hamilton_module':q,'chain_leakage':r,
       'equal_trace_unequal_projections':[p,other],
       'nonparseval_dual':equal_trace,'automatic_promotions':0})

if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('theory297-rdic.json',json_data(evidence()))
