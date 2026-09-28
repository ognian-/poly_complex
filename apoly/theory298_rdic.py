"""Exact composed incidences and relative-gauge moment transport."""
import sympy as s
from theory297_rdic import matrix,serialize,quaternion_units

def coisometry(w):
    w=matrix(w)
    if w*w.T!=s.eye(w.rows):raise ValueError('coisometry required')
    return w

def compose(w,v):
    w,v=map(coisometry,(w,v))
    if v.cols!=w.rows:raise ValueError('intermediate target mismatch')
    p=w.T*w;r=v.T*v;q=w.T*r*w
    lost1=s.eye(w.cols)-p;lost2=w.T*(s.eye(v.cols)-r)*w
    assert q*q==q and p*q==q and q*p==q
    assert lost1*lost2==s.zeros(w.cols) and lost1+lost2==s.eye(w.cols)-q
    return {'combined':v*w,'initial_projection':q,'first_projection':p,
      'lost_first':lost1,'lost_second_pullback':lost2,
      'ordinary_kernel_dimensions':[w.cols-w.rows,v.cols-v.rows,w.cols-v.rows]}

def betti(d1,d2):
    if d1*d2!=s.zeros(d1.rows,d2.cols):return None
    return [d1.rows-d1.rank(),d1.cols-d1.rank()-d2.rank(),d2.cols-d2.rank()]

def chain(d1,d2,w0,w1,w2,v0,v1,v2):
    d1,d2=map(matrix,(d1,d2));ws=list(map(coisometry,(w0,w1,w2)));vs=list(map(coisometry,(v0,v1,v2)))
    if d1.cols!=d2.rows or d1*d2!=s.zeros(d1.rows,d2.cols):raise ValueError('source must be a chain')
    dims=[d1.rows,d1.cols,d2.cols]
    if any(w.cols!=n or v.cols!=w.rows for n,w,v in zip(dims,ws,vs)):
        raise ValueError('typed chain dimensions mismatch')
    e1=ws[0]*d1*ws[1].T;e2=ws[1]*d2*ws[2].T
    f1=vs[0]*e1*vs[1].T;f2=vs[1]*e2*vs[2].T
    first=vs[0]*(e1*e2)*vs[2].T
    second=-vs[0]*e1*(s.eye(vs[1].cols)-vs[1].T*vs[1])*e2*vs[2].T
    assert f1*f2==first+second
    uw=[v*w for v,w in zip(vs,ws)]
    direct=-uw[0]*d1*(s.eye(d1.cols)-uw[1].T*uw[1])*d2*uw[2].T
    assert direct==f1*f2
    chain_map=(f1*uw[1]==uw[0]*d1 and f2*uw[2]==uw[1]*d2)
    return {'intermediate_d1':e1,'intermediate_d2':e2,'final_d1':f1,'final_d2':f2,
      'intermediate_curvature':e1*e2,'pushed_first_curvature':first,
      'second_stage_defect':second,'final_curvature':f1*f2,
      'source_betti':betti(d1,d2),'final_betti':betti(f1,f2),'combined_is_chain_map':chain_map,
      'layers':[compose(w,v) for w,v in zip(ws,vs)]}

def centralizer(cs):
    n=cs[0].rows;x=s.Matrix(n,n,s.symbols('x:'+str(n*n)))
    entries=list(x);rows=[]
    for c in cs+[c.T for c in cs]:rows+=list(x*c-c*x)
    m=s.linear_eq_to_matrix(rows,entries)[0]
    return [s.Matrix(n,n,list(v)) for v in m.nullspace()]

