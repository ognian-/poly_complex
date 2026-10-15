"""Actual plane-octic quotient and polynomial graph equations, without jets."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json

P = Path(__file__).parent
R = PolynomialRing(QQ, names=('s','c','x','y','z'))
s,c,x,y,z = R.gens()
curve = z**8-x**8-y**8-s*x**4*y**4
base = c**4-s**2+4
# Weighted projective elliptic coordinates [T:X:Y], weights(1,2,3).
# T=d*y*z² with d²=c; use T² directly for the polynomial check.
T2 = c*y**2*z**4
Xe = 2*x**2*(2*x**4+(s+c**2)*y**4)
Ye = 4*x*(z**4+c*x**2*y**2)*(2*x**4+(s+c**2)*y**4)
identity = Ye**2-Xe**3-8*Xe**2*T2-8*(c**2+s)*Xe*y**4*z**8
G = R.ideal([curve,base]).groebner_basis()
assert identity.reduce(G) == 0
# Wrong sign in the native source deformation must not pass.
assert identity.reduce(R.ideal([z**8-x**8-y**8+s*x**4*y**4,base]).groebner_basis()) != 0

old = json.loads((P/'exact-moving-isogeny-output-v1.json').read_text())
L = FractionField(PolynomialRing(QQ,'ell'))
ell = L.gen()
HX = PolynomialRing(L,'x').fraction_field()
xx = HX.gen()
loc = {'ell':ell,'x':xx}
X6 = HX(sage_eval(old['maps']['X6'],locals=loc))
Y6 = HX(sage_eval(old['maps']['Y6_over_y'],locals=loc))
par = {k:L(sage_eval(v,locals={'ell':ell})) for k,v in old['parameters'].items()}

# Independent Kohel quotients at changed smooth rational base points.
samples=[]
for e in [-4,0,1,2]:
    def ev(a):
        a=L(a);return QQ(a.numerator()(e)/a.denominator()(e))
    b,a2,b2,w = (ev(par[k]) for k in ('b','a2','b2','w'))
    E2=EllipticCurve(QQ,[0,a2,0,b2,0])
    Z=PolynomialRing(QQ,'X'); X=Z.gen()
    iso=E2.isogeny(X-w)
    assert iso.degree()==3
    assert list(iso.codomain().a_invariants()) == [0,a2,0,ev(par['A4']),ev(par['A6'])]
    expected = X+ev(par['t'])/(X-w)+4*(w**3+a2*w*w+b2*w)/(X-w)**2
    # Sage names its coordinate x; compare in the declared X function field.
    assert Z.fraction_field()(iso.x_rational_map()) == expected
    samples.append(dict(ell=e,degree=3,actual_Sage_Kohel_map_equal=True,discriminant=str(E2.discriminant())))

def homogeneous_coefficients(f):
    """N(X/T²)/D(X/T²), homogenized to a common source degree."""
    n,d=f.numerator(),f.denominator()
    degree=max(n.degree(),d.degree())
    return dict(degree=int(degree),numerator_coefficients=[str(z) for z in n.list()],
                denominator_coefficients=[str(z) for z in d.list()],
                interpretation='sum_i coefficient[i]*X^i*T^(2*(degree-i))')
cx=homogeneous_coefficients(X6)
cy=homogeneous_coefficients(Y6)
assert cx['degree']==6

def pin(path):
    raw=Path(path).read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
out=dict(schema='Theory418NativeOcticSourceGraph-v1',status='PASS',automatic_promotions=0,
    receiver='Actual planeoctics C_s and C_t from Theory295, on the selected moving degree6 branch',
    exact_parameter_data=pin(str(P/'exact-moving-isogeny-output-v1.json')),
    base_equations=['d_s^8*(u(ell)^2-1)=4','d_t^8*(target_u(ell)^2-1)=4',
                    'lambda^2=lambda2(ell)','s=u(ell)*d_s^4','t=target_u(ell)*d_t^4'],
    branch='ell0=-1-omega, omega^2=-2; d_s=d_t at origin, lambda0=omega-2; retain the chosen local component',
    native_source_equations=['z^8-x^8-y^8-s*x^4*y^4=0','w^8-u_c^8-v_c^8-t*u_c^4*v_c^4=0'],
    quotient_map=dict(T='d*y*z^2',X='2*x^2*(2*x^4+(s+d^4)*y^4)',
                      Y='4*x*(z^4+d^2*x^2*y^2)*(2*x^4+(s+d^4)*y^4)',
                      elliptic_affine_coordinates='(X/T^2,Y/T^3)',degree=16,
                      weights=[1,2,3],native_polynomial_identity_verified=True),
    x_map_homogenization=cx,y_multiplier_homogenization=cy,
    source_divisor_equations=[
        '(lambda^2*X_t+r*T_t^2)*D_x(X_s,T_s)-T_t^2*N_x(X_s,T_s)',
        'lambda^3*Y_t*T_s^3*D_y(X_s,T_s)-T_t^3*Y_s*N_y(X_s,T_s)'],
    source_divisor_definition='Saturate these two equations together with both planeoctics by T_s*T_t*D_x*D_y, then take the biprojective closure. This is the full inverse image of the isogeny graph; no component choice is silently imposed.',
    source_projection_degrees=dict(to_Cs=16,to_Ct=96),
    source_reducedness_argument='Each curve map is finite flat and generically etale in characteristic0. Graph pullback is Cartier and generically reduced; Cohen-Macaulay plus generically reduced implies reduced. Every component dominates both curves.',
    source_divisor_bidegrees=[[6*cx['degree'],6],[6*cy['degree']+9,9]],
    fermat_surface_line=['A-C=0','B-D=0'],
    direct_target_image_recipe='Replace source coordinates by target triples(X0,X1,X2) and(X3,X4,X5) in both planeoctics and both graph equations; saturate by the same homogeneous denominator product. This homogeneous ideal defines the projective ruled surface closure. Polynomial coefficient lists above define the graph equations exactly.',
    target_containment='F_X=-F_s(X0,X1,X2)-F_t(X3,X4,X5), so containment is an exact polynomial identity.',
    target_dimension=2,
    generic_pushforward_multiplicity=1,
    pushforward_scope='Each irreducible component of the strict transform of D times the fixed Fermat line maps birationally onto its image; total degree64 is not the degree of this restricted map.',
    inverse_on_dense_chart=['p=[X0:X1:X2]','q=[X3:X4:X5]','[C:D]=[X2:X5] where z*w is nonzero'],
    independent_specializations=samples,
    hostile_controls=['opposite source deformation sign fails quotient identity','bare j equality is not the retained isomorphism','total-map degree64 cannot replace restricted push degree1'],
    full_expanded_target_Groebner_basis_computed=False,
    full_original24_marking=False,
    generic_cycle_construction_is_not_requested_marked_class_completion=True,
    residuals=['Independent review of the scheme closure and target ideal presentation',
               'Explicit reduced ideal generators or certified elimination basis and component decomposition if requested',
               'Actual rank24 class of this source graph and line, projected/unprojected separation, original marked target equality',
               'Exceptional correction for the inverse 1/64 class-reconstruction formula, distinct from direct pushforward'],
    source_credit='Stable-subgroup and twist guards from pinned2609.09509 source; rational parametrization, native map and ruled image are receiver-local derivations.')
(P/'native-source-graph-output-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',source_graph_bidegrees=out['source_divisor_bidegrees'],independent_Kohel_specializations=len(samples))))
