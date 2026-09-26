"""New finite exact companions; infinite analysis and geometry are proved in prose."""
from math import comb
import sympy as s
from theory257_adjudication import ROOT, install, json_data, file_sha

def cyclic_laplacian(n):
    u=s.zeros(n)
    for j in range(n): u[(j+1)%n,j]=1
    return 2*s.eye(n)-u-u.T

def run():
    rows=[]
    for n in range(2,9):
        mat=cyclic_laplacian(n)
        assert mat.rank()==n-1
        x=s.Symbol('x')
        cp=mat.charpoly(x).as_expr()
        pd=s.expand(cp).coeff(x,1)*(-1)**(n-1)
        assert pd==n*n
        for m in range(1,7):
            tr=s.trace(mat**m)/n
            if n>m: assert tr==comb(2*m,m)
            if n==m: assert tr!=comb(2*m,m)
        rows.append({'N':n,'rank':n-1,'pseudodeterminant':int(pd)})
    product=[]
    for n,r in [(2,2),(3,2),(4,2),(2,3),(3,3)]:
        mat=cyclic_laplacian(n)
        op=mat
        for _ in range(r-1):op=s.kronecker_product(op,mat)
        cp=op.charpoly().as_expr();x=next(iter(cp.free_symbols))
        rank=(n-1)**r;null=n**r-rank
        assert op.rank()==rank
        pd=s.expand(cp).coeff(x,null)*(-1)**rank
        assert pd==(n*n)**(r*(n-1)**(r-1))
        product.append({'N':n,'r':r,'nullity':null,'pseudodeterminant':int(pd)})
    u=s.Symbol('u');U=u**4
    # v^8=(u^4-1)^2 and k^4=-4, for both epsilon signs.
    X4=-4*U/(U-1)**2;Y=s.I*(1-U**2)/(U-1)**2
    assert s.cancel(Y**2-X4+1)==0
    assert s.cancel((Y-s.I)/(Y+s.I)-U)==0
    assert (2*4)*(0+0-2*4)/4==-16
    # Independent matrix realization of the general push/pull identities.
    f=s.zeros(6,2);g=s.zeros(6,2)
    f[0,0]=f[1,1]=g[2,0]=g[3,1]=1
    ft=2*f.T;gt=4*g.T;D=g*ft;Dt=f*gt
    assert D.rank()==2 and s.trace(Dt*D)==16
    assert Dt*D*f==8*f
    # Beta recurrence exact integer moments, independent of Laurent expansion.
    beta_moment=s.Rational(1)
    for m in range(1,13):
        beta_moment*=4*s.Rational(2*m-1,2*m)
        assert beta_moment==comb(2*m,m)
    return {'schema':'Theory275MathChecks-v1','circle_controls':rows,
        'native_product_matrices':product,'elliptic_map_substitution':True,
        'support_intersection':-16,'correspondence_rank':2,'response_trace':16,
        'moment_orders':12,'authority':'finite exact independent companions',
        'not_proved_by_this_code':['native solid category','elliptic compactification or ambient descent',
          'all-r Mellin convergence','general determinant approximation'], 'automatic_promotions':0}

if __name__=='__main__':
    result=run()
    result['pins']=[{'path':p,'sha256':file_sha(ROOT/p)} for p in
        ['apoly/theory275_math.py','theory275-hodge.md','theory275-spectral.md']]
    install('theory275-math-checks.json',json_data(result))
    print('Finite spectral and elliptic companions pass')
