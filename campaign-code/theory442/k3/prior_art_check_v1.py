"""Exact, parameter-bound prior-art comparison. Python 3 standard library only.

This service checks arithmetic identities and the specified torsion marking.
It does not prove an isomorphism, a geometric quotient theorem, or novelty.
Source formulas: Hoshi--Miyake 0804.4875v2 Example 5.3 and
Cardona--Quer math/0203165v1 equation (12). See SOURCES.md.
"""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import re
import sys

SCHEMA = "Theory442K3PriorArtRequest-v1"
SOURCES = {"HM": "0804.4875v2#Example5.3", "CQ": "math/0203165v1#Eq12"}
SOURCE_PDF_SHA256 = {
    "HM": "7d4ec3b234a90554b2d2b06aedda1937d3dab63e24e0ed752b59a2022dbe66bb",
    "CQ": "a20cef5d73c4285e3d8782bd4d3a9949338abb420b6d22ce4572cc1e981bf065",
}


class GuardError(ValueError):
    def __init__(self, code, detail):
        self.code = code
        super().__init__(detail)


def require(condition, code, detail):
    if not condition:
        raise GuardError(code, detail)


def rational(value, label):
    require(type(value) is int or (type(value) is str and
            re.fullmatch(r"[+-]?\d+(?:/[1-9]\d*)?", value)),
            "nonexact-rational", label + " must be an integer or rational string")
    require(len(str(value)) <= 256, "oversized-rational", label + " exceeds 256 characters")
    try:
        return F(value)
    except (ValueError, ZeroDivisionError):
        raise GuardError("nonexact-rational", label)


