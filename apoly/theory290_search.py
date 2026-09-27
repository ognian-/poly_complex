"""Exact supplied finite-Q filtered cube-zero algebras; never native E1.

The quotient H need not be a field.  H,J,N have dimensions 1..4 each.
All coefficients are literal reduced rational pairs, with inherited bounds.
Only normalized second cocycles are solved; action corrections are supplied.
"""
from copy import deepcopy
from fractions import Fraction
import json
import sys

try:
    from . import theory289_search as sq
except ImportError:
    import theory289_search as sq


def _rank(rows, width):
    a = [list(r) for r in rows]
    rank = 0
    for col in range(width):
        hit = next((i for i in range(rank, len(a)) if a[i][col]), None)
        if hit is None:
            continue
        a[rank], a[hit] = a[hit], a[rank]
        p = a[rank][col]
        a[rank] = [x / p for x in a[rank]]
        for i in range(rank + 1, len(a)):
            p = a[i][col]
            a[i] = [x - p * y for x, y in zip(a[i], a[rank])]
        rank += 1
    return rank


def _parse(value):
    sq._fields(value, {"schema", "coefficient", "source_scope", "base", "first_layer",
                      "second_layer", "first_cocycle", "second_cocycle", "ideal_product",
                      "left_correction", "right_correction", "element", "side", "right_order"})
    if value["schema"] != "Theory290FilteredOrderTwoInput-v1":
        raise ValueError("schema: explicit order-two input required")
    if value["coefficient"] != "Q":
        raise ValueError("coefficient: finite literal Q tables only")
    source = value["source_scope"]
    sq._fields(source, {"kind", "source_id", "selected_laws"})
    if source["kind"] == "native-E1":
        raise ValueError("finite-Q-native-separator: Q2 embeds in E1; no nonzero finite-Q receiver")
    if source["kind"] not in ("finite-supplied", "selected-laws"):
        raise ValueError("source-scope: explicit finite-supplied or selected-laws required")
    if type(source["source_id"]) is not str or not 1 <= len(source["source_id"]) <= 160:
        raise ValueError("source-id: nonempty bounded literal required")
    laws = source["selected_laws"]
    if type(laws) is not list or len(laws) > 16 or any(type(s) is not str or not 1 <= len(s) <= 200 for s in laws):
        raise ValueError("selected-laws: bounded literal list required")
    if source["kind"] == "selected-laws" and not laws:
        raise ValueError("selected-laws: explicit law scope must not be empty")
    if value["side"] not in ("left", "right") or value["right_order"] != "opposite":
        raise ValueError("right-variance: only opposite-order right regular action is valid")
    for key in ("first_layer", "second_layer"):
        sq._fields(value[key], {"basis", "left", "right"})
    sq._fields(value["base"], {"basis", "multiplication", "unit"})
    names = [sq._names(value[key]["basis"]) for key in ("base", "first_layer", "second_layer")]
    n, m, k = map(len, names)
    t = sq._table(value["base"]["multiplication"], n, n, n)
    unit = sq._vector(value["base"]["unit"], n)
    l1 = sq._table(value["first_layer"]["left"], n, m, m)
    r1 = sq._table(value["first_layer"]["right"], m, n, m)
    l2 = sq._table(value["second_layer"]["left"], n, k, k)
    r2 = sq._table(value["second_layer"]["right"], k, n, k)
    f = sq._table(value["first_cocycle"], n, n, m)
    g = sq._table(value["second_cocycle"], n, n, k)
    mu = sq._table(value["ideal_product"], m, m, k)
    lam = sq._table(value["left_correction"], n, m, k)
    rho = sq._table(value["right_correction"], m, n, k)
    element = sq._vector(value["element"], n + m + k)
    # Reuse the full first-order checker, not only its dimension claims.
    first = sq.check_square_zero_extension({"coefficient": "Q", "receiver": {
        "algebra": deepcopy(value["base"]), "bimodule": deepcopy(value["first_layer"]),
        "cocycle": deepcopy(value["first_cocycle"])}, "element": [[0, 1]] * (n + m),
        "observer": "regular", "side": value["side"], "right_order": "opposite"})
    b = sq._bilinear
    eh, ej, en = sq._basis(n), sq._basis(m), sq._basis(k)
    for v in en:
        sq._require_equal(b(l2, unit, v), v, "second-left-unit")
        sq._require_equal(b(r2, v, unit), v, "second-right-unit")
        for a in eh:
            for c in eh:
                sq._require_equal(b(l2, b(t, a, c), v), b(l2, a, b(l2, c, v)), "second-left-law")
                sq._require_equal(b(r2, b(r2, v, a), c), b(r2, v, b(t, a, c)), "second-right-law")
                sq._require_equal(b(r2, b(l2, a, v), c), b(l2, a, b(r2, v, c)), "second-mixed-law")
    for v in ej:
        sq._require_equal(b(lam, unit, v), sq._zero(k), "left-correction-unit")
        sq._require_equal(b(rho, v, unit), sq._zero(k), "right-correction-unit")
    for a in eh:
        sq._require_equal(b(g, unit, a), sq._zero(k), "second-cocycle-left-unit")
        sq._require_equal(b(g, a, unit), sq._zero(k), "second-cocycle-right-unit")
    # A labeled second layer must actually be I^2, not an arbitrary add-on.
    image_rank = _rank([mu[i][j] for i in range(m) for j in range(m)], k)
    if image_rank != k:
        raise ValueError("ideal-adic-surjectivity: supplied second layer is not the image of I*I")
    return dict(n=n, m=m, k=k, names=names, t=t, unit=unit, l1=l1, r1=r1,
                l2=l2, r2=r2, f=f, g=g, mu=mu, lam=lam, rho=rho,
                element=element, first=first, image_rank=image_rank)


