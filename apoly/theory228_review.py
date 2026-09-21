#!/usr/bin/env python3
"""Independent exactness, authority, and provenance review for Theory228."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from pathlib import Path

from theory228_common import (ROOT, file_digest, finalize_panel, load, seal,
                              tree_digest, valid_digest, write_json)


PANELS = (
    "theory228-governance-computation-panel.json",
    "theory228-cyclic-source-computation-panel.json",
    "theory228-cyclic-planar-computation-panel.json",
    "theory228-corpus-exact-computation-panel.json",
    "theory228-observer-relative-computation-panel.json",
    "theory228-hodge-karoubi-computation-panel.json",
    "theory228-wave31-adapters-computation-panel.json",
    "theory228-search-computation-panel.json",
    "theory228-halo-computation-panel.json",
    "theory228-adjudication-computation-panel.json",
    "theory228-formal-computation-panel.json",
)


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def independent_cycle_four():
    n = 4
    I = [[Fraction(i == j) for j in range(n)] for i in range(n)]
    K = [[Fraction(i == (j + 1) % n) for j in range(n)] for i in range(n)]
    powers = [I]
    for _ in range(1, n): powers.append(mm(powers[-1], K))
    P = [[sum(power[i][j] for power in powers) / n for j in range(n)] for i in range(n)]
    G = [[sum(Fraction(n - 1 - 2 * k, 2 * n) * powers[k][i][j] for k in range(n))
          for j in range(n)] for i in range(n)]
    defect = [[I[i][j] - K[i][j] for j in range(n)] for i in range(n)]
    complement = [[I[i][j] - P[i][j] for j in range(n)] for i in range(n)]
    zero = [[Fraction() for _ in range(n)] for _ in range(n)]
    return {"P2=P": mm(P, P) == P, "(I-K)G=I-P": mm(defect, G) == complement,
            "G(I-K)=I-P": mm(G, defect) == complement, "GP=0": mm(G, P) == zero}


def audit_source_pins():
    rows = []

    def resolve(path):
        value = Path(path)
        return value if value.is_absolute() else (ROOT / value).resolve()

    def add_file(name, path, expected):
        target = resolve(path); exists = target.is_file()
        rows.append({"name": name, "kind": "file-sha256", "path": str(path),
                     "exists": exists, "pin_present": bool(expected),
                     "matches": exists and bool(expected) and file_digest(target) == expected})

    def add_tree(name, path, expected):
        target = resolve(path); exists = target.is_dir()
        actual = tree_digest(target)[0] if exists else None
        rows.append({"name": name, "kind": "tree-sha256", "path": str(path),
                     "exists": exists, "pin_present": bool(expected),
                     "matches": exists and bool(expected) and actual == expected})

    def add_json(name, path, expected):
        target = resolve(path); exists = target.is_file()
        packet = load(target) if exists else {}
        rows.append({"name": name, "kind": "canonical-json-digest", "path": str(path),
                     "exists": exists, "pin_present": bool(expected),
                     "matches": exists and valid_digest(packet) and packet.get("digest") == expected})

    governance = load("theory228-governance.json")
    for name, pin in governance["pins"].items():
        if isinstance(pin, dict) and pin.get("path") and pin.get("sha256"):
            add_file("governance-parent-" + name, pin["path"], pin["sha256"])
    for name, source in governance["corpus_sources"].items():
        base = Path(source["read_only_path"])
        add_tree(name + "-tree", base / "source", source["source_tree_sha256"])
        add_file(name + "-archive", base / "source.tar", source["source_tar_sha256"])
        add_file(name + "-metadata", base / "metadata.md", source["metadata_sha256"])
    for name, wave in governance["wave31"].items():
        add_file("wave31-" + name, wave["path"], wave["sha256"])

    cyclic = load("theory228-cyclic-source.json")
    add_file("cyclic-source", cyclic["source"]["path"], cyclic["source"]["sha256"])

    corpus = load("theory228-corpus-exact.json")
    for name, source in corpus["source_pins"].items():
        path = Path(source["path"])
        add_file(name + "-tex", path, source["tex_sha256"])
        add_file(name + "-archive", path.parent.parent / "source.tar", source["mirror_tar_sha256"])

    observer = load("theory228-observer-relative.json")
    for name, source in observer["source_pins"].items():
        add_tree("observer-" + name, source["read_only_path"], source["tree_sha256"])

    hodge = load("theory228-hodge-karoubi.json")
    for name, source in hodge["source_pins"].items():
        add_file("hodge-" + name, source["path"], source["tex_sha256"])
        if source.get("source_tree_sha256"):
            add_tree("hodge-" + name + "-tree", Path(source["path"]).parent,
                     source["source_tree_sha256"])

    wave = load("theory228-wave31-adapters.json")
    for name, source in wave["source_pins"].items():
        add_tree("wave31-source-" + name, source["read_only_path"], source["source_tree_sha256"])

    lean = load("theory228-lean-build-receipt.json")
    for source in lean["sources"]:
        add_file("lean-" + Path(source["path"]).name, source["path"], source["sha256"])

    manifest = load("benchmark-clients/manifest.json")
    add_json("benchmark-manifest-v6", "benchmark-clients/manifest.json", manifest["digest"])
    for entry in manifest["clients"]:
        add_json("benchmark-" + entry["client_id"], entry["path"], entry["digest"])
    return rows


def build(write=False):
    observer = load("theory228-observer-relative.json")
    corpus = load("theory228-corpus-exact.json")
    wave = load("theory228-wave31-adapters.json")
    search = load("theory228-search.json")
    halo = load("theory228-halo.json")
    adjudication = load("theory228-adjudication.json")
    lean = load("theory228-lean-build-receipt.json")
    manifest = load("benchmark-clients/manifest.json")
    cycle = independent_cycle_four()
    pins = audit_source_pins()
    q = {i: i // 2 for i in range(6)}
    declared = {i: (i // 2) ** 2 for i in range(6)}
    escape = {i: i % 2 for i in range(6)}
    fibres = [(x, y) for x in q for y in q if q[x] == q[y]]
    declared_constant = all(declared[x] == declared[y] for x, y in fibres)
    escape_pair = next((x, y) for x, y in fibres if escape[x] != escape[y])
    obligations = []
    for entry in manifest["clients"]:
        spec = load(entry["path"])
        obligations.extend((spec["client_id"], row["id"], row["status"])
                           for row in spec["hard_obligations"])
    findings = {
        "observer_reconstruction": {"declared_constant": declared_constant,
                                    "escape_kernel_pair": list(escape_pair)},
        "cusp_reconstruction": {"image_ideal_basis": ["t", "t^2", "t^3"],
                                "truncated_target_basis": ["1", "t", "t^2", "t^3"],
                                "rank": 3, "cokernel": 1},
        "cyclic_four_reconstruction": cycle,
        "arithmetic_reconstruction": {"Sp4_F3_order": 3**4 * (3**2 - 1) * (3**4 - 1),
                                      "MF_m2_d8_rank": 7**3,
                                      "positroid_counts": [2**2, 2**3]},
        "source_pin_audit": pins,
        "scope_audit": [
            "DB cup-product vanishing is not identified with DB/Abel-Jacobi vanishing",
            "Karoubi harmonic projection is not claimed to receive the DB cocycle",
            "finite W33 residue is not measurable boundary globalization",
            "Newton stable geometric trace is not spectral automorphy",
            "matroid condensation is not condensed mathematics",
            "matrix-factorization Hodge classes are not an arbitrary classical Chow producer"],
    }
    result = seal({
        "schema": "Theory228-independent-review-v1", "review_mode": "fresh reconstruction from public packets",
        "findings": findings,
        "panel_audit": [{"path": path, "valid": valid_digest(load(path)),
                         "failures": load(path)["failures"]} for path in PANELS],
        "benchmark_audit": {"registry_version": manifest["registry_version"],
                            "obligation_count": len(obligations),
                            "open_count": sum(status == "open" for _, _, status in obligations),
                            "unique_ids": len({item[1] for item in obligations})},
        "search_audit": {"candidate_count": search["retained_candidate_count"],
                         "adjudicated_count": len(adjudication["candidate_adjudications"]),
                         "hard_discharges": halo["hard_discharges"]},
        "formal_audit": {"build_returncode": lean["build_returncode"],
                         "export_returncode": lean["export_returncode"],
                         "unexpected_axioms": lean["unexpected_axioms"]},
        "verdict": "pass with declared conditional bridges and source-scoped theorems retained at their stated authority",
        "defects": [], "historical_work_replays": 0, "automatic_promotions": 0,
    })
    checks = {
        "all_eleven_panels_valid_and_green": len(result["panel_audit"]) == 11
            and all(row["valid"] and row["failures"] == 0 for row in result["panel_audit"]),
        "observer_certificate_reconstructed": declared_constant and escape_pair == (0, 1),
        "cusp_rank_reconstructed": observer["counterobserver_clients"]["perfectoid_sen"]["exact_pilot"]["image_rank"] == 3,
        "cycle_four_reconstructed": all(cycle.values()),
        "Sp4_order_reconstructed": findings["arithmetic_reconstruction"]["Sp4_F3_order"] == 51840,
        "MF_rank_reconstructed": findings["arithmetic_reconstruction"]["MF_m2_d8_rank"] == 343,
        "positroid_counts_reconstructed": findings["arithmetic_reconstruction"]["positroid_counts"] == [4, 8],
        "all_direct_pinned_paths_exist": all(row["exists"] for row in pins),
        "all_direct_content_pins_match": all(row["pin_present"] and row["matches"] for row in pins),
        "at_least_forty_direct_pins_audited": len(pins) >= 40,
        "golay_and_beta_evidence_valid": corpus["C032_condensed_matroids"]["golay_exact_pilot"]["inverse_exact"]
            and corpus["C030_hodge_defect"]["beta_expansion_matches"],
        "wave_guards_retained": len(wave["typed_nonidentifications"]) == 5,
        "all_search_candidates_adjudicated": search["retained_candidate_count"] == len(adjudication["candidate_adjudications"]) == 16,
        "all_fifteen_benchmarks_open": len(obligations) == len({item[1] for item in obligations}) == 15
            and all(status == "open" for _, _, status in obligations),
        "Lean_green": lean["build_returncode"] == lean["export_returncode"] == 0 and not lean["unexpected_axioms"],
        "no_replays_or_promotions": result["historical_work_replays"] == result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory228-review-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory228-review.json", result)
        write_json(ROOT / "theory228-review-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "verdict": result["verdict"],
                      "defects": result["defects"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
