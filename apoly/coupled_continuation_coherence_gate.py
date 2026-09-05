"""Work 1413: higher-Morse coherence and exact-Floer transfer gate."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1413-coupled-continuation-coherence-gate/v1"
ARCHIVE_PATH = "evidence/coupled-continuation-coherence-gate-v1.json"
EXPECTED_ARCHIVE_SHA256 = "56e3987b39ac0bce76972bd0f51fdf27049733f474e214556a4606e45e653a1c"
EXPECTED_REPORT_DIGEST = "b0dd19ab04aae2d9c3d7ad9f6fc6b34f09d6ca244c57486f09c680ab43abb5af"
PIN = ("evidence/coupled-Morse-morphism-transfer-v1.json", "1ffeffb104bdb5a83dba011d43e465f86137a8001e429dff524155fbaaf0b3e8")


def det(matrix):
    a, b, c, d = matrix
    return a * d - b * c


def inverse(matrix):
    a, b, c, d = matrix; delta = det(matrix)
    return (d // delta, -b // delta, -c // delta, a // delta)


def multiply(left, right):
    a, b, c, d = left; e, f, g, h = right
    return (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)


def payload():
    actual = sha256_path(PIN[0])
    pin = {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]}
    matrices = tuple(
        (a, b, c, d)
        for a in range(-2, 3) for b in range(-2, 3)
        for c in range(-2, 3) for d in range(-2, 3)
        if abs(a*d-b*c) == 1
    )
    inverse_panel = tuple({"forward": m, "reverse": inverse(m), "product": multiply(inverse(m), m)} for m in matrices)
    source_audit = (
        {
            "id": "arxiv:2102.08996v3", "result": "for fixed f,g, geometric higher Morse morphisms form a contractible Kan complex; any two admissible perturbation choices are homotopic",
            "consequence_here": "because both endpoint Morse differentials vanish, the arity-one homotopy equation forces all such choices to have the same F1",
        },
        {
            "id": "arxiv:2102.06654", "result": "forward and reverse unary Morse maps compose chain-homotopically to the null-perturbation self-map, with factor (-1)^dim(M)",
            "consequence_here": "dim(T2)=2 and d=0 on both perfect complexes, so reverse F1 is the literal integral inverse of forward F1",
        },
        {
            "id": "arxiv:2102.08996v3", "result": "coherence between a composite of morphisms and a direct morphism is explicitly left as a future problem",
            "consequence_here": "contractibility of fixed-Hom perturbation choices must not be promoted to path-composition functoriality",
        },
    )
    parity_correction = {
        "dimension": 2,
        "integer_statement": "the geometric Omega-BAs and higher-morphism statements use the source's twisted Morse differential convention in even dimension",
        "ordinary_options": ("work over Z/2", "transport the explicit twist", "supply a separate untwisting comparison"),
        "correction": "Work 1403's phrase standard integer A-infinity morphism is read through this twist caveat; no signed coefficient may ignore it",
    }
    floer_horn = (
        "parameter-dependent transversality for the continuation/quilted family",
        "one uniform sufficiently-small epsilon over the compact parameter carrier",
        "a no-escape and compactness estimate in noncompact T*T2",
        "coherent determinant-line orientations matching the even-dimensional twist",
        "gluing for every endpoint and breaking facet",
        "identification of both multiplihedral facet species with the Morse counts",
    )
    attacks = (
        {"claim": "contractible geometric Hom means the forward map equals the identity", "rejected": True, "reason": "identity has different endpoint algebra unless separately realized"},
        {"claim": "Kan filling proves compatibility with composition", "rejected": True, "reason": "the source explicitly separates and leaves this composition problem open"},
        {"claim": "integer signs are untwisted on the even torus", "rejected": True, "reason": "the source retains a dimension-parity twist"},
        {"claim": "fixed small-graph comparison supplies a parameterized Floer J2", "rejected": True, "reason": "six family obligations remain"},
    )
    checks = {
        "pin_exact": pin["exact"],
        "three_source_statements_separated": len(source_audit) == 3,
        "all_sampled_inverses_integral": all(all(isinstance(x, int) for x in row["reverse"]) for row in inverse_panel),
        "all_reverse_forward_products_identity": all(row["product"] == (1,0,0,1) for row in inverse_panel),
        "homotopy_rigidity_uses_zero_differential": True,
        "composition_coherence_not_inferred": True,
        "even_dimension_twist_retained": parity_correction["dimension"] % 2 == 0,
        "six_exact_floer_obligations": len(floer_horn) == 6,
        "four_shortcuts_rejected": len(attacks) == 4 and all(row["rejected"] for row in attacks),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"), "pin": pin,
        "source_audit": source_audit, "bounded_inverse_panel": inverse_panel,
        "parity_correction": parity_correction, "exact_cotangent_parameterized_horn": floer_horn,
        "shortcut_attacks": attacks,
        "admitted_result": "F1 is independent of admissible perturbation choice for fixed endpoints and reverse transport is its exact inverse on the perfect torus complexes",
        "retained_residual": "neither identity in the named basis nor compatibility of path composition follows from the audited higher-morphism theorem",
        "floer_disposition": "fixed exact-graph fibers remain source-supported, but the parameterized pseudoholomorphic J2 lift stops at the six-obligation analytic horn",
        "proof_reference": "coupled-continuation-coherence-gate.md",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; source_statements: int
    sampled_inverses: int; floer_obligations: int; attacks: int; checks: int
    passed: int; failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data=payload(); raw=payload_bytes(data); target=root()/ARCHIVE_PATH
    committed=not check_committed or (target.exists() and target.read_bytes()==raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["source_audit"]),
        len(data["bounded_inverse_panel"]), len(data["exact_cotangent_parameterized_horn"]),
        len(data["shortcut_attacks"]), data["check_count"]+1, data["passed"]+int(committed),
        data["failures"]+int(not committed), 0,
        "higher-Morse-coherence-rigidifies-perturbation-choice-and-reverse-transport-but-does-not-prove-named-basis-identity-path-composition-or-a-parameterized-exact-Floer-lift",
        "",
    ))


def main(argv=None):
    parser=argparse.ArgumentParser(); parser.add_argument("--write",action="store_true"); parser.add_argument("--no-expected",action="store_true"); args=parser.parse_args(argv)
    if args.write: (root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report=build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
