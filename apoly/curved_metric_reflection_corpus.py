"""Work 873: anonymous curved-metric discovery corpus and sealed attack deck."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import argparse
import hashlib
import json
from pathlib import Path

from lozenge_curvature_adapter import canonical, digest, seal
from nonlinear_quiver_hessian import incidence, weighted_hessian


IDENTIFIER = "Coh_poly/work873-curved-metric-reflection-corpus/v1"
CORPUS_PATH = "evidence/curved-metric-reflection-corpus-v1.json"
ATTACK_PATH = "evidence/curved-metric-reflection-attacks-v1.json"
EXPECTED_CORPUS_SHA256 = "c151a8048bc665711596c41ea5c3c0743a76daeb0c44b3348bb901f028133ec1"
EXPECTED_ATTACK_SHA256 = "0f3498ae09f9a079517a617bfa7b5b438c88bc35f59600f1a968cdfac7257a06"
EXPECTED_REPORT_DIGEST = "22f49eaa1254ed2d5f85e7ec7810da56cc8e204bbc48a8107e4d5d6ae3ae84ca"

SOURCE_PINS = (
    ("evidence/curved-categorical-metrics-charter-v1.json", "52e5880f54a15d98eabd161418078741eda8e5480b13fcf993e44b3ee2a3607e"),
    ("evidence/lozenge-curvature-adapter-v1.json", "1f6ed4709962d54b285ff75483b9e723208d10fe6bdb052a641139fc55143c2e"),
    ("evidence/lozenge-twist-transport-v1.json", "b6b7c39d6e5ad53b52197627f1eaf3d4989c28c5d585e5a9b55e80e42668f097"),
    ("evidence/lozenge-idempotent-compression-v1.json", "b6d71514040b4589907051d1ec0962731e789173c5563f64c4adc2c3debb142a"),
    ("evidence/mass-measure-phase-energy-v1.json", "97825f58e26251f5ca2c558d82cd14290b028b9bc2a1ee6b22882de794f3c2e8"),
    ("evidence/exact-triangle-mass-observer-v1.json", "c80999241be72f4b20fc73cc6a684a14aba31e83ebca1b9cf3b4ca2d2c6230af"),
    ("evidence/nonlinear-quiver-hessian-v1.json", "05a85eafa76674d2b2a5211701c6704852c148350f710b709abe7715963eb022"),
    ("evidence/laplacian-fitting-tropical-bridge-v1.json", "599db752cdfb7862b1aee96bc2a0f5ea242f4b05d02e7fa53869233576b88913"),
    ("evidence/harmonic-metric-regime-controls-v1.json", "d08239dfa12fbb55f524ac0f0b6b87bf5e8a024f72e947b856b4f502a3444980"),
    ("evidence/guarded-BGP-reflection-v1.json", "ec1b032465ef5b8fc05084d8a4581d17593ed97e63e3fd84f99a4fb25cec021d"),
    ("evidence/paired-filtration-total-cofiber-v1.json", "3e93ff683aaf5c8ce502628aadc69d325ca583322e8dddda10752b9d3814e4b0"),
    ("evidence/categorical-metric-two-fibre-v1.json", "eefc1553a8d80ff0ecca5df8dcb5e83ae436202babd282689f304f68dd602d57"),
    ("evidence/truncated-comonadic-metric-tower-v1.json", "38b202a97228e7791186fe8a9de3ebf08a439673856220020c03b70ba1712314"),
    ("evidence/EML-jacobian-phase-adapter-v1.json", "586e806a49c85c886f5475567b90dd6ae3a14abe00b42dfa5fdeac1e42d3e65e"),
    ("evidence/curved-metric-adapter-matrix-v1.json", "554dac218e215e6795189a0fcc199078da7848afa32982d4d60d4f6eb5698a1c"),
    ("evidence/spectral-honeycomb-hypothesis-ledger-v1.json", "94e2d11c94fe0998a93fedf182b672dbcec67d9a4b0e9bd31223cb821f297fb2"),
)

GRAMMAR = (
    "degree-two-polynomial-identity", "affine-recurrence",
    "matrix-Gram-or-Laplacian-factorization", "kernel-and-rank-relation",
    "guarded-implication", "typed-observer-collision",
    "correction-or-loss-receipt", "invariance-under-paired-rescaling",
    "staged-versus-direct-composition", "strict-information-order",
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def discovery_rows():
    rows = []
    serial = 0

    def add(family, sort, guard, values):
        nonlocal serial
        serial += 1
        rows.append({"id": f"Q{serial:03d}", "family": family,
                     "sort": sort, "guard": guard, "values": values})

    for left, right in ((1, 1), (1, 2), (1, 4), (2, 3),
                        (2, 5), (3, 4), (3, 7), (5, 8)):
        total = left + right
        observed = abs(left - right)
        add("A", "nonnegative-scalar-packet", "two-positive-components", {
            "u": total, "v": observed, "q": total * total - observed * observed,
            "g": total - observed, "s": total + observed,
        })

    incidence_packets = (
        (incidence(2, ((0, 1),)), (1,)),
        (incidence(2, ((0, 1),)), (3,)),
        (incidence(3, ((0, 1), (1, 2), (2, 0))), (1, 1, 1)),
        (incidence(3, ((0, 1), (1, 2), (2, 0))), (2, 2, 2)),
        (incidence(3, ((0, 1), (1, 2))), (1, 4)),
        (incidence(4, ((0, 1), (2, 3))), (2, 5)),
    )
    for B, weights in incidence_packets:
        H = weighted_hessian(B, weights)
        add("B", "integer-matrix-packet", "positive-diagonal-weight", {
            "operator": B, "weights": weights, "gram": H,
            "constant_vector": tuple(1 for _ in range(len(H))),
        })

    for level in range(7):
        add("C", "graded-count-packet", "nonnegative-level", {
            "level": level, "a": 2 * level + 1,
            "b": 4 * level * (level + 1), "base": 1,
        })

    for left, right in ((1, 3), (2, 2), (1, 4), (2, 3), (1, 5), (3, 3)):
        add("D", "valuation-profile", "finite-diagonal-presentation", {
            "profile": tuple(sorted((left, right))),
            "top": left + right, "lower": min(left, right),
        })

    for scale in (-3, -2, -1, 1, 2, 3, 4, 6):
        incoming = (scale, -scale)
        outgoing = 12 // scale
        add("E", "paired-linear-map", "nonzero-divisor-scale", {
            "scale": scale, "incoming": incoming, "outgoing": outgoing,
            "composite": tuple(outgoing * value for value in incoming),
        })

    for ambient, receipt in ((1, -1), (2, -2), (3, -1), (0, 4), (-2, 5)):
        add("F", "correction-packet", "typed-additive-corner", {
            "ambient": ambient, "receipt": receipt,
            "corrected": ambient + receipt, "naive": ambient,
        })

    for n, A, B in ((2, (0,), (0,)), (2, (0,), (1,)),
                    (3, (0, 1), (1, 2)), (3, (), ()),
                    (4, (0, 1), (2, 3)), (4, (0, 2), (0, 2))):
        intersection = len(set(A) & set(B))
        union = len(set(A) | set(B))
        add("G", "two-degree-attachment", "coordinate-subobjects", {
            "n": n, "a": len(A), "b": len(B),
            "h_low": intersection, "h_high": n - union,
            "quotients": (n - len(A), n - len(B)),
        })
    return tuple(rows)


def attack_rows():
    labels = (
        ("central-source", "zero-derived-map-with-nonzero-source"),
        ("wrapped-lift", "zero-quadratic-with-distinct-based-support"),
        ("indefinite-form", "zero-energy-with-nonzero-vector"),
        ("top-minor", "equal-top-observer-with-unequal-lower-observer"),
        ("valued-support", "equal-valuation-with-different-support"),
        ("zero-output", "zero-output-with-nonzero-inverse-witness"),
        ("fixed-lift", "base-arrow-without-fixed-witness-lift"),
        ("sign-guard", "positive-equation-used-at-nonpositive-parameter"),
        ("rank-guard", "negative-reflected-rank"),
        ("boundary-only", "conservation-with-failed-feasibility-inequality"),
        ("sheet-collision", "equal-first-derivative-with-distinct-lift"),
        ("jet-collision", "equal-first-jet-with-unequal-second-jet"),
        ("pivot-control", "nonunit-pivot-used-for-deletion"),
        ("realization-control", "closed-boundary-without-attached-cell"),
        ("tower-control", "nonzero-two-step-transition-called-square-zero"),
        ("regime-control", "reverse-implication-imported-across-context"),
        ("support-control", "support-graph-called-full-moduli-point"),
        ("geometry-control", "positive-real-Hessian-called-complex-metric"),
    )
    return tuple({"id": f"X{i:03d}", "opaque_type": opaque,
                  "expected_failure_class": failure, "withheld": True}
                 for i, (opaque, failure) in enumerate(labels, 1))


def corpus_payload():
    pins = source_rows()
    rows = discovery_rows()
    family_counts = {family: sum(row["family"] == family for row in rows)
                     for family in "ABCDEFG"}
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-discovery/v1"),
        "source_pins": pins,
        "blinding": {
            "removed": ("work numbers", "lineage names", "paper terminology", "theorem labels", "intended conclusions"),
            "retained": ("sorts", "guards", "domains", "orientations", "maps", "witness fields"),
        },
        "grammar": GRAMMAR,
        "rows": rows,
        "family_counts": family_counts,
        "promotion_policy": "review requests only; no candidate is ingested without independent reconstruction",
        "historical_work_replays": 0,
    }
    payload["corpus_digest"] = digest({**payload, "corpus_digest": ""})
    return payload


def attack_payload():
    rows = attack_rows()
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-attacks/v1"),
        "rows": rows,
        "visible_to_work874_search": False,
        "release_stage": "Work 875 independent reconstruction",
        "historical_work_replays": 0,
    }
    payload["attack_digest"] = digest({**payload, "attack_digest": ""})
    return payload


def payload_bytes(payload):
    return (json.dumps(canonical(payload), indent=2, sort_keys=True) + "\n").encode()


def corpus_bytes():
    return payload_bytes(corpus_payload())


def attack_bytes():
    return payload_bytes(attack_payload())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    corpus_path: str
    corpus_sha256: str
    attack_path: str
    attack_sha256: str
    source_pins: int
    discovery_rows: int
    families: int
    grammar_productions: int
    attacks: int
    corpus_checks: int
    attack_checks: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    corpus = corpus_payload()
    attacks = attack_payload()
    corpus_raw, attack_raw = corpus_bytes(), attack_bytes()
    committed = not check_committed or (
        (root() / CORPUS_PATH).exists() and (root() / CORPUS_PATH).read_bytes() == corpus_raw
        and (root() / ATTACK_PATH).exists() and (root() / ATTACK_PATH).read_bytes() == attack_raw
    )
    corpus_checks = sum((
        len(corpus["source_pins"]) == 16,
        all(row["exact"] for row in corpus["source_pins"]),
        len(corpus["rows"]) == 46,
        len(corpus["family_counts"]) == 7,
        sum(corpus["family_counts"].values()) == 46,
        len(corpus["grammar"]) == 10,
        len({row["id"] for row in corpus["rows"]}) == 46,
        all(row["sort"] and row["guard"] for row in corpus["rows"]),
        corpus["historical_work_replays"] == 0,
        committed,
    ))
    attack_checks = sum((
        len(attacks["rows"]) == 18,
        len({row["id"] for row in attacks["rows"]}) == 18,
        all(row["withheld"] for row in attacks["rows"]),
        not attacks["visible_to_work874_search"],
        attacks["historical_work_replays"] == 0,
    ))
    return seal(Report(
        IDENTIFIER, CORPUS_PATH, hashlib.sha256(corpus_raw).hexdigest(),
        ATTACK_PATH, hashlib.sha256(attack_raw).hexdigest(),
        len(corpus["source_pins"]), len(corpus["rows"]), len(corpus["family_counts"]),
        len(corpus["grammar"]), len(attacks["rows"]), corpus_checks, attack_checks,
        0, "one-anonymous-corpus-and-one-sealed-attack-deck-support-discovery-without-historical-replay-or-semantic-label-leakage", "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        (report.source_pins, report.discovery_rows, report.families,
         report.grammar_productions, report.attacks) == (16, 46, 7, 10, 18),
        (report.corpus_checks, report.attack_checks) == (10, 5),
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.corpus_sha256 == EXPECTED_CORPUS_SHA256,
        not freeze_digest or report.attack_sha256 == EXPECTED_ATTACK_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 873 curved metric reflection corpus", checks, report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        (root() / CORPUS_PATH).write_bytes(corpus_bytes())
        (root() / ATTACK_PATH).write_bytes(attack_bytes())
    print(json.dumps(canonical(self_check(not args.no_freeze, not args.write)), indent=2))


if __name__ == "__main__":
    main()
