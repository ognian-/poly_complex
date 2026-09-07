"""Work 1775: charter Krasner residual hypergeometry and collision coherence."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report,
    sha256_bytes, sha256_path,
)

IDENTIFIER = "Coh_poly/work1775-krasner-residual-hypergeometry-charter/v1"
ARCHIVE_PATH = "evidence/krasner-residual-hypergeometry-charter-v1.json"

PINS = (
    ("theory-90.md", "9dca51a73829ae75640969547345d38fbfe0300831b70051dc1fb5abbf3db9ef"),
    ("controlled-decomposition-global-integration.md", "8dc28b36ebef5338a556df1c0241c0746e64da040be5347288a7e18f529f35e3"),
    ("global-relation-complex-roadmap.md", "0c614df46c9897e50b4b33990fdde4c3d9064bf6fb3fe4ad92fae01dd19f30c5"),
    ("work-1774.md", "1cd43ae05dc42c2abbcc70de3206f9d89bfa3aba9ef3505ced7b23bcb4f1fea1"),
)

GATES = (
    ("source-and-quotient-foundation", 1775, 1782),
    ("witness-and-associahedral-coherence", 1783, 1790),
    ("polynomial-factorization-matroid-transport", 1791, 1800),
    ("controlled-collision-and-BGP-frontier", 1801, 1810),
    ("valued-towers-and-reflective-integration", 1811, 1818),
    ("blind-adjudication-and-publication", 1819, 1822),
)

LABORATORIES = (
    "two-element-Krasner", "finite-nontrivial-quotient", "sign-and-tropical",
    "non-singleton-hyperaddition", "associativity-pentagon",
    "polynomial-shadow-separation", "U23-Pluecker-Bergman",
    "weak-strong-hypersystem-warning", "spectral-collision-block",
    "higher-rank-sink-or-nonsource-A3", "valued-hyperfield-tower",
    "homological-sieve-blind-ranking",
)

FORBIDDEN = (
    "quotient-set=>hyperfield", "output-set-equality=>witness-equivalence",
    "relational-descent=>representative-reconstruction",
    "finite-contractible-witness=>Bing-shrinkability",
    "hyperaddition=>provenance-free-nondeterminism",
    "hyperpolynomials=>ordinary-polynomial-ring",
    "hyperroot=>chosen-lift-factorization", "Krasner-shadow=>oriented-valuated",
    "tropical-roots=>coefficient-residue", "root-multiplicity=>projector",
    "characteristic-polynomial=>block-frame", "Pluecker-support=>realizability",
    "matroid-shadow=>BGP-covariance", "sign-valuation-decay=>metric-Lyapunov",
    "valued-truncation=>perfectoid", "truncation-tower=>condensed-realization",
    "weak-matroid=>strong-matroid", "tract=hypersystem=hyperfield",
    "homological-sieve=>filler", "search-score=>promotion",
)

SOURCES = (
    ("Krasner-1983", "https://doi.org/10.1155/S0161171283000265", "multiplicative-quotient-hyperring"),
    ("Viro-2010", "https://arxiv.org/abs/1006.3034", "tropical-phase-dequantization"),
    ("Baker-Bowler", "https://arxiv.org/abs/1601.01204", "matroids-over-hyperfields"),
    ("Baker-Lorscheid", "https://arxiv.org/abs/1811.04966", "root-multiplicity"),
    ("Jun", "https://arxiv.org/abs/1707.09348", "hyperfield-point-topologies"),
    ("Lee", "https://arxiv.org/abs/1809.02483", "valued-hyperfields-truncated-DVRs"),
    ("Smith", "https://arxiv.org/abs/2406.03167", "tropical-extensions-of-tracts"),
    ("Akian-Gaubert-Rowen", "https://arxiv.org/abs/2207.06739", "hypersystem-envelope"),
)


def payload():
    pins = tuple({"path": p, "expected": e, "actual": sha256_path(p),
                  "exact": sha256_path(p) == e} for p, e in PINS)
    text = (root() / "krasner-residual-hypergeometry-campaign.md").read_text()
    works = tuple(n for _, lo, hi in GATES for n in range(lo, hi + 1))
    checks = {
        "four_predecessor_pins_exact": all(row["exact"] for row in pins),
        "forty_eight_consecutive_works": works == tuple(range(1775, 1823)),
        "six_contiguous_gates": len(GATES) == 6 and all(
            GATES[i][2] + 1 == GATES[i + 1][1] for i in range(5)),
        "twelve_required_laboratories": len(LABORATORIES) == 12,
        "twenty_forbidden_promotions": len(FORBIDDEN) == 20,
        "eight_primary_source_contracts": len(SOURCES) == 8,
        "relation_not_function_is_explicit": "descends to a relation" in text,
        "historical_replays_zero": "Historical Works are not replayed" in text,
        "theorem_or_obstruction_success": "theorem and a sharp obstruction" in text,
        "freeze_evidence": "Freeze evidence, not ontology" in text,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pins": pins, "works": works, "gates": GATES,
        "laboratories": LABORATORIES, "forbidden_promotions": FORBIDDEN,
        "source_contracts": tuple({"name": a, "url": b, "scope": c} for a, b, c in SOURCES),
        "governing_question": "when failed functional descent becomes exact relational descent with typed witness fibres",
        "search_authority": "candidate-visibility-only",
        "proof_authority": "native-proof-or-independent-reconstruction",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    works: int; gates: int; laboratories: int; forbidden: int; sources: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["works"]),
        len(data["gates"]), len(data["laboratories"]), len(data["forbidden_promotions"]),
        len(data["source_contracts"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "forty-eight-work-Krasner-residual-hypergeometry-campaign-chartered", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(); print(report)
    if report.failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

