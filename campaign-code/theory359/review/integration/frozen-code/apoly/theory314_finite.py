"""Finite boundary census and a quotient-differential realization separator."""
import sympy as s
from theory257_adjudication import ROOT,install,json_data,file_sha

def tropical():
    x,y,e,u,t,a,b=s.symbols('x y e u t a b')
    f=(x-1)*(e*x-1)*(e*x-1-e)
    roots=[s.Integer(1),1/e,(1+e)/e]
    assert all(s.cancel(f.subs(x,r))==0 for r in roots)
    assert s.expand(f.subs(e,0))==x-1
    scaled=s.cancel(e*f.subs(x,u/e))
    initial=s.factor(scaled.subs(e,0))
    assert initial==u*(u-1)**2
    assert s.degree(f,x)==3
    assert s.factor(s.resultant(f,y-x,y))==-s.expand(f) or s.factor(s.resultant(f,y-x,y))==s.factor(f)
    assert s.discriminant(f,x)!=0
    # Minkowski sum of [0,3]x{0} and [(1,0),(0,1)] has area3.
    poly=[(0,1),(3,1),(4,0),(1,0)]
    area=s.Rational(abs(sum(poly[i][0]*poly[(i+1)%4][1]-poly[(i+1)%4][0]*poly[i][1] for i in range(4))),2)
    assert area==3
    # No affine branch of u^3-3u=t; full trace zero, any proper trace is +/-one branch.
    coeff=s.Poly(s.expand((a*t+b)**3-3*(a*t+b)-t),t).all_coeffs()
    gb=s.groebner(coeff,a,b)
    assert list(gb)==[1]
    critical=s.solve(s.diff(u**3-3*u,u),u)
    values=[(u**3-3*u).subs(u,v) for v in critical]
    assert set(values)=={-2,2}
    return {'schema':'Theory314FiniteCandidateCensus-v1',
      'escape':{'family':str(s.expand(f)),'second_equation':'y-x=0',
                'parameter_guard':'epsilon != 0,1,-1 for three distinct torus points',
                'generic_roots':list(map(str,roots)),'generic_mixed_volume':3,
                'persistent_limit_points':1,'escaped_branches':2,
                'escaped_valuation':[-1,-1],'rescaled_initial':str(initial),
                'initial_torus_root':1,'initial_multiplicity':2,
                'identity':'3 = 1 + 2, not 1 + 1 after multiplicity erasure'},
      'trace':{'family':'u^3-3u=t','critical_values':sorted(map(int,values)),
               'monodromy':'S3: connected degree3 polynomial cover with simple branch transpositions',
               'complete_trace':0,'no_proper_affine_trace':'exact affine-branch coefficient ideal is (1)',
               'hostile':'u^4=t has proper opposite-pair trace0; cyclic monodromy is not S4',
               'pointwise_test_insufficient':'at t=0 the branch u=0 has trace0 and second derivative0'},
      'scope':'two named finite algebraic families; not all cycle candidates, no universal monodromy test',
      'automatic_promotions':0}

def quotient():
    # weight2 basis (x dx, y dx, x dy, y dy)
    M=s.Matrix([[2,0,0],[0,1,0],[0,1,0],[0,0,2]])
    eta=s.Matrix([0,-1,1,0])
    assert M.rank()==3 and M.row_join(eta).rank()==4
    obstruction=s.Matrix([[0,-1,1,0]])
    assert obstruction*M==s.zeros(1,3) and (obstruction*eta)[0]==2
    x,y=s.symbols('x y')
    assert s.diff(x,x)-s.diff(-y,y)==2  # d(x dy-y dx)
    return {'schema':'Theory314QuotientDifferential-v1',
      'coefficient':'Q','quotient':'A2/(x,y)->(-x,-y), coordinate ring Q[u,v,w]/(uw-v^2)',
      'weight2_invariant_basis':['x dx','y dx','x dy','y dy'],
      'Kahler_image_matrix':[[int(M[i,j]) for j in range(3)] for i in range(4)],
      'invariant_rank':4,'image_rank':3,'weight2_cokernel_dimension':1,
      'witness':'eta=x dy-y dx','annihilator':[0,-1,1,0],
      'witness_residual':2,'exterior_derivative':'2 dx wedge dy (not closed)',
      'positive_law':'weight2 invariant closed forms are exactly the Kahler image',
      'smooth_control':'A1/mu2 has invariant x^(2k+1)dx = u^k du/2',
      'free_control':'Gm/mu2 uses the same formula for all integer k; finite etale descent',
      'distinction':'eta descends reflexively but not as a weight2 quotient Kahler differential',
      'not_claimed':['Hodge class from eta','all invariant forms fail descent','all quotient torsion computed'],
      'automatic_promotions':0}

def quotient_form(coefficients):
    if type(coefficients) is not list or len(coefficients)!=4 or any(type(x) is not int for x in coefficients):
        raise ValueError('four literal integer coefficients in the named weight2 basis required')
    a,b,c,d=coefficients
    residual=c-b
    return {'coefficients':coefficients[:],'closed':residual==0,'Kahler_realizable':residual==0,
            'exterior_derivative_coefficient':residual,
            'quotient_primitive_coefficients':list(map(str,[s.Rational(a,2),s.Integer(b),s.Rational(d,2)])) if residual==0 else None,
            'primitive_basis':['u','v','w'],'scope':'weight2 A2/mu2 only, not arbitrary quotient descent',
            'automatic_promotions':0}

if __name__=='__main__':
    for name,fun in [('finite',tropical),('quotient',quotient)]:
        out=fun();out['producer']={'path':'apoly/theory314_finite.py','sha256':file_sha(ROOT/'apoly/theory314_finite.py')}
        install('theory314-'+name+'-v2.json',json_data(out))
    print('PASS finite escape multiplicity, trace guard and quotient cotorsion')
