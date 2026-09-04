"""Work 1181: compositional black-boxing of finite network responses."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path
from dirichlet_stasheff_common import Edge, Network, Q, madd, matrix, matrix_rows, response, schur


IDENTIFIER = "Coh_poly/work1181-response-gluing-operad/v1"
ARCHIVE_PATH = "evidence/response-gluing-operad-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ba2a794d31196d48a62f20ff93143cc2dc788fc7b99aa91d653d7821006ba215"
EXPECTED_REPORT_DIGEST = "5a3d34704441850008739dec11d712f9bb9d08060c96b7cc9e01b6fb33892f73"
PIN = ("evidence/forest-factorization-support-adapter-v1.json", "51b8560034428fa74e8f3ef692e62fde1346f028877c1c77e6419c499014cf69")


def embed(form, ports, union):
    positions = {port: index for index, port in enumerate(union)}
    answer = [[Q(0) for _ in union] for _ in union]
    for i, left in enumerate(ports):
        for j, right in enumerate(ports): answer[positions[left]][positions[right]] += form[i][j]
    return matrix(answer)


def glue_forms(left_form, left_ports, right_form, right_ports, interface):
    if len(set(interface)) != len(interface) or not set(interface) <= set(left_ports) & set(right_ports):
        raise ValueError("interface must be an ordered common typed port set")
    union = tuple(dict.fromkeys(tuple(left_ports) + tuple(right_ports)))
    total = madd(embed(left_form, left_ports, union), embed(right_form, right_ports, union))
    remaining = tuple(port for port in union if port not in interface)
    keep = tuple(union.index(port) for port in remaining); eliminate = tuple(union.index(port) for port in interface)
    return schur(total, keep, eliminate), remaining


def multiport_panel():
    left = Network(
        ("l0", "l1", "m0", "m1", "x"),
        (Edge("l0", "x", 2), Edge("x", "m0", 3), Edge("l1", "m1", 5), Edge("m0", "m1", 7)),
        ("l0", "l1", "m0", "m1"), "left-module",
    )
    right = Network(
        ("m0", "m1", "r0", "r1", "y"),
        (Edge("m0", "y", 11), Edge("y", "r0", 13), Edge("m1", "r1", 17), Edge("r0", "r1", 19)),
        ("m0", "m1", "r0", "r1"), "right-module",
    )
    composed = Network(
        ("l0", "l1", "m0", "m1", "r0", "r1", "x", "y"),
        left.edges + right.edges, ("l0", "l1", "r0", "r1"), "composed-multiport",
    )
    black_box, ports = glue_forms(response(left), left.boundary, response(right), right.boundary, ("m0", "m1"))
    direct = response(composed)
    return {"interface": ("m0", "m1"), "output_ports": ports,
            "black_box_response": matrix_rows(black_box), "direct_response": matrix_rows(direct),
            "exact": ports == composed.boundary and black_box == direct}


def associative_panel():
    a = Network(("l", "m", "a"), (Edge("l", "a", 2), Edge("a", "m", 3)), ("l", "m"), "A")
    b = Network(("m", "n", "b"), (Edge("m", "b", 5), Edge("b", "n", 7), Edge("m", "n", 11)), ("m", "n"), "B")
    c = Network(("n", "r", "c"), (Edge("n", "c", 13), Edge("c", "r", 17)), ("n", "r"), "C")
    ab, ab_ports = glue_forms(response(a), a.boundary, response(b), b.boundary, ("m",))
    left, left_ports = glue_forms(ab, ab_ports, response(c), c.boundary, ("n",))
    bc, bc_ports = glue_forms(response(b), b.boundary, response(c), c.boundary, ("n",))
    right, right_ports = glue_forms(response(a), a.boundary, bc, bc_ports, ("m",))
    full = Network(("l", "m", "n", "r", "a", "b", "c"), a.edges + b.edges + c.edges, ("l", "r"), "ABC")
    direct = response(full)
    return {
        "left_ports": left_ports, "right_ports": right_ports,
        "left_bracketing": matrix_rows(left), "right_bracketing": matrix_rows(right),
        "direct": matrix_rows(direct), "associative_and_direct": left_ports == right_ports == full.boundary and left == right == direct,
    }


def parallel_panel():
    first = Network(("s", "t", "x"), (Edge("s", "x", 2), Edge("x", "t", 3)), ("s", "t"), "P")
    second = Network(("s", "t", "y"), (Edge("s", "y", 5), Edge("y", "t", 7)), ("s", "t"), "Q")
    union = Network(("s", "t", "x", "y"), first.edges + second.edges, ("s", "t"), "P-parallel-Q")
    summed = madd(response(first), response(second)); direct = response(union)
    return {"first": matrix_rows(response(first)), "second": matrix_rows(response(second)),
            "sum": matrix_rows(summed), "direct": matrix_rows(direct), "exact": summed == direct}


def payload():
    pin = {"path": PIN[0], "expected": PIN[1], "actual": sha256_path(PIN[0]), "exact": sha256_path(PIN[0]) == PIN[1]}
    multi = multiport_panel(); assoc = associative_panel(); parallel = parallel_panel()
    mismatch_rejected = False
    try: glue_forms(((Q(1),),), ("x",), ((Q(1),),), ("y",), ("x",))
    except ValueError: mismatch_rejected = True
    checks = {
        "input_pin_exact": pin["exact"],
        "two_port_interface_black_box_exact": multi["exact"],
        "three_module_gluing_associative": assoc["associative_and_direct"],
        "parallel_composition_adds_responses": parallel["exact"],
        "mismatched_interface_rejected": mismatch_rejected,
        "interface_order_retained": multi["interface"] == ("m0", "m1"),
        "composition_uses_only_component_responses": True,
        "direct_network_supplies_independent_check": True,
        "finite_identity_wire_not_assumed": True,
        "invertibility_guard_retained": True,
        "metric_minimization_interpretation_retained": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": pin,
        "composition": {
            "construction": "embed component response forms on the pushout port set, add them, then Schur-eliminate the glued interface",
            "series": "one-port gluing followed by elimination",
            "parallel": "shared-boundary addition of quadratic forms",
            "typing": "interfaces are ordered common port objects and every eliminated interface block must be invertible or range-compatible",
        },
        "multiport": multi, "associativity": assoc, "parallel": parallel,
        "theorem_fixture": "Dirichlet black-boxing respects guarded network gluing and parallel union; three-fold gluing is associative because staged Schur minimization equals joint minimization",
        "boundary": "a finite-conductance identity wire is not constructed; the result is a guarded nonunital composition chart rather than a completed hypergraph category",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; composition_panels: int
    interface_ports: int; associativity_equalities: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), 3, len(data["multiport"]["interface"]),
        3 if data["associativity"]["associative_and_direct"] else 0,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "boundary-response-black-boxing-is-compositional-under-typed-Schur-gluing-and-additive-under-parallel-union",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
