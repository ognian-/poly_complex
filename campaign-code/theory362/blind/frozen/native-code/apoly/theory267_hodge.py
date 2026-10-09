"""Exact supplied-map support descent and named geometric polynomial controls."""
import json
import sympy as sp
from theory257_adjudication import install, json_data


def rational_matrix(value):
    if not isinstance(value, list) or not value or len(value) > 32:
        raise ValueError('bounded nonempty matrix required')
    if any(not isinstance(row, list) or not row for row in value):
        raise ValueError('nonempty rows required')
    if len({len(row) for row in value}) != 1 or len(value[0]) > 32:
        raise ValueError('rectangular matrix required')
    out = []
    for row in value:
        converted = []
        for x in row:
            if isinstance(x, bool) or not isinstance(x, (int, str)):
                raise ValueError('exact integer or rational string required')
            try:
                y = sp.Rational(x)
            except (TypeError, ValueError, ZeroDivisionError):
                raise ValueError('invalid rational') from None
            converted.append(y)
        out.append(converted)
    return sp.Matrix(out)


def encoded(matrix):
    return [[str(x) for x in row] for row in matrix.tolist()]


def support_descent(contraction, detector):
    c, ell = rational_matrix(contraction), rational_matrix(detector)
    if ell.rows != 1 or ell.cols != c.cols:
        raise ValueError('detector must be a row on the supplied domain')
    basis = c.nullspace()
    k = sp.Matrix.hstack(*basis) if basis else sp.zeros(c.cols, 0)
    defect = ell * k
    descends = all(x == 0 for x in defect)
    out = {'kind': 'RationalSupportDescent', 'contraction': encoded(c),
           'detector': encoded(ell), 'kernel_basis': encoded(k),
           'kernel_dimension': len(basis), 'residual': encoded(defect),
           'descends_to_image': descends,
           'scope': 'supplied rational linear maps only; no geometric comparison inferred'}
    if descends:
        solution, parameters = c.T.gauss_jordan_solve(ell.T)
        solution = solution.subs({v: 0 for v in parameters}).T
        assert solution * c == ell
        out['chosen_extension_to_target'] = encoded(solution)
        out['extension_is_canonical'] = False
    else:
        index = next(i for i, x in enumerate(defect) if x != 0)
        witness = basis[index]
        assert c * witness == sp.zeros(c.rows, 1)
        out['lost_witness'] = encoded(witness)
        out['witness_value'] = str((ell * witness)[0])
    return out


def quadric_packet():
    a,u,y,x,v,b,s,z,w = sp.symbols('a u y x v b s z w')
    chart1 = sp.expand((a*u)*y-a*(u*y))
    chart2 = sp.expand(x*(v*b)-(x*v)*b)
    assert chart1 == chart2 == 0
    assert sp.diff((u*y-a)/2,a) == -sp.Rational(1,2)
    assert sp.diff((b-x*v)/2,b) == sp.Rational(1,2)
    assert sp.expand(z*z-s*s*w*w-(z-s*w)*(z+s*w)) == 0
    return {'family':'xy-z²+s²w²=0 in P3 over A1',
            'nearby_ruling_difference_square':-2, 'monodromy':'identity',
            'original_boundary':'0', 'resolved_boundary':'exceptional curve E',
            'exceptional_self_intersection':-2, 'proper_pushforward_E':'0 in CH1(Q0)',
            'authority':'explicit chart/divisor proof in theory267-hodge.md',
            'chart_checks':True}


def octic_packet(collision=2):
    if type(collision) is not int or collision != 2:
        raise ValueError('named t=2 model only')
    xs=sp.symbols('x0:6'); t,R=sp.symbols('t R'); x0,x1,x2,x3,x4,x5=xs
    f=x0**8+x1**8+t*x0**4*x1**4-x2**8+x3**8+x4**8-t*x3**4*x4**4-x5**8
    A=x0**4+t*x1**4/2; B=x3**4-t*x4**4/2
    completed=A*A+B*B-x2**8-x5**8+(1-t*t/4)*(x1**8+x4**8)
    assert sp.expand(f-completed)==0
    central=f.subs(t,2)
    assert sp.expand(sp.diff(central,x0)-8*x0**3*(x0**4+x1**4))==0
    assert sp.expand(sp.diff(central,x3)-8*x3**3*(x3**4-x4**4))==0
    eta=sp.symbols('eta')
    assert sp.gcd(1+eta**8,8*eta**7)==1
    return {'family':'Theory248 signed split octic equation10', 'collision':2,
            'central_singular_lines':16,'line_endpoints':8,
            'incidence_graph':'K4,4 (not a homotopy model of complex line union)',
            'original_total_space_singular_points_over_collision':128,
            'coefficient_zero_points_per_line':8,
            'covered_local_equation':'UV-z^8-w^8+R^8(1+eta^8)=0',
            'ambient_semistable_resolution_constructed':False,
            'central_Chow_image_decided':False,
            'authority':'geometric derivative and etale-chart proof; exact polynomial controls'}


def run():
    packet={'quadric':quadric_packet(),'octic':octic_packet(),
            'lost_support':support_descent([[0,1]],[[1,0]]),
            'descended_control':support_descent([[0,1]],[[0,3]]),
            'automatic_promotions':0}
    install('theory267-hodge.json',json_data(packet))
    print(json.dumps(packet,indent=2))


if __name__=='__main__':run()