def _product(p, x, y):
    n, m = p["n"], p["m"]
    a, u, v = x[:n], x[n:n+m], x[n+m:]
    c, w, z = y[:n], y[n:n+m], y[n+m:]
    b, add = sq._bilinear, sq._add
    return b(p["t"], a, c) + add(b(p["l1"], a, w), b(p["r1"], u, c), b(p["f"], a, c)) + add(
        b(p["l2"], a, z), b(p["r2"], v, c), b(p["mu"], u, w),
        b(p["lam"], a, w), b(p["rho"], u, c), b(p["g"], a, c))


def _first_associator(p, skip_base=False):
    n, m, k = p["n"], p["m"], p["k"]
    basis = sq._basis(n + m + k)
    layer = lambda i: "H" if i < n else ("J" if i < n + m else "N")
    for i, a in enumerate(basis):
        for j, b in enumerate(basis):
            for h, c in enumerate(basis):
                if skip_base and max(i, j, h) < n:
                    continue
                left = _product(p, _product(p, a, b), c)
                right = _product(p, a, _product(p, b, c))
                if left != right:
                    return {"basis_triple": [i, j, h], "shape": [layer(i), layer(j), layer(h)],
                            "left": sq._encode(left), "right": sq._encode(right),
                            "difference": sq._encode(sq._add(left, sq._neg(right)))}
    return None


def check_filtered_extension(value):
    """Check all basis triples and literal coefficient, layer, and source guards."""
    p = _parse(value)
    witness = _first_associator(p)
    result = {"schema": "Theory290FilteredOrderTwoCertificate-v1", "automatic_promotions": 0,
              "input_sha256": sq._digest(value), "source_scope": deepcopy(value["source_scope"]),
              "dimensions": {"H": p["n"], "J": p["m"], "N": p["k"]},
              "native_adapter": False, "ideal_product_rank": p["image_rank"],
              "status": "obstructed" if witness else "checked-filtered-algebra",
              "first_associator": witness, "first_order_receiver_sha256": p["first"]["receiver_sha256"],
              "first_order_algebra_splitting": p["first"]["algebra_splitting"]["status"],
              "second_order_algebra_splitting": "not-computed",
              "gauge_equivalence": "not-computed"}
    if witness:
        result["bounded_conclusion"] = "Supplied tables are nonassociative; no receiver or implicit quotient constructed."
        return result
    d = p["n"] + p["m"] + p["k"]
    basis, one = sq._basis(d), p["unit"] + sq._zero(p["m"] + p["k"])
    table = tuple(tuple(_product(p, a, b) for b in basis) for a in basis)
    for a in basis:
        sq._require_equal(_product(p, one, a), a, "full-left-unit")
        sq._require_equal(_product(p, a, one), a, "full-right-unit")
    left = [sq._matrix(table, a, "left") for a in basis]
    right = [sq._matrix(table, a, "right") for a in basis]
    for i, a in enumerate(basis):
        for j, b in enumerate(basis):
            sq._require_equal(sq._matrix(table, _product(p, a, b), "left"), sq._matmul(left[i], left[j]), "left-regular-law")
            sq._require_equal(sq._matrix(table, _product(p, a, b), "right"), sq._matmul(right[j], right[i]), "right-regular-law")
    operator = sq._matrix(table, p["element"], value["side"])
    sq._require_equal(tuple(sum(operator[i][j] * one[j] for j in range(d)) for i in range(d)), p["element"], "regular-unit-detection")
    result.update(multiplication=sq._encode(table), unit=sq._encode(one),
                  sparse_operator=sq._sparse(operator), regular_unit_image=sq._encode(p["element"]),
                  noncentral_first_layer=p["first"]["noncentral_bimodule"],
                  checks={"associativity_basis_triples": d ** 3, "regular_variance_pairs": 2 * d * d},
                  ideal_cube_zero=True, second_layer_equals_ideal_square=True,
                  bounded_conclusion="Supplied finite-Q algebra only; no full native E1 representation.")
    return result


