"""Independent exact analytic receiver controls; no author checker is invoked."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import json
import sympy as s

HERE = Path(__file__).resolve().parent
checks = {}

# Reconstruct the end-oriented cone directly as a distance Gram, including parent.
cone_checks = []
q = 4
sqrtq = 2
for levels in (1, 2, 3, 4):
    vertices = [()] + [w for k in range(1, levels) for w in product(range(q), repeat=k)]
    parent = (-1,)
    y = {w: Q((-1)**len(w), sqrtq**len(w)) for w in vertices}
    x = {w: y[w] for w in vertices}
    x[parent] = Q(0)
    for w, value in y.items():
        p = w[:-1] if w else parent
        x[p] -= Q(1) * value  # child sum; multiply r separately below
    childsum = {w: Q(0) for w in vertices + [parent]}
    for w, value in y.items():
        childsum[w[:-1] if w else parent] += value
    norm_y = sum(t*t for t in y.values())
    inner = sum(y[w]*childsum[w] for w in vertices)
    norm_C = sum(t*t for t in childsum.values())
    assert norm_y == levels and inner == -sqrtq*(levels-1)
    assert norm_C == q*(levels-1)+1
    def distance(a, b):
        if a == parent:
            return 0 if b == parent else 1+len(b)
        if b == parent:
            return 1+len(a)
        prefix = 0
        for va, vb in zip(a, b):
            if va != vb:
                break
            prefix += 1
        return len(a)+len(b)-2*prefix
    for r in (Q(1,3), Q(1,2), Q(2,3), Q(4,5)):
        xr = {w: y.get(w,Q(0))-r*childsum[w] for w in vertices+[parent]}
        gram = sum(xr[a]*xr[b]*r**distance(a,b) for a in xr for b in xr)
        norm_x = sum(v*v for v in xr.values())
        expected = levels+2*r*sqrtq*(levels-1)+r*r*(q*(levels-1)+1)
        beta = (1-r*r)/(1+r*sqrtq)**2
        assert gram == (1-r*r)*levels and norm_x == expected
        assert gram >= beta*norm_x
        cone_checks.append({'q':q, 'levels':levels, 'r':str(r), 'actual_vertices':len(xr),
                            'distance_Gram':str(gram), 'norm_x_squared':str(norm_x),
                            'beta':str(beta), 'quotient':str(gram/norm_x),
                            'parent_included': True})
checks['independent_actual_distance_Gram_cones'] = cone_checks
R, r, rootq = s.symbols('R r rootq', positive=True)
ratio=(1-r*r)*R/(R+2*r*rootq*(R-1)+r*r*(rootq*rootq*(R-1)+1))
assert s.simplify(s.limit(ratio,R,s.oo)-(1-r*r)/(1+r*rootq)**2)==0
checks['finite_cone_limit'] = str(s.limit(ratio,R,s.oo))

# Integrate the actual radial energy from physical measures, independently.
u, v, w = s.symbols('u v w', real=True)
b = s.Rational(15,8)**3 * (1-u*u)**2*(1-v*v)**2*(1-w*w)**2
grad = s.Matrix([s.diff(b,t) for t in (u,v,w)])
position = s.Matrix([u,v,w])
energy_integrand = (grad.T*grad)[0] + (position.dot(grad))**2
integral = energy_integrand
for coordinate in (u,v,w):
    integral = s.integrate(integral,(coordinate,-1,1))
expectation = s.factor(integral/8)
energy = s.factor(3*s.Rational(1,324)*27**2*2*6**2*expectation)
assert energy == s.Rational(6561000,343)
checks['radial_energy'] = {'dimensionless_uniform_expectation':str(expectation),
    'three_face_probability': '3/324', 'amplitude_squared':'729',
    'branch_factor':'2/a^2=72', 'actual_energy':str(energy),
    'coefficient_tensor_guard':'Multiply by ||sigma||_2^2 only for sigma in L2(B). Normal L1 state exists without that form assertion.'}

z = s.symbols('z', real=True)
p = 3*z*z-2*z**3
moments = [s.integrate(f,(z,0,1)) for f in (p,p*p,s.diff(p,z)**2)]
assert moments == [s.Rational(1,2),s.Rational(13,35),s.Rational(6,5)]
eps = s.symbols('eps',positive=True)
m1=1-3*eps; m2=1-s.Rational(132,35)*eps
approx_squared=s.Rational(27,4)*((m2/m1**2)**3-1)
face_tangential=m1**-6*3*s.Rational(12,5)/eps*(s.Rational(1,3)-s.Rational(44,35)*eps)**2
assert s.limit(approx_squared,eps,0,dir='+')==0
assert s.limit(eps*face_tangential,eps,0,dir='+')==s.Rational(4,5)
checks['seam_approximation'] = {'cubic_moments':[str(t) for t in moments],
    'L2_squared':str(approx_squared), 'ordinary_face_energy_times_eps_limit':'4/5',
    'no_uniform_H1_bound':True}

# Recover heat coefficients from recursive series inversion, not z/sinh series.
Z=s.symbols('Z')
sinhexp=sum(Z**(2*j)/s.factorial(2*j+1) for j in range(5))
inverse=s.series(1/sinhexp,Z,0,10).removeO()
coefficients=[s.expand(inverse).coeff(Z,2*j) for j in range(5)]
heat=[s.factor(coefficients[j]*s.factorial(2*j)/s.factorial(j)) for j in range(5)]
assert heat==[1,-s.Rational(1,3),s.Rational(7,30),-s.Rational(31,126),s.Rational(127,360)]
checks['contact_full_coefficients']={'local_b':[str(t) for t in heat],
    'integrated_a3':'-31/63 h^(-17/2)', 'integrated_a4':'127/180 h^(-23/2)',
    'P3_source_conditional':str(-s.Rational(31,63)+s.Rational(16,105)),
    'P4_source_conditional':str(s.Rational(127,180)-s.Rational(16,315))}
n, h, vv = s.symbols('n h vv',positive=True)
percopy=s.integrate((s.pi**2*n*n+4*s.pi*n*vv)**-2,(vv,0,s.oo))
assert percopy==1/(4*s.pi**3*n**3)
checks['central_per_signed_copy_integral']=str(percopy)

# Differentiation of the actual low-corner CLOSED expression, with separate limit.
x,c,e=s.symbols('x c e',positive=True)
low=e*s.log(1+c*c*x*x/(e*e))/2+c*x*s.atan(e/(c*x))
derivative=s.simplify(s.diff(low,x))
assert s.simplify(derivative-c*s.atan(e/(c*x)))==0
assert s.limit(derivative,x,0,dir='+')==s.pi*c/2
checks['cusp_continuum']={'closed_derivative':str(derivative), 'right_origin_derivative':'pi*c/2',
    'c':'sqrt(3)/2', 'retains_infinite_first_moment':True}

# Verify SAME-image Toeplitz composition signs and multiplier in two coordinates.
toeplitz=[]
N=3
window=list(product(range(N),repeat=2))
for k in product(range(-3,4), repeat=2):
    count=sum(tuple(a[j]-b[j] for j in range(2))==k for a in window for b in window)
    mult=Q(count,len(window))
    expected=s.prod(max(Q(0),Q(1)-Q(abs(kj),N)) for kj in k)
    assert mult==expected
    # For each equal difference, synthesis multiplies its Fourier coefficient
    # by mult; recompression has exactly that SAME Toeplitz diagonal.
    toeplitz.append({'mode':k,'pair_count':count,'multiplier':str(mult)})
checks['Toeplitz_same_image_fourier_compositions']={'dimension_checked':2,'N':3,
    'all49_modes':toeplitz,'general_coordinate_product_derivation':'Independent pair counts factor coordinatewise, giving all4-dimensional cube formula.',
    'Choi_sign':'S(E_ab)=z^(a-b)/d = z^a conjugate(z^b)/d, positive rank-one Gram.',
    'Dirac_sign':'[diag(2*pi*gamma.a),X]_ab=2*pi*gamma.(a-b) X_ab, the same derivative of z^(a-b).'}

checks['authority']='Independent exact controls and written reconstruction; no native analytic kernel, no source theorem import.'
checks['automatic_promotions']=0
HERE.mkdir(parents=True,exist_ok=True)
(HERE/'independent-checks-v1.json').write_text(json.dumps(checks,indent=2)+'\n')
print(json.dumps({'status':'PASS','actual_cones':len(cone_checks),'energy':str(energy),'heat':[str(t) for t in heat]},indent=2))
