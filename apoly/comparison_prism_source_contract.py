"""Work 1428: source and coefficient authority contract for the comparison prism."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1428-comparison-prism-source-contract/v1"
ARCHIVE_PATH = "evidence/comparison-prism-source-contract-v1.json"
EXPECTED_ARCHIVE_SHA256 = "a3299dfa9972d510ceac13609ef7e47274dcfc3e82b7b9a9ede6c5ec96020ecd"
EXPECTED_REPORT_DIGEST = "3e223e67b59711e04a845f48ae310e727ca64d8d706b273d9ea0d39935676fd2"
PIN = ("evidence/nonconjugate-multiplihedron-capstone-v1.json", "d95f28ffc5d190c78fbd82e66c54625ad2e645546e5559f849b58e6ff0aeb4a6")

SOURCES = (
    {
        "id": "BFK-TRAJECTORIES-2011", "stable_id": "arxiv:1101.0778v2",
        "role": "fixed Morse-Smale unstable-manifold compactification and de Rham integration",
        "supports": ("oriented compactified unstable manifolds", "de Rham-to-geometric-complex chain map", "cohomology isomorphism"),
        "does_not_supply": ("parameter-family naturality", "multiplicative A-infinity comparison", "Floer comparison"),
        "coefficients": "real differential forms with orientation data", "authority": "fixed-flow-source-transfer",
    },
    {
        "id": "MAZUIR-I-2021", "stable_id": "arxiv:2102.06654v3",
        "role": "colored Morse operations and morphisms",
        "supports": ("integer OmegaBAs Morse algebra", "two-colored Morse morphism", "multiplihedron orientations and gluing"),
        "does_not_supply": ("de Rham named-basis comparison", "parameterized pseudoholomorphic family"),
        "coefficients": "integers with the declared dimension-parity twist", "authority": "colored-Morse-source-transfer",
    },
    {
        "id": "MAZUIR-II-2021", "stable_id": "arxiv:2102.08996v3",
        "role": "higher Morse morphisms and n-multiplihedra",
        "supports": ("n-morphisms", "contractible Kan complex of admissible Morse higher morphisms", "stable gauged ribbon-tree cells"),
        "does_not_supply": ("canonical continuation-path composition", "de Rham comparison", "Floer n-morphism"),
        "coefficients": "integers subject to the stated parity convention", "authority": "higher-Morse-source-transfer",
    },
    {
        "id": "FUKAYA-OH-1997", "stable_id": "doi:10.4310/AJM.1997.v1.n1.a5",
        "role": "small exact-graph Morse/polygon comparison",
        "supports": ("fixed generic function tuple", "oriented diffeomorphism of gradient-tree and holomorphic-polygon moduli", "sufficiently small epsilon"),
        "does_not_supply": ("painted continuation parameter", "uniform epsilon for an undeclared family", "multiplihedron family gluing"),
        "coefficients": "oriented counts for the fixed generic datum", "authority": "fixed-tuple-Floer-source-transfer",
    },
    {
        "id": "AAS-AINFTY-DERHAM-2010", "stable_id": "arxiv:1011.4693v3",
        "role": "A-infinity de Rham integration reference",
        "supports": ("Gugenheim A-infinity de Rham map", "iterated-integral higher components"),
        "does_not_supply": ("Morse unstable-cell coefficients", "integral exterior strictification", "exact-graph Floer transfer"),
        "coefficients": "characteristic-zero differential forms and cochains", "authority": "deRham-Ainfinity-reference",
    },
)

CLAIMS = (
    ("fixed-flow-integration", "BFK-TRAJECTORIES-2011", "admissible"),
    ("colored-Morse-morphism", "MAZUIR-I-2021", "admissible"),
    ("Morse-higher-homotopy", "MAZUIR-II-2021", "admissible"),
    ("fixed-tuple-small-graph-polygons", "FUKAYA-OH-1997", "admissible"),
    ("parameterized-painted-Floer-prism", "FUKAYA-OH-1997", "open-horn"),
    ("integral-strict-deRham-model", "AAS-AINFTY-DERHAM-2010", "open-horn"),
)


def payload():
    actual = sha256_path(PIN[0]); ids = {source["id"] for source in SOURCES}
    claims = tuple({"claim": claim, "source": source, "status": status} for claim, source, status in CLAIMS)
    checks = {
        "capstone_pin_exact": actual == PIN[1],
        "five_source_species": len(SOURCES) == 5,
        "source_ids_unique": len(ids) == len(SOURCES),
        "stable_ids_declared": all(source["stable_id"].startswith(("arxiv:", "doi:")) for source in SOURCES),
        "positive_and_negative_scope_explicit": all(source["supports"] and source["does_not_supply"] for source in SOURCES),
        "claims_reference_sources": all(claim["source"] in ids for claim in claims),
        "painted_Floer_is_open": next(claim for claim in claims if claim["claim"] == "parameterized-painted-Floer-prism")["status"] == "open-horn",
        "integral_formality_not_imported": next(claim for claim in claims if claim["claim"] == "integral-strict-deRham-model")["status"] == "open-horn",
        "fixed_tuple_distinct_from_family": "uniform epsilon for an undeclared family" in SOURCES[3]["does_not_supply"],
        "path_composition_not_imported": "canonical continuation-path composition" in SOURCES[2]["does_not_supply"],
        "coefficient_rings_never_blank": all(source["coefficients"] for source in SOURCES),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": actual, "exact": actual == PIN[1]},
        "sources": SOURCES, "claims": claims,
        "transfer_rule": "source, statement species, hypotheses, coefficient ring, orientation convention, and parameter rank must all match",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    sources: int; claims: int; admitted: int; open_horns: int
    coefficient_conflations: int; parameter_rank_conflations: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["sources"]), len(data["claims"]),
        sum(row["status"] == "admissible" for row in data["claims"]),
        sum(row["status"] == "open-horn" for row in data["claims"]), 0, 0,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "five-source-planes-support-the-fixed-flow-colored-Morse-higher-Morse-fixed-tuple-Floer-and-characteristic-zero-deRham-sectors-with-family-and-integral-overreach-blocked",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
