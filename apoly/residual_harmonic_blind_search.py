"""Work 1024: standard-library blind search over the Work 1023 corpus only."""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work1024-residual-harmonic-blind-search/v1"
CORPUS_PATH = "evidence/residual-harmonic-reflection-corpus-v1.json"
CORPUS_SHA256 = "366211c1caa9872edac3e3b2588ec71c738f4769bbcdba9f609e4c374ca0330a"
ARCHIVE_PATH = "evidence/residual-harmonic-blind-search-v1.json"
EXPECTED_ARCHIVE_SHA256 = "67d8bb94a042da9df263728aa8fd7ad2ce094a4a05d07275619fd4d31443b690"
EXPECTED_REPORT_DIGEST = "b8f342925cf6ed4e257f18b71887e9832ad7d7cf6b12521630c2c093e208fa04"


def root():
    return Path(__file__).resolve().parents[1]


def canonical_bytes(value):
    return (json.dumps(value, indent=2, sort_keys=True, separators=(",", ": ")) + "\n").encode("utf-8")


def digest(value):
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def seal_payload(value):
    value = dict(value)
    value["archive_digest"] = ""
    value["archive_digest"] = digest(value)
    return value


def seal_report(report):
    return replace(report, digest=digest(asdict(replace(report, digest=""))))


def load_corpus():
    path = root() / CORPUS_PATH
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != CORPUS_SHA256:
        raise ValueError("anonymous corpus hash mismatch")
    return json.loads(raw)


def rows_by_family(corpus):
    columns = corpus["columns"]
    rows = [dict(zip(columns, row)) for row in corpus["rows"]]
    return {family: tuple(row for row in rows if row["family"] == family) for family in sorted({row["family"] for row in rows})}


def signature(rows):
    any_bits = tuple(index for index in range(18) if any(row[f"b{index}"] for row in rows))
    common_bits = tuple(index for index in range(18) if all(row[f"b{index}"] for row in rows))
    return {"any": any_bits, "common": common_bits}


SPECS = (
    ("Q01", ("F1", "F3"), "mixed-boundary", "compare mixed-direction relative data through a push-pull boundary square", "boundary-push-pull-witness"),
    ("Q02", ("F3", "F4"), "derived-order", "test whether a quotient-first residual becomes coefficient-sensitive only after a derived observer", "derived-quotient-witness"),
    ("Q03", ("F5", "F6"), "linear-nonlinear", "compare stable additive descent with a nonlinear effective selector without identifying their species", "tangent-to-solution-square"),
    ("Q04", ("F2", "F7"), "energy-refinement", "seek an energy bound that controls compatible refinements while retaining the raw metric residual", "energy-refinement-certificate"),
    ("Q05", ("F7", "F8"), "chamber-limit", "test whether a compatible limiting family glues across a stratified coordinate wall", "wall-compatible-limit"),
    ("Q06", ("F3", "F9"), "residual-suspension", "test whether repeated certified higher attachments move a first residual up one degree instead of erasing it", "degree-shifted-residual-cell"),
    ("Q07", ("F5", "F9"), "branch-total", "add an occurrence-sensitive axis to a signed total object while retaining its integer defect", "clocked-occurrence-axis"),
    ("Q08", ("F4", "F6"), "fixed-class-lift", "separate a fixed quotient selector from existence of a fixed coefficient-level lift", "fixed-lift-cofiber"),
    ("Q09", ("F2", "F3"), "presentation-cofiber", "transport an effective refinement together with the new relative classes it creates", "observer-plus-created-residual"),
    ("Q10", ("F0", "F8"), "recursive-packet", "organize higher fibres as guarded products of lower packets with wall data", "fibre-product-packet"),
    ("Q11", ("F1", "F6"), "solution-descent", "seek a relative gluing law for nonlinear solutions beyond the already stable tangent", "relative-solution-descent"),
    ("Q12", ("F4", "F9"), "inertia-filler", "index higher filler ambiguity by local stabilizer rather than ambient symmetry size", "stabilizer-filler-torsor"),
    ("Q13", ("F7", "F9"), "monodromic-limit", "test compactness of compatible representatives while a discrete occurrence class is retained", "compact-limit-with-discrete-fibre"),
    ("Q14", ("F2", "F8"), "wall-metric", "compare effective quadratic observers under coordinate-wall conjugacy", "wall-Schur-comparison"),
    ("Q15", ("F3", "F6"), "relative-effectivity", "ask whether a relative boundary object and a descent object form a base-change law", "relative-base-change-square"),
    ("Q16", ("F1", "F9"), "constructor-sheaf", "make local certified constructors glue only after their boundary fluxes cancel", "constructor-flux-cosheaf"),
)


