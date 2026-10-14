"""Exact full-class reconstruction on one declared integral geometric marking.

This is a candidate checked service until its dependency manifest, geometric
catalog and independent review have been admitted by root.
"""
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import argparse
import json

D = Path(__file__).resolve().parent
ROOT = D.parents[3]
SCHEMA = "Theory409IntegralHodge40Request-v1"
MARK = "Theory408-actual-integral-Kunneth134-v1"
DEPENDENCIES_SHA = "452166306add81815b4c9c5b118951af6a640ec5191e3e57a117bd8cdf4eaefe"


def need(ok, message):
    if not ok:
        raise ValueError(message)


def pairs(values):
    result = {}
    for key, value in values:
        need(key not in result, "Duplicate JSON field")
        result[key] = value
    return result


def rowmul(vector, matrix):
    return [sum((a * Q(matrix[i][j]) for i, a in enumerate(vector)), Q(0))
            for j in range(len(matrix[0]))]


def read(path):
    return json.loads((ROOT / path).read_bytes())


def run(request):
    need(type(request) is dict and set(request) ==
         {"schema", "source_marking", "integral134_coordinates"},
         "Exact request fields required")
    need(request["schema"] == SCHEMA and request["source_marking"] == MARK,
         "Wrong schema or geometric marking")
    v = request["integral134_coordinates"]
    need(type(v) is list and len(v) == 134, "134 integral coordinates required")
    need(all(type(a) is int and abs(a) <= 100000 for a in v),
         "Bounded genuine integers required")
    raw = (D / "integral40-service-dependencies-v1.json").read_bytes()
    need(sha256(raw).hexdigest() == DEPENDENCIES_SHA,
         "Changed dependency manifest")
    for pin in json.loads(raw)["dependencies"]:
        content = (ROOT / pin["path"]).read_bytes()
        need(len(content) == pin["bytes"] and
             sha256(content).hexdigest() == pin["sha256"],
             "Changed dependency " + pin["path"])
    data = json.loads((D / "integral40-coordinate-output-v1.json").read_bytes())
    catalog = json.loads((D / "integral-cycle-catalog-v1.json").read_bytes())
    need(catalog["known_cycle_index"] == 1 and
         catalog["full_primitive_NS_generated"] is True,
         "Full primitive divisor equation lattice required")
    coeff = rowmul([v[i] for i in data["Hodge_pivot_columns"]],
                   data["pivot_to_Hodge40"])
    restored = rowmul(coeff, data["Hodge40_basis_integral134"])
    residual = [a - b for a, b in zip(v, restored)]
    if any(residual):
        return dict(status="rejected", automatic_promotions=0,
                    reason="Exact class is outside the fixed rational Hodge40 subspace.",
                    full134_residual=list(map(str, residual)))
    need(all(a.denominator == 1 for a in coeff),
         "Integral Hodge lattice membership failed")
    transverse = rowmul(coeff[38:], data["transverse_to_C_sigmaC"])
    need(all(a.denominator == 1 for a in transverse),
         "Integral transverse recipe failed")
    correction = sum(transverse)
    recipe = coeff[:38]
    recipe[0] -= 8 * correction
    recipe[1] -= 3 * correction
    h = list(map(Q, data["hyperplane_NS_coordinates"]))
    for i in range(18):
        recipe[2 + 2*i] -= 3 * correction * h[i]
        recipe[3 + 2*i] -= 4 * correction * h[i]
    check = rowmul(recipe + [Q(0), Q(0)], data["Hodge40_basis_integral134"])
    raw_part = rowmul(transverse, data["raw_W_sigmaW_integral134"])
    need([a + b for a, b in zip(check, raw_part)] == v,
         "Raw graph correction failed full134 identity")
    port = read("campaign-code/theory403/geometry/equation-portfolio-v1.json")
    cycles = []

    def add(name, coefficient, equations, field):
        if not coefficient:
            return
        need(coefficient.denominator == 1, "Nonintegral cycle coefficient")
        cycles.append(dict(cycle_id=name, coefficient=int(coefficient),
                           coefficient_field=field, ambient=port["ambient"],
                           variables=port["variables"],
                           ideal_generators=port["ambient_ideal"] + equations,
                           dimension=2, multiplicity=1, saturated=True))

    add("pointS-times-A", recipe[0], port["pointS_ideal"], {"field": "QQ"})
    add("S-times-pointA", recipe[1], port["pointA_ideal"], {"field": "QQ"})
    for factor in [1, 2]:
        divisor = [recipe[2 + 2*i + factor-1] for i in range(18)]
        coordinates = rowmul(divisor, catalog["input_to_lattice_basis"])
        actual = rowmul(coordinates, catalog["basis_to_actual_generators"])
        need(rowmul(actual, [g["NS_coordinates"] for g in catalog["generators"]])
             == divisor, "Divisor recipe failed original class identity")
        for a, generator in zip(actual, catalog["generators"]):
            add(generator["id"] + "-F" + str(factor), a,
                generator["ideal_generators"] + port["F%d_ideal" % factor],
                generator["coefficient_field"])
    for name, a in zip(["W0", "sigma_W0"], transverse):
        add(name, a, port[name + "_ideal"], port["coefficient_field"])
    return dict(schema="Theory409IntegralHodge40Response-v1", status="checked",
                automatic_promotions=0, source_marking=MARK,
                integral134_coordinates=v, Hodge40_coordinates=list(map(str, coeff)),
                signed_ideal_cycles=cycles, all_signed_coefficients_integral=True,
                full134_class_identity=True, primitive_NS_equation_index=1,
                full_fixed_integral_Hodge40_generation=True,
                native_composable=False, family_transport_supplied=False,
                Work2_marking_inferred=False,
                scope="Fixed a=2 K3 times the pinned elliptic product, with supplied exact integral geometric coordinates.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    args = parser.parse_args()
    try:
        raw = Path(args.input).read_bytes()
        need(len(raw) <= 16384, "Input byte bound exceeded")
        request = json.loads(raw, object_pairs_hook=pairs,
                             parse_constant=lambda _: (_ for _ in ()).throw(
                                 ValueError("Nonfinite JSON")))
        output = run(request)
        print(json.dumps(output, sort_keys=True))
        raise SystemExit(0 if output["status"] == "checked" else 2)
    except (ValueError, TypeError, KeyError, OverflowError, ZeroDivisionError,
            RecursionError) as exc:
        print(json.dumps(dict(status="rejected", reason=str(exc), automatic_promotions=0)))
        raise SystemExit(2)