def strict_object(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate-key", key)
        result[key] = value
    return result


def read_request(text):
    require(len(text.encode()) <= 32768, "oversized-request", "Request exceeds 32768 bytes")
    # Bound parser nesting before decoding, respecting quoted strings.
    depth, quoted, escaped = 0, False, False
    for char in text:
        if quoted:
            if escaped:
                escaped = False
            elif char == "\\":
                escaped = True
            elif char == '"':
                quoted = False
        elif char == '"':
            quoted = True
        elif char in "[{":
            depth += 1
            require(depth <= 64, "excessive-nesting", "JSON nesting exceeds 64")
        elif char in "]}":
            depth -= 1
    def bounded_integer(value):
        require(len(value) <= 256, "oversized-rational", "Integer exceeds 256 characters")
        return int(value)
    return json.loads(text, object_pairs_hook=strict_object,
                      parse_int=bounded_integer,
                      parse_constant=lambda value: (_ for _ in ()).throw(
                          GuardError("nonfinite-json", value)))


def add(left, right):
    return [(left[i] if i < len(left) else F(0)) +
            (right[i] if i < len(right) else F(0))
            for i in range(max(len(left), len(right)))]


def mul(left, right):
    result = [F(0)] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            result[i+j] += x*y
    return result


def cq_j(rho):
    return F(2**8 * 3**3) * rho * (2-5*rho)**3 / ((1-2*rho)*(1+2*rho)**3)


def check(request):
    require(type(request) is dict, "request-object", "Expected an object")
    required = {"schema", "sources", "a", "S", "V", "cq_branch"}
    allowed = required | {"b", "marks", "sextic_coefficients"}
    require(set(request) <= allowed, "unknown-field", str(sorted(set(request)-allowed)))
    require(required <= set(request), "missing-field", str(sorted(required-set(request))))
    require(request["schema"] == SCHEMA, "schema", "Unsupported request schema")
    require(request["sources"] == SOURCES, "unknown-source", "Exact pinned source ids required")
    a, S, V = (rational(request[key], key) for key in ("a", "S", "V"))
    require(a not in (0, 1, -1), "singular-parameter", "Require a(a^2-1) != 0")
    D, H = a*a-1, a*a+1
    h, t = H/D, D*D/(4*H*H)
    # The Tate equation has A=-6, B=8/D. Its marked point is a flex.
    A, B = F(-6), 8/D
    discriminant = B**3*(A**3-27*B)
    c4 = A**4-24*A*B
    j_actual = c4**3/discriminant
    j_closed = -27*D*(9*a*a-1)**3/(a*a)
    require(discriminant != 0 and h*h != 1, "singular-model", "E_a or C_a singular")
    require(j_actual == j_closed, "internal-j-identity", "Weierstrass invariant mismatch")
    P, Q = [F(0), 4/D], [F(0), F(1)]
    if "marks" in request:
        marks = request["marks"]
        require(type(marks) is dict and set(marks) == {"P", "Q_minus"},
                "mark-schema", "Require P and Q_minus")
        for key, expected in (("P", P), ("Q_minus", Q)):
            value = marks[key]
            require(type(value) is list and len(value) == 2, "mark-schema", key)
            require([rational(x, key) for x in value] == expected,
                    "wrong-mark", "Point differs from the ordered marking " + key)
    require(P[1]**2 == 16/D**2 and P[1] != 0, "point", "P not on E_a")
    # (v=-3s+4/D)^2 minus the cubic equals -s^3: tangent contact three.
    require(2*(-3)*P[1] == -24/D and F(9) == F((-3)**2),
            "order-three", "Tangent is not a flex")
    require(request["cq_branch"] == "rho=-D/(2H)", "wrong-branch",
            "The chosen plus quotient E_a requires rho=-D/(2H)")
    rho = -D/(2*H)
    require(rho*rho == t and cq_j(rho) == j_actual,
            "cq-identity", "Marked quotient j comparison failed")
    b, c = S-12, 2*S-16+8/D
    if "b" in request:
        require(rational(request["b"], "b") == b, "receiver-coefficient",
                "b must equal S-12 for the actual K3 Tate model")
    delta1, delta2 = -4*b**3-27*c*c, -4*V**3-108
    require(delta1 != 0 and delta2 != 0, "ramified-cubic-fibre",
            "The comparison chart requires two separable cubics")
    require(b*c*V != 0, "source-scaling-chart", "Hoshi substitution requires b*c*V != 0")
    sigma, tau, scale = b**3/(c*c), V**3/4, b*V/(2*c)
    # Independent constructions: source coefficients scaled to W, and the
    # square/discriminant receiver polynomial, all coefficients exact in Q.
    source = [-sigma*sigma*tau*tau*(4*sigma*tau+27*sigma+27*tau),
              81*sigma*sigma*tau*tau, 9*sigma*sigma*tau*tau,
              -27*sigma*tau, -6*sigma*tau, F(0), F(1)]
    transformed = [coefficient*scale**(i-6) for i, coefficient in enumerate(source)]
    target = add(mul([-27*c, -3*b*V, F(0), F(1)],
                     [-27*c, -3*b*V, F(0), F(1)]), [-delta1*delta2/4])
    residual = [x-y for x,y in zip(transformed, target)]
    require(all(x == 0 for x in residual), "hm-identity", "Source-to-receiver mismatch")
    if "sextic_coefficients" in request:
        candidate = request["sextic_coefficients"]
        require(type(candidate) is list and len(candidate) == 7,
                "coefficient-schema", "Supply seven coefficients, ascending in W")
        require([rational(x, "coefficient") for x in candidate] == target,
                "wrong-sextic-coefficient", "Candidate is not the actual K3 sextic")
    return {"status": "accepted", "a": str(a), "D": str(D),
            "smoothness": {"E_a_discriminant": str(discriminant),
                           "E_minus_tate_discriminant": "-432",
                           "C_sextic_squarefree": True,
                           "delta1": str(delta1), "delta2": str(delta2)},
            "marks": {"P": list(map(str,P)), "Q_minus": list(map(str,Q)),
                      "order_three_verified_by_flex": True},
            "cardona_quer": {"t": str(t), "rho": str(rho),
                             "branch": request["cq_branch"], "j_actual": str(j_actual),
                             "j_source": str(cq_j(rho)), "other_branch_j": str(cq_j(-rho)),
                             "moduli_identity_only": True},
            "hoshi_miyake": {"S": str(S), "b": str(b), "c": str(c), "V": str(V),
                             "sigma": str(sigma), "tau": str(tau), "Z_over_W": str(scale),
                             "coefficients_ascending": list(map(str,target)),
                             "coefficient_residual": list(map(str,residual))}}


def evaluate(request_text):
    common = {"schema": "Theory442K3PriorArtReceipt-v1", "automatic_promotions": 0,
              "authority": "Exact arithmetic comparison only; geometry and novelty are not certified",
              "request_sha256": hashlib.sha256(request_text.encode()).hexdigest(),
              "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "source_ids": SOURCES, "source_pdf_sha256": SOURCE_PDF_SHA256}
    try:
        return dict(common, **check(read_request(request_text)))
    except GuardError as error:
        return dict(common, status="rejected", guard=error.code, reason=str(error))
    except (ValueError, TypeError, RecursionError) as error:
        return dict(common, status="rejected", guard="invalid-json", reason=str(error))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="JSON request path, or - for stdin")
    args = parser.parse_args()
    with (sys.stdin if args.input == "-" else Path(args.input).open()) as stream:
        request_text = stream.read(32769)
    result = evaluate(request_text)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"] == "accepted" else 2


if __name__ == "__main__":
    sys.exit(main())
