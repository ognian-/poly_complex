"""Actual square/pentagon integral cancellation and lossless response spectra."""
import sympy as s
from theory293_circulation import pilot
from theory296_circulation import unit_cancel
from theory297_rdic import serialize

def packet(n):
    native=pilot(n);d1=s.Matrix(native['d1']);d2=s.Matrix(native['d2'])
    c=unit_cancel(d1);T,R=c['T'],c['R']
    u=R*d1*T;v=T.inv()*d2
    assert v[0,0]==0 and u*v==s.zeros(n,1)
    g1=T.T*T;g0=R.inv().T*R.inv()
    L=d1.T*d1+d2*d2.T
    transformed=g1.inv()*u.T*g0*u+v*v.T*g1
    assert transformed==T.inv()*L*T and g1*transformed==transformed.T*g1
    reduced_d1=c['reduced'];reduced_d2=v[1:,:]
    assert reduced_d1*reduced_d2==s.zeros(n-1,1)
    # Actual square/pentagon boundary and retained integral face filler.
    reduced_cycle=c['p1']*d2
    assert reduced_cycle==reduced_d2 and c['i1']*reduced_cycle==d2
    z=s.Symbol('z');A=transformed[:1,:1];B=transformed[:1,1:]
    C=transformed[1:,:1];D=transformed[1:,1:]
    response=z*s.eye(n-1)-D-C*B/(z-A[0,0])
    char=s.factor((z*s.eye(n)-L).det())
    response_identity=s.factor((z-A[0,0])*response.det())
    assert response_identity==char
    naive=reduced_d1.T*reduced_d1+reduced_d2*reduced_d2.T
    return {'native':native,'original_boundary':d1,'face_boundary':d2,
       'integral_reduced_boundary':reduced_d1,'integral_reduced_face':reduced_d2,
       'transformed_metrics':{'G1':g1,'G0':g0},'full_laplacian':L,
       'full_characteristic_polynomial':str(char),'full_spectrum':{str(k):int(v) for k,v in L.eigenvals().items()},
       'response_pole':A[0,0],'rational_response':response,
       'response_identity':str(response_identity),'full_trace':s.trace(L),
       'naive_reduced_trace':s.trace(naive),'filler_lift_checked':True,
       'directed_native_history_preserved_by_linear_cancellation':False}

def build():
    from theory257_adjudication import install,json_data
    out={'schema':'Theory297CirculationResponse-v1','square':packet(4),'pentagon':packet(5),
         'automatic_promotions':0,'group_or_tube_binding':False}
    install('theory297-circulation.json',json_data(serialize(out)))

if __name__=='__main__':build()
