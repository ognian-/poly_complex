"""Integral unit cancellation; exact finite spectral hostile controls."""
import sympy as s
from theory257_adjudication import install,json_data

def unit_cancel(D):
    D=s.Matrix(D);m,n=D.shape
    if m<2 or n<2:raise ValueError('at least two rows and columns')
    if any(x.is_Integer is not True for x in D):raise ValueError('Z matrix required')
    a=D[0,0]
    if a not in (-1,1):raise ValueError('integral unit pivot required')
    b,c,E=D[:1,1:],D[1:,:1],D[1:,1:]
    T=s.eye(n);T[:1,1:]=-b/a
    R=s.eye(m);R[1:,:1]=-c/a
    reduced=E-c*b/a
    i1=T[:,1:];i0=R.inv()[:,1:];p1=T.inv()[1:,:];p0=R[1:,:]
    h=s.zeros(n,m);h[0,0]=1/a
    assert D*i1==i0*reduced and p0*D==reduced*p1
    assert p1*i1==s.eye(n-1) and p0*i0==s.eye(m-1)
    assert s.eye(n)-i1*p1==h*D and s.eye(m)-i0*p0==D*h
    assert h*i0==s.zeros(n,m-1) and p1*h==s.zeros(n-1,m)
    return {'reduced':reduced,'T':T,'R':R,'i1':i1,'i0':i0,'p1':p1,'p0':p0,'h':h}

def run():
    D=s.Matrix([[1,2],[3,7]]);a=unit_cancel(D)
    T,R=a['T'],a['R'];newD=R*D*T
    G1=T.T*T;G0=R.inv().T*R.inv()
    oldL=D.T*D;newL=G1.inv()*newD.T*G0*newD
    assert newL==T.inv()*oldL*T
    assert newL.trace()==63 and (newD.T*newD).trace()==2
    for target in (s.Matrix([2,5]),s.Matrix([1,0]),s.Matrix([-3,7])):
        w=a['reduced'].inv()*a['p0']*target
        assert D*(a['i1']*w+a['h']*target)==target
    result={'schema':'Theory296IntegralCancellation-v1','pivot':'unit in Z',
      'D':D.tolist(),'reduced':a['reduced'].tolist(),'full_laplacian_trace':63,
      'erased_metric_cross_block_trace':2,'integral_filler_reconstruction':True,
      'native_directed_pasting':False,'matched_Mellin_receiver':'literal finite/Gamma direct sum only',
      'automatic_promotions':0}
    # SymPy integers serialized explicitly rather than approximate floats.
    result['D']=[[int(x) for x in row] for row in result['D']]
    result['reduced']=[[int(x) for x in row] for row in result['reduced']]
    install('theory296-circulation.json',json_data(result));return result
if __name__=='__main__':print(run())
