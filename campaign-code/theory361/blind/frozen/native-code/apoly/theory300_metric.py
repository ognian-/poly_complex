"""Native singular-circle fibres and addressed multi-apex response fibres.

Exact research constructors, not arbitrary string parsers or global inverses.
"""
import sympy as s
from theory299_metric import circle_parameters, exact_real, require_zero, require_positive


def singular_stop(R, rho, a, b, midpoint):
    R, rho, a, b = circle_parameters(R, rho, a, b)
    t = exact_real(midpoint)
    u, v = t-s.Rational(1, 2), t+s.Rational(1, 2)
    require_zero(u*v+R*R, "singular chart determinant")
    M = s.Matrix([[u, -R], [R, v]])
    w = s.Matrix([u*u+R*R+a, v*v+R*R+b])/(2*rho)
    require_zero(sum(x*x for x in M)-1, "partial-isometry norm")
    residual = ((s.eye(2)-M*M.T)*w).applyfunc(s.simplify)
    base = {"matrix": M, "rhs": w, "consistency_residual": residual,
            "rank": 1, "directions": [], "marks": []}
    if residual != s.zeros(2, 1):
        return {**base, "status": "inconsistent", "real_lift_count": 0}
    x0 = (M.T*w).applyfunc(s.simplify)
    defect = s.simplify(1-x0.dot(x0))
    base.update(minimum_norm_lift=x0, sphere_defect=defect)
    if defect.is_negative is True:
        return {**base, "status": "outside-unit-circle", "real_lift_count": 0}
    if defect.is_nonnegative is not True:
        raise ValueError("unit-circle discriminant sign not certified")
    row = M.row(0) if M.row(0) != s.zeros(1, 2) else M.row(1)
    n = s.Matrix([-row[1], row[0]])/s.sqrt(row.dot(row))
    roots = [x0] if defect == 0 else [x0-s.sqrt(defect)*n, x0+s.sqrt(defect)*n]
    roots = [x.applyfunc(s.simplify) for x in roots]
    marks = []
    for x in roots:
        require_zero(x.dot(x)-1, "unit lift")
        for value in M*x-w:
            require_zero(value, "linear incidence lift")
        X, Y = x
        p, q = s.Matrix([u*X-R*Y, u*Y+R*X]), s.Matrix([v*X-R*Y, v*Y+R*X])
        for point, center, radius in ((p, s.Matrix([rho, 0]), rho*rho-a),
                                       (q, s.Matrix([0, rho]), rho*rho-b)):
            require_zero((point-center).dot(point-center)-radius, "native circle")
        require_zero((q-p).dot(q-p)-1, "mark spacing")
        marks.append([p, q])
    return {**base, "status": "tangent" if defect == 0 else "two-lifts",
            "real_lift_count": len(roots), "directions": roots, "marks": marks}


def response(apices, variable=None):
    """Unit addressed base; independent hidden apex per positive-height triangle.

    More than two faces on the base is a cell complex, not a planar surface.
    """
    if not apices:
        raise ValueError("at least one apex required")
    z = s.Symbol("z") if variable is None else variable
    groups, D, total_height = {}, s.zeros(2), s.Integer(0)
    for p, h in apices:
        p, h = exact_real(p), exact_real(h)
        require_positive(h, "apex height")
        a = s.simplify(s.radsimp(s.sqrtdenest(1/(2*h))))
        w = s.Matrix([[1-p, p]])
        residue = a*a*w.T*w
        # Structural expression keys are not exact real equality: distinct
        # radical spellings may name the same pole. Require a decided partition.
        key = a
        for previous in groups:
            difference = s.simplify(s.radsimp(s.sqrtdenest(a-previous)))
            if difference == 0:
                key = previous
                break
            if difference.is_zero is not False:
                raise ValueError("equality of hidden poles not certified")
        groups[key] = groups.get(key, s.zeros(2))+residue
        D += a*w.T*w
        total_height += h
    D += total_height*s.Matrix([[1, -1], [-1, 1]])/2
    value = z*s.eye(2)-D
    for a, residue in groups.items():
        value -= residue/(z-a)
    return {"variable": z, "response": value.applyfunc(s.factor), "constant_block": D,
            "unsigned_pole_residues": groups, "addressed_base": [0, 1]}


def residue_moments(pole, residue):
    a = exact_real(pole)
    require_positive(a, "positive hidden pole")
    S = s.Matrix(residue)
    if S.shape != (2, 2) or S != S.T:
        raise ValueError("symmetric two-port residue required")
    for value in S:
        exact_real(value)
    one, e2 = s.Matrix([1, 1]), s.Matrix([0, 1])
    m = s.simplify((one.T*S*one)[0]/(a*a))
    if m.is_integer is not True or m.is_positive is not True:
        raise ValueError("positive integral apex multiplicity required")
    total = s.simplify((one.T*S*e2)[0]/(a*a))
    square = s.simplify(S[1, 1]/(a*a))
    mean = total/m
    variance = s.simplify(square-total*total/m)
    if variance.is_nonnegative is not True:
        raise ValueError("nonnegative geometric variance required")
    if m == 1 and variance != 0:
        raise ValueError("single apex cannot have positive variance")
    points = None
    if variance == 0:
        points = [mean]*int(m)
    elif m == 2:
        points = [mean-s.sqrt(variance/2), mean+s.sqrt(variance/2)]
    return {"height": 1/(2*a), "multiplicity": int(m), "sum": total,
            "sum_squares": square, "mean": mean, "variance_sum": variance,
            "unordered_positions": points,
            "ordered_fibre": "point" if variance == 0 else "sphere",
            "fibre_dimension": 0 if variance == 0 else int(m)-2,
            "individual_geometry_recovered": points is not None}


def evidence():
    half = s.Rational(1, 2)
    singular = [singular_stop(half, half, 0, -1, 0),
                singular_stop(half, half, s.Rational(6, 25), -s.Rational(31, 25), 0),
                singular_stop(s.Rational(12, 25), 1, -s.Rational(39, 25),
                              s.Rational(24, 25), s.Rational(7, 50)),
                singular_stop(0, 1, 0, -3, half)]
    first = response([(x, half) for x in (-1, 0, 1)])
    second = response([(x, half) for x in (-s.Rational(5, 7), -s.Rational(3, 7), s.Rational(8, 7))])
    diff = (first["response"]-second["response"]).applyfunc(s.simplify)
    assert diff == s.zeros(2)
    return {"authority": "proved-native-formulas-with-exact-reconstruction",
            "automatic_promotions": 0,
            "singular_lift_counts": [x["real_lift_count"] for x in singular],
            "singular_directions": [[list(map(str, y)) for y in x["directions"]] for x in singular],
            "common_response": str(first["response"]), "response_difference": str(diff),
            "common_residue": str(first["unsigned_pole_residues"][1]),
            "equal_height_moments": {k: str(v) for k, v in residue_moments(1, first["unsigned_pole_residues"][1]).items()},
            "non_claims": ["unknown-incidence inverse theorem", "planar manifold with three faces on one edge",
                           "full metric recovery from equal-height response", "singular chart failure implies nonexistence"]}


if __name__ == "__main__":
    from theory257_adjudication import ROOT, install, json_data
    install(ROOT/"theory300-metric.json", json_data(evidence()))