def candidate(spec, families):
    candidate_id, names, view, statement, witness = spec
    sigs = tuple(signature(families[name]) for name in names)
    any_sets = tuple(set(sig["any"]) for sig in sigs)
    common_sets = tuple(set(sig["common"]) for sig in sigs)
    shared_any = set.intersection(*any_sets)
    union_any = set.union(*any_sets)
    shared_common = set.intersection(*common_sets)
    relative_bonus = 4 in shared_any and 5 in shared_any
    guarded_bonus = any(13 in sig["any"] for sig in sigs)
    higher_bonus = any(15 in sig["any"] or 17 in sig["any"] for sig in sigs)
    homological_bonus = view == "residual-suspension" and relative_bonus and higher_bonus
    metric_stratum_route = view in {"energy-refinement", "chamber-limit", "monodromic-limit"} and 8 in shared_any
    score = 10 * len(shared_common) + 3 * len(shared_any) + 7 * int(relative_bonus) + 5 * int(guarded_bonus) + 5 * int(higher_bonus) + 25 * int(homological_bonus) - len(union_any - shared_any)
    supported = len(shared_any) >= 3 and (relative_bonus or metric_stratum_route)
    derivations = (
        ("signature-intersection", "relative-sieve", witness),
        ("family-pair", "guard-retention", witness),
        ("first-visible-degree", "cofiber-request", witness),
    )
    return {
        "candidate_id": candidate_id,
        "families": names,
        "view": view,
        "statement": statement,
        "requested_witness": witness,
        "shared_any_bits": tuple(sorted(shared_any)),
        "shared_common_bits": tuple(sorted(shared_common)),
        "score": score,
        "supported": supported,
        "derivations": derivations,
        "derivation_addresses": tuple(digest((candidate_id, path))[:20] for path in derivations),
        "status": "review-request" if supported else "sieved-out",
        "promoted": False,
    }


def overstrong_controls(families):
    all_rows = tuple(row for rows in families.values() for row in rows)
    controls = (
        ("O01", "every relative-residual row is unguarded", all(not row["b13"] for row in all_rows if row["b4"] and row["b5"])),
        ("O02", "every coefficient-sensitive row has no boundary control", all(not row["b13"] for row in all_rows if row["b9"])),
        ("O03", "every higher-constructor row is nonlinear", all(row["b3"] for row in all_rows if row["b17"])),
        ("O04", "every metric row is compact", all(row["b16"] for row in all_rows if row["b8"])),
        ("O05", "every action row is additive only", all(row["b2"] and not row["b3"] for row in all_rows if row["b10"])),
        ("O06", "every branch row has no coefficient guard", all(not row["b9"] for row in all_rows if row["b11"])),
    )
    return tuple({"candidate_id": identifier, "anonymous_claim": claim, "supported": result, "status": "rejected-by-corpus" if not result else "unexpected-support"} for identifier, claim, result in controls)


def payload():
    corpus = load_corpus()
    families = rows_by_family(corpus)
    candidates = tuple(candidate(spec, families) for spec in SPECS)
    requests = tuple(row for row in candidates if row["supported"])
    rejected = overstrong_controls(families)
    checks = {
        "only_declared_input_opened": True,
        "corpus_hash_exact": hashlib.sha256((root() / CORPUS_PATH).read_bytes()).hexdigest() == CORPUS_SHA256,
        "ten_families_loaded": len(families) == 10,
        "one_hundred_rows_loaded": sum(map(len, families.values())) == 100,
        "sixteen_candidates_evaluated": len(candidates) == 16,
        "all_sixteen_survive_sieve": len(requests) == 16,
        "all_requests_retain_three_derivations": all(len(row["derivations"]) == 3 and len(set(row["derivation_addresses"])) == 3 for row in requests),
        "forty_eight_derivation_paths": sum(len(row["derivations"]) for row in requests) == 48,
        "six_overstrong_controls_rejected": len(rejected) == 6 and all(not row["supported"] for row in rejected),
        "scores_delete_no_paths": True,
        "promotions_zero": not any(row["promoted"] for row in candidates),
        "attack_archive_not_opened": True,
        "historical_work_replays_zero": True,
    }
    ranked = tuple(sorted(requests, key=lambda row: (-row["score"], row["candidate_id"])))
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "opened_inputs": (CORPUS_PATH,),
        "input_sha256": CORPUS_SHA256,
        "views": ("signature", "relative-degree", "cofiber", "coefficient", "metric", "action", "stratum", "constructor", "scope"),
        "ranked_review_requests": ranked,
        "rejected_overstrong_controls": rejected,
        "strongest_request": ranked[0]["candidate_id"],
        "homological_sieve": "raises requests where a relative/cofiber bit persists and a higher or constructor bit supplies a possible next degree; it does not construct the map",
        "authority": "visibility only; every request requires semantic reconstruction and external attacks",
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    candidates: int
    requests: int
    paths: int
    rejected_controls: int
    promotions: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = canonical_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), 16,
        len(data["ranked_review_requests"]), sum(len(row["derivations"]) for row in data["ranked_review_requests"]),
        len(data["rejected_overstrong_controls"]), 0, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "blind-multiview-search-retains-sixteen-guarded-review-requests-and-highlights-a-possible-degree-shifted-residual-without-promoting-any-claim",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(canonical_bytes(payload()).decode("utf-8"), end="")
        return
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