def solve_second_cocycle(value):
    """Solve delta(g)=rho(f,-)-lambda(-,f), only after all mixed shapes pass.

    The supplied unit-normalized g is ignored for this solve.  No lambda/rho
    is guessed. Primal and dual outputs retain the entire exact linear system.
    """
    p = _parse(value)
    n, k = p["n"], p["k"]
    witness = _first_associator(p, skip_base=True)
    if witness:
        return {"schema": "Theory290SecondCocycleSolve-v1", "status": "mixed-shape-obstruction",
                "input_sha256": sq._digest(value), "automatic_promotions": 0,
                "first_associator": witness, "second_cocycle_cannot_repair": True}
    b, rows, rhs, labels = sq._bilinear, [], [], []
    eh = sq._basis(n)
    for i, a in enumerate(eh):
        for j, c in enumerate(eh):
            for h, z in enumerate(eh):
                target = sq._add(b(p["rho"], b(p["f"], a, c), z), sq._neg(b(p["lam"], a, b(p["f"], c, z))))
                for q in range(k):
                    row = []
                    for s in range(n):
                        for t in range(n):
                            for v in range(k):
                                coeff = p["l2"][i][v][q] if (s, t) == (j, h) else Fraction(0)
                                if t == h and v == q:
                                    coeff -= p["t"][i][j][s]
                                if s == i and v == q:
                                    coeff += p["t"][j][h][t]
                                if (s, t) == (i, j):
                                    coeff -= p["r2"][v][h][q]
                                row.append(coeff)
                    rows.append(tuple(row)); rhs.append(target[q]); labels.append(["HHH", i, j, h, q])
    for i in range(n):
        for q in range(k):
            for side in ("left", "right"):
                rows.append(tuple((p["unit"][s] if t == i else Fraction(0)) if side == "left" and v == q
                                  else (p["unit"][t] if s == i else Fraction(0)) if side == "right" and v == q
                                  else Fraction(0) for s in range(n) for t in range(n) for v in range(k)))
                rhs.append(Fraction(0)); labels.append(["unit", side, i, q])
    linear = sq._linear_system(rows, rhs)
    solution = linear.pop("section")
    result = {"schema": "Theory290SecondCocycleSolve-v1", "input_sha256": sq._digest(value),
              "automatic_promotions": 0, "status": "solvable" if solution is not None else "linear-obstruction",
              "equation": "delta(g)=rho(f,-)-lambda(-,f); g(1,-)=g(-,1)=0",
              "coefficient_matrix": sq._encode(rows), "rhs": sq._encode(rhs), "equation_labels": labels,
              "rank": linear["rank"], "dual_obstruction": linear["dual_obstruction"]}
    if solution is not None:
        result["second_cocycle"] = [[solution[(i*n+j)*k:(i*n+j+1)*k] for j in range(n)] for i in range(n)]
        result["solution_dimension"] = linear["solution_dimension"]
        # The original literal input budget is a separate executable guard.
        candidate = deepcopy(value)
        candidate["second_cocycle"] = result["second_cocycle"]
        try:
            checked = check_filtered_extension(candidate)
        except ValueError as error:
            if not str(error).startswith("scalar-bound:"):
                raise
            result["execution_status"] = "solution-outside-literal-input-budget"
            result["execution_error"] = str(error)
        else:
            if checked["status"] != "checked-filtered-algebra":
                raise AssertionError("linear solution failed independent full associativity")
            result["execution_status"] = "checked-filtered-algebra"
            result["repaired_input_sha256"] = checked["input_sha256"]
    return result


if __name__ == "__main__":
    value = json.load(sys.stdin)
    mode = sys.argv[1] if len(sys.argv) > 1 else "check"
    if mode not in ("check", "solve"):
        raise SystemExit("mode must be check or solve")
    answer = check_filtered_extension(value) if mode == "check" else solve_second_cocycle(value)
    print(json.dumps(answer, indent=2, sort_keys=True))
