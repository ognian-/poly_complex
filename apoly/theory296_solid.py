"""Finite exact tests of the written involutive-factorization theorem."""
import sympy as s
from theory257_adjudication import install,json_data

def exp_nil(N):
    out=s.eye(N.rows); p=s.eye(N.rows)
    for k in range(1,N.rows+1):
        p=p*N;out+=p/s.factorial(k)
    assert p==s.zeros(N.rows)
    return out

def log_unipotent(J):
    N=J-s.eye(J.rows);p=s.eye(J.rows);out=s.zeros(J.rows)
    for k in range(1,J.rows+1):
        p=p*N;out+=(-1)**(k+1)*p/k
    assert p==s.zeros(J.rows)
    return out

def certificate(B,U):
    n=B.rows;assert U*U==s.eye(n)
    sig=lambda X:U*X*U
    J=B.inv()*sig(B);ell=log_unipotent(J);C=B*exp_nil(ell/2)
    assert sig(ell)==-ell and sig(C)==C
    assert C*exp_nil(-ell/2)==B
    D=(sig(B)-B)/2
    sinh=(exp_nil(ell/2)-exp_nil(-ell/2))/2
    assert D==C*sinh
    assert B*D==C*exp_nil(-ell/2)*C*sinh
    return {'dimension':n,'odd_log_nonzero':ell!=s.zeros(n),
      'invariant_odd_commute':C*ell==ell*C,
      'invalid_reordering_rejected':B*D!=C*C*exp_nil(-ell/2)*sinh}

def run():
    rows=[]
    for n in (3,4,5,6):
        B=s.Matrix(n,n,lambda i,j:0 if i>j else (i+2 if i==j else i+2*j+1))
        U=s.diag(*[(-1)**i for i in range(n)])
        rows.append(certificate(B,U))
    assert all(r['invalid_reordering_rejected'] for r in rows)
    value={'schema':'Theory296NativeCompletion-v1','tests':rows,
      'authority':'written general native proof; matrices test order, not native faithfulness',
      'ordinary_completion_only':True,'solid_comparison':False,'automatic_promotions':0}
    install('theory296-solid.json',json_data(value));return value
if __name__=='__main__':print(run())
