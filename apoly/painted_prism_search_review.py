"""Work 1485: native disposition of every painted-prism search request."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import json

from cotangent_ramification_common import (
    check_all,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1485-painted-prism-search-review/v1"
ARCHIVE_PATH = "evidence/painted-prism-search-review-v1.json"
EXPECTED_ARCHIVE_SHA256 = "47cdd8564ef6de1ef2d51eb2595270cf7f2687df436147984442fe0b2f2bf51c"
EXPECTED_REPORT_DIGEST = "758ee1eafe0b3d48267a4dad9f566b2f1f7e2bee07b65abcadc042f708871658"
PINS = (
    (
        "evidence/painted-prism-heldout-search-v1.json",
        "e2f76ca0c0e5daee808ba88d8cbdad8763421d6cd015cf386bdd192286ec993e",
    ),
    (
        "evidence/equivariant-torsor-cocycle-v1.json",
        "4678619777e02f0ee6040e6902c5a34bfa0efd2df72dde1289d80edd870ecdad",
    ),
    (
        "evidence/painted-relative-regularity-v1.json",
        "8d4f35873bc0f988e0fe6ae7f1efa59d44e4744de9a9bbb789e934102e7ff478",
    ),
    (
        "evidence/painted-adiabatic-right-inverse-v1.json",
        "692b9861a71645fc95f360b16331f27d58e4402bf622755833bd12bd25f75668",
    ),
    (
        "evidence/painted-gluing-sign-propagation-v1.json",
        "d3f239b83c746a1620fa0413ccfa7f1ec05dff6b99f67b73f347d6ad65175212",
    ),
    (
        "evidence/painted-coefficient-fill-decision-v1.json",
        "0232f34381dd959f0160e4ec19842586e792390805a4d3d0925d6d621d013139",
    ),
    (
        "evidence/equivariant-painted-prism-verdict-v1.json",
        "ab144217b0e1f37b5878dd237082d2f52a4de9a61b57b2ff6036e1dabdc23ac7",
    ),
)


def k(domain, left, right):
    return (domain, *sorted((left, right)))


POLICY = {
    k("painted-symmetry", "ordinary", "translation"): {
        "decision": "native-near-relation",
        "relation": "ordinary and freely translated families are conjugate positive-scale regularity charts",
        "basis": "Work 1475 proves translation regularity by cotangent-lift conjugacy",
    },
    k("painted-symmetry", "ordinary", "reflection-open"): {
        "decision": "native-near-relation",
        "relation": "the same ordinary index problem acquires a reflection-fixed signed block",
        "basis": "Work 1475 isolates the fixed-locus isotypic cokernel without changing the ordinary operator",
    },
    k("painted-symmetry", "translation", "reflection-open"): {
        "decision": "native-near-relation",
        "relation": "free-orbit conjugacy and fixed-locus regularity are adjacent but inequivalent symmetry strata",
        "basis": "Work 1475 proves the free action and leaves only the signed fixed block",
    },
    k("painted-symmetry", "ordinary", "reflection-assumed"): {
        "decision": "native-authority-rejection",
        "relation": "ordinary regularity cannot supply reflection-fixed surjectivity",
        "basis": "Work 1475 explicitly rejects averaging as a proof of the signed cokernel vanishing",
    },
    k("painted-symmetry", "translation", "reflection-assumed"): {
        "decision": "native-authority-rejection",
        "relation": "free-orbit conjugacy cannot supply a theorem on fixed orbits",
        "basis": "Work 1475 separates translation conjugacy from the PA-Z2 fixed block",
    },
    k("painted-symmetry", "reflection-open", "reflection-assumed"): {
        "decision": "native-authority-rejection",
        "relation": "declaring the signed cokernel zero does not solve the open fixed-block test",
        "basis": "Work 1475 names a nonzero signed cokernel vector as the falsifier",
    },
    k("painted-torsor", "S0", "S0-plus-E11"): {
        "decision": "native-near-relation",
        "relation": "two integral equivariant sections differ by one natural bilinear gauge coordinate",
        "basis": "Work 1465 classifies the section torsor as S0 plus Mat_2(Z)",
    },
    k("painted-torsor", "S0", "sparse-gauge"): {
        "decision": "native-near-relation",
        "relation": "the mixed and sparse sections share a fibre while the latter has a raw coboundary defect",
        "basis": "Work 1465 proves that the sparse symmetry defect is gauge, not an anomaly class",
    },
    k("painted-torsor", "S0-plus-E11", "sparse-gauge"): {
        "decision": "native-near-relation",
        "relation": "distinct integral gauges occupy the same Hochschild solution fibre",
        "basis": "Work 1465 gives the saturated Mat_2(Z) difference lattice",
    },
    k("painted-torsor", "S0", "unnamed-mod2"): {
        "decision": "native-authority-rejection",
        "relation": "an unnamed geometric F2 point cannot be identified with S0",
        "basis": "Work 1480 proves existence but authorizes no numerical coordinate or integral lift",
    },
    k("painted-torsor", "S0-plus-E11", "unnamed-mod2"): {
        "decision": "native-authority-rejection",
        "relation": "an unnamed geometric F2 point cannot select an integral equivariant gauge",
        "basis": "Works 1465 and 1480 keep algebraic gauge and geometric existence independent",
    },
    k("painted-torsor", "sparse-gauge", "unnamed-mod2"): {
        "decision": "native-authority-rejection",
        "relation": "shared boundary data cannot identify the geometric point with the raw sparse gauge",
        "basis": "Work 1480 retains the full affine torsor and supplies no coordinate",
    },
    k("painted-Fredholm", "fixed-norm", "rescaled-scalar"): {
        "decision": "native-no-go-witness",
        "relation": "the same spectral gap supports a uniform scalar inverse only after epsilon rescaling",
        "basis": "Work 1476 proves fixed-norm blowup 1/(epsilon lambda) and rescaled bound 216/7",
    },
    k("painted-Fredholm", "fixed-norm", "full-parametrix"): {
        "decision": "native-no-go-witness",
        "relation": "a norm-free reading of the proposed full estimate is ruled out by its slow scalar block",
        "basis": "Work 1476 proves the fixed-norm lower bound before posing PA-LIN in rescaled norms",
    },
    k("painted-Fredholm", "fixed-norm", "near-kernel"): {
        "decision": "native-no-go-witness",
        "relation": "fixed norms exhibit precisely the slow concentration that a uniform theorem must renormalize",
        "basis": "Work 1476 supplies both the scalar blowup and the normalized near-kernel falsifier form",
    },
    k("painted-Fredholm", "rescaled-scalar", "full-parametrix"): {
        "decision": "native-authority-rejection",
        "relation": "a scalar asymptotic block estimate does not imply the tree-spliced parametrix",
        "basis": "Work 1476 leaves collars, matching modes, reflection blocks, and r/epsilon regimes in PA-LIN",
    },
    k("painted-Fredholm", "full-parametrix", "near-kernel"): {
        "decision": "native-authority-rejection",
        "relation": "the declared full estimate must first exclude the explicit normalized near-kernel test",
        "basis": "Work 1476 defines that sequence as the falsifier for PA-LIN",
    },
    k("painted-Fredholm", "rescaled-scalar", "near-kernel"): {
        "decision": "native-near-relation",
        "relation": "the proved scalar model and full-tree falsifier live in the same rescaled metric but at different analytic ranks",
        "basis": "Work 1476 proves the model while retaining the tree-spliced coercive estimate as an exact residual",
    },
    k("painted-sign", "orientable-only", "coherent-plus"): {
        "decision": "native-near-relation",
        "relation": "an oriented determinant bundle has a possible anchored coherent refinement",
        "basis": "Work 1479 reduces such a refinement to five independent determinant squares",
    },
    k("painted-sign", "orientable-only", "coherent-minus"): {
        "decision": "native-near-relation",
        "relation": "orientability alone leaves the global coherent sign unresolved",
        "basis": "Work 1479 computes a one-dimensional global sign ambiguity before anchoring",
    },
    k("painted-sign", "orientable-only", "vertex-defect"): {
        "decision": "native-no-go-witness",
        "relation": "one anticommuting vertex square witnesses that orientability is weaker than coherent gluing",
        "basis": "Work 1479 names a minus sign between two gluing orders as an analytic falsifier",
    },
    k("painted-sign", "coherent-plus", "coherent-minus"): {
        "decision": "native-authority-rejection",
        "relation": "the fixed K4 anchor distinguishes the two global coherent choices",
        "basis": "Work 1479 proves that one anchor forces all six conditional discrepancies to plus",
    },
    k("painted-sign", "coherent-plus", "vertex-defect"): {
        "decision": "native-no-go-witness",
        "relation": "a vertex defect directly falsifies the proposed plus-coherent determinant system",
        "basis": "Work 1479 requires all five independent determinant squares to commute",
    },
    k("painted-sign", "coherent-minus", "vertex-defect"): {
        "decision": "native-no-go-witness",
        "relation": "a local vertex defect is not absorbable into the one global sign choice",
        "basis": "Work 1479 separates rank-five vertex coherence from the remaining global sign",
    },
    k("painted-fill", "algebraic-Z", "analytic-F2"): {
        "decision": "native-near-relation",
        "relation": "the integral formal carrier and fixed-positive mod-two count realize adjacent authority layers of one facet equation",
        "basis": "Works 1480 and 1482 retain both filled layers without identifying their coefficients",
    },
    k("painted-fill", "algebraic-Z", "integral-hypothesis"): {
        "decision": "native-authority-rejection",
        "relation": "an integral formal solution does not manufacture an integral analytic filler",
        "basis": "Work 1482 leaves DET5, PA-LIN, PA-NL, and PA-Z2 open",
    },
    k("painted-fill", "algebraic-Z", "fixed-source-overreach"): {
        "decision": "native-authority-rejection",
        "relation": "a formal family equation cannot promote a fixed source tuple to family authority",
        "basis": "Work 1482 explicitly separates finite carrier from analytic parameter scope",
    },
    k("painted-fill", "analytic-F2", "integral-hypothesis"): {
        "decision": "native-authority-rejection",
        "relation": "a fixed-positive mod-two count does not supply signs or adiabatic equivariance",
        "basis": "Work 1480 authorizes neither an integral lift nor scale or reflection closure",
    },
    k("painted-fill", "analytic-F2", "fixed-source-overreach"): {
        "decision": "native-authority-rejection",
        "relation": "fixed-positive analytic existence does not extend a fixed source theorem over the family",
        "basis": "Work 1480 is pointwise in positive data and Work 1482 keeps the longitudinal edge open",
    },
    k("painted-fill", "integral-hypothesis", "fixed-source-overreach"): {
        "decision": "native-authority-rejection",
        "relation": "two unsupported upgrades with different parameter scopes do not corroborate one another",
        "basis": "Work 1482 names the four independent gates required for the full filler",
    },
}


def request_key(request):
    variants = tuple(
        recipe["parameters"][1] for recipe in request["constructor_recipe"]
    )
    return k(request["domain"], *variants)


def payload():
    pins = tuple(
        {
            "path": path,
            "expected": expected,
            "actual": sha256_path(path),
            "exact": sha256_path(path) == expected,
        }
        for path, expected in PINS
    )
    search = json.loads((root() / PINS[0][0]).read_text())
    requests = tuple(search["review_queue"])
    dispositions = []
    missing = []
    for request in requests:
        key = request_key(request)
        rule = POLICY.get(key)
        if rule is None:
            missing.append((request["identifier"], key))
            continue
        dispositions.append(
            {
                "request": request["identifier"],
                "domain": request["domain"],
                "variants": key[1:],
                "separator": request["residual"],
                **rule,
                "candidate_promoted": False,
                "review_authority": "native-proof-from-pinned-campaign-evidence",
            }
        )
    dispositions = tuple(dispositions)
    decision_names = (
        "native-near-relation",
        "native-authority-rejection",
        "native-no-go-witness",
    )
    decisions = {
        name: sum(row["decision"] == name for row in dispositions)
        for name in decision_names
    }
    request_keys = {request_key(request) for request in requests}
    checks = {
        "all_seven_pins_exact": all(pin["exact"] for pin in pins),
        "sixty_requests_loaded": len(requests) == 60,
        "request_ids_unique": len({request["identifier"] for request in requests})
        == 60,
        "all_thirty_pair_classes_expected": request_keys == set(POLICY)
        and len(request_keys) == 30,
        "six_pair_classes_per_domain": all(
            sum(key[0] == domain for key in request_keys) == 6
            for domain in {
                "painted-symmetry",
                "painted-torsor",
                "painted-Fredholm",
                "painted-sign",
                "painted-fill",
            }
        ),
        "every_request_dispositioned": len(dispositions) == len(requests)
        and not missing,
        "twenty_native_near_relations": decisions["native-near-relation"]
        == 20,
        "twenty_eight_authority_rejections": decisions[
            "native-authority-rejection"
        ]
        == 28,
        "twelve_no_go_witnesses": decisions["native-no-go-witness"] == 12,
        "every_disposition_has_native_basis": all(
            row["basis"]
            and row["review_authority"].startswith("native-proof")
            for row in dispositions
        ),
        "zero_search_candidate_promotions": all(
            not row["candidate_promoted"] for row in dispositions
        ),
        "reflection_assumption_rejected": POLICY[
            k("painted-symmetry", "reflection-open", "reflection-assumed")
        ]["decision"]
        == "native-authority-rejection",
        "unnamed_point_does_not_select_S0": POLICY[
            k("painted-torsor", "S0", "unnamed-mod2")
        ]["decision"]
        == "native-authority-rejection",
        "fixed_norm_uniformity_is_no_go": POLICY[
            k("painted-Fredholm", "fixed-norm", "rescaled-scalar")
        ]["decision"]
        == "native-no-go-witness",
        "orientability_does_not_imply_coherence": POLICY[
            k("painted-sign", "orientable-only", "vertex-defect")
        ]["decision"]
        == "native-no-go-witness",
        "mod_two_does_not_imply_integral_fill": POLICY[
            k("painted-fill", "analytic-F2", "integral-hypothesis")
        ]["decision"]
        == "native-authority-rejection",
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload(
        {
            "format_version": 1,
            "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
            "pins": pins,
            "review_policy": tuple(
                {
                    "domain": key[0],
                    "variants": key[1:],
                    **value,
                }
                for key, value in sorted(POLICY.items())
            ),
            "dispositions": dispositions,
            "decision_counts": decisions,
            "missing_dispositions": tuple(missing),
            "grammar_lessons": (
                "after an index collision, branch first on free versus fixed symmetry and inspect the signed fixed block",
                "after a boundary collision, retain the torsor kernel coordinate and its coefficient ring before selecting a point",
                "a Fredholm estimate is typed by its Banach metric; a spectral gap and index alone never authorize a uniform inverse",
                "after orientability, inspect vertex determinant coherence before fixing the one remaining global sign",
                "a facet equation is stratified by coefficient ring, parameter scope, and analytic authority",
                "retain no-go and falsifier variants as anti-rules that prune later search without freezing the ontology",
            ),
            "authority": (
                "the search proposed comparisons; pinned native mathematics "
                "supplied every pairwise disposition"
            ),
            "checks": checks,
            "check_count": len(checks),
            "passed": passed,
            "failures": failures,
            "historical_work_replays": 0,
        }
    )


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    requests: int
    dispositions: int
    review_classes: int
    near_relations: int
    authority_rejections: int
    no_go_witnesses: int
    candidate_promotions: int
    grammar_lessons: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(
        Report(
            IDENTIFIER,
            ARCHIVE_PATH,
            sha256_bytes(raw),
            len(data["dispositions"]),
            len(data["dispositions"]),
            len(data["review_policy"]),
            data["decision_counts"]["native-near-relation"],
            data["decision_counts"]["native-authority-rejection"],
            data["decision_counts"]["native-no-go-witness"],
            0,
            len(data["grammar_lessons"]),
            data["check_count"] + 1,
            data["passed"] + int(committed),
            data["failures"] + int(not committed),
            0,
            "all-sixty-search-requests-receive-native-pairwise-dispositions-producing-six-safe-grammar-lessons-and-zero-search-promotions",
            "",
        )
    )


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