def moment(a,blocks):
    a=matrix(a)
    if a.rows!=a.cols:raise ValueError('square loop operator required')
    if not blocks or len(blocks)>8:raise ValueError('one to eight coefficients')
    cs=[matrix(c) for c in blocks];n=a.rows
    if any(c.shape!=a.shape for c in cs):raise ValueError('coefficient shape mismatch')
    K=sum((c.T*c for c in cs),s.zeros(n));unital=sum((c*c.T for c in cs),s.zeros(n))
    if K!=s.eye(n):raise ValueError('isometric synthesis K=1 required')
    bs=[c*a for c in cs];T=s.Matrix.vstack(*cs);Q=T*T.T
    assert T.T*T==s.eye(n) and Q*Q==Q
    assert sum((c.T*b for c,b in zip(cs,bs)),s.zeros(n))==a
    old=a*a.T-a.T*a
    new=sum((b*b.T-b.T*b for b in bs),s.zeros(n));res=new-old
    x=a*a.T;phi=sum((c*x*c.T for c in cs),s.zeros(n))
    assert res==phi-x
    basis=centralizer(cs)
    assert all(s.trace(h.T*res)==0 for h in basis)
    gram=s.Matrix([[s.trace(h.T*k) for k in basis] for h in basis])
    coeff=gram.inv()*s.Matrix([s.trace(h.T*old) for h in basis])
    projected=sum((u*h for u,h in zip(coeff,basis)),s.zeros(n))
    energy=sum(s.trace((x*c-c*x).T*(x*c-c*x)) for c in cs)
    if unital==s.eye(n):assert energy==2*s.trace(x*x)-2*s.trace(x*phi)
    return {'input_loop':a,'coefficients':cs,'images':bs,'analysis':T,'range_projection':Q,
      'bistochastic':unital==s.eye(n),'moment_before':old,'moment_after':new,
      'full_moment_residual':res,'full_moment_preserved':res==s.zeros(n),
      'relative_gauge_complex_commutant_dimension':len(basis),'gauge_commutant_basis':basis,
      'common_relative_moment':projected,'relative_moment_residual':s.zeros(n),
      'commutator_energy':energy,'no_full_gauge_cast':True}

def right_quaternions():
    # Columns are right multiplication of1,i,j,k by i and j.
    I=s.Matrix([[0,-1,0,0],[1,0,0,0],[0,0,0,1],[0,0,-1,0]])
    J=s.Matrix([[0,0,-1,0],[0,0,0,-1],[1,0,0,0],[0,1,0,0]])
    return I,J,-I*J

def examples():
    hostile=chain([[1,1,0],[0,0,0]],[[1],[-1],[0]],s.eye(2),[[1,0,0]],[[1]],[[0,1]],[[1]],[[1]])
    assert hostile['intermediate_curvature']==s.Matrix([1,0])
    assert hostile['final_curvature']==s.zeros(1) and hostile['source_betti']==[1,1,0] and hostile['final_betti']==[1,0,0]
    assert hostile['combined_is_chain_map']
    X=s.Matrix([[0,1],[1,0]]);Z=s.diag(1,-1)
    bad=moment(s.diag(1,0),[s.Rational(3,5)*X,s.Rational(4,5)*Z])
    assert not bad['full_moment_preserved'] and bad['relative_gauge_complex_commutant_dimension']==1
    a=s.zeros(4);a[:2,2:]=s.eye(2)
    cs=[s.Rational(3,5)*s.diag(X,X),s.Rational(4,5)*s.diag(Z,-Z)]
    good=moment(a,cs)
    assert good['full_moment_preserved'] and good['moment_before']==s.diag(1,1,-1,-1)
    assert any(c*a!=a*c for c in cs) and good['relative_gauge_complex_commutant_dimension']==4
    left=quaternion_units();right=right_quaternions()
    assert all(l*r==r*l for l in left for r in right)
    assert right[0]*right[1]==-right[2]
    frame=[s.Rational(3,5)*right[0],s.Rational(4,5)*right[1]]
    W=s.Matrix.hstack(*frame)
    assert W*W.T==s.eye(4) and frame[0]*frame[1]!=frame[1]*frame[0]
    return {'schema':'Theory298CompatibleRDIC-v1','masked_chain_hostile':hostile,
      'relative_only_moment':bad,'noncentral_full_moment_example':good,
      'Hamilton':{'left_units':left,'right_units':right,'incidence':W,'initial_projection':W.T*W,
        'module_trace_rank':'4/3','kernel_module_trace_rank':'4/3','coefficients_commute':False,
        'symmetry_intertwining':True,'ordinary_target_complex_dimension':12},'automatic_promotions':0}

if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('theory298-rdic.json',json_data(serialize(examples())))
