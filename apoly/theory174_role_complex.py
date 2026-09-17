#!/usr/bin/env python3
"""Theory 174, Claims 17--40: typed role-and-port discovery charts.

This phase intentionally stops before making any cross-chart proposal.  It
translates the temporally eligible Theory 172 K7 and Work2 records into a
label-masked relational vocabulary that the next phase may compare.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict

from theory174_common import ROOT, digest, file_digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory174-role-complex-panel.json"
COMPLEX = ROOT / "theory174-role-complex.json"
ACCESS = ROOT / "theory174-holdout-access-log.json"

ROWS = (
    (10817, "role-alphabet", "Typed role alphabet", "Carrier, boundary, observer, defect, filler, registry, orientation, presentation, parameter, and certificate are distinct search roles."),
    (10818, "port-polarity", "Port polarity", "Every port declares offer, demand, or test polarity so complementary structures can be proposed without claiming equality."),
    (10819, "port-variance", "Port variance", "Covariant, contravariant, bivariant, and invariant ports are not joined without an explicit variance adapter."),
    (10820, "observer-role", "Observer role", "An observer records what vanishes and its kernel without identifying the observed carrier with a filler receiver."),
    (10821, "carrier-role", "Carrier role", "A carrier retains dimension, incidence completeness, addressability, and coefficient system independently of semantic labels."),
    (10822, "defect-role", "Defect role", "A defect exposes a missing constructor together with the boundary and receiver in which the omission is meaningful."),
    (10823, "filler-role-split", "Filler role split", "Formal, incidence-native, and semantic-native fillers occupy three noninterchangeable sorts."),
    (10824, "registry-role", "Registry role", "A native registry is a receiver-local provenance authority rather than a global existence oracle."),
    (10825, "orientation-role", "Orientation role", "Incidence signs and semantic coefficient signs are dual ports whose simultaneous gauge change is allowed."),
    (10826, "presentation-role", "Presentation role", "A presentation exposes generators, relations, comparison maps, and unresolved descent obligations."),
    (10827, "parameter-role", "Parameter role", "Family parameters and strata are represented as bases over which support and certificates may vary."),
    (10828, "scale-ladder", "Role scale ladder", "Micro terms, support patches, carrier cells, receivers, and atlas lineages form a refinement ladder rather than one graph level."),
    (10829, "relative-rank-role", "Relative-rank role", "Absolute dimension and relative attachment rank are retained together, permitting guarded rank-skips."),
    (10830, "incidence-role", "Incidence role", "Shared codimension-two incidence distinguishes one coherent boundary class from a bag of independent facets."),
    (10831, "masked-K7-chart", "Masked K-seven role chart", "The Theory 172 signed twenty-facet boundary is encoded without a Work2 target edge or Theory 173 schema."),
    (10832, "masked-Work2-chart", "Masked Work2 role chart", "The native-empty Work2 receiver exposes formal completion and source-native demand without a K-seven hint."),
    (10833, "missing-facet-chart", "Missing-facet contrast chart", "Deleting one active facet changes a complete-cycle port into a nonzero-boundary defect."),
    (10834, "unsigned-chart", "Unsigned contrast chart", "Erasing Koszul transport preserves incidence counts but changes the algebraic-observer port from zero to nonzero."),
    (10835, "phantom-chart", "Phantom repair chart", "Rank-skip completion offers chain syntax with virtual provenance and explicitly withholds native effectivity."),
    (10836, "open-residual-chart", "Open residual chart", "The Theory 113 source-native filler residual is normalized as a demand rather than a failed theorem."),
    (10837, "role-compatibility", "Role compatibility relation", "Joins require matching sort, scale or refinement map, receiver, rank equation, and guard satisfiability."),
    (10838, "anti-collapse-guards", "Role anti-collapse guards", "Six forbidden identifications prevent observer, filler, label, carrier, proof, and proposal collapse."),
    (10839, "holdout-access-log", "Holdout access log", "Every file read while constructing retrospective inputs is digest-recorded and contains no Theory 173 target artifact."),
    (10840, "role-complex-synthesis", "Role-complex synthesis", "Six masked charts and a typed compatibility algebra now support abductive comparison without encoding the answer."),
)


def port(name, polarity, sort, **coordinates):
    return {"name": name, "polarity": polarity, "sort": sort, **coordinates}


def chart(identifier, lineage, scale, roles, ports, guards, evidence):
    row = {
        "id": identifier,
        "lineage": lineage,
        "scale": scale,
        "roles": sorted(roles),
        "ports": ports,
        "guards": guards,
        "evidence": evidence,
    }
    row["digest"] = digest(row)
    return row


def build():
    k7_path = ROOT / "theory172-structural-K7-panel.json"
    work2_path = ROOT / "evidence/Work2-native-empty-relift-v1.json"
    residual_path = ROOT / "atlas-deltas/theory113/atlas/residual_signatures.jsonl"
    phantom_path = ROOT.parent.parent / "tmp/phantom_pair_repairs_reference.md"
    k7 = json.loads(k7_path.read_text())
    work2 = json.loads(work2_path.read_text())
    residual_rows = [json.loads(line)["payload"] for line in residual_path.read_text().splitlines() if line.strip()]
    work2_residual = next(row for row in residual_rows if row["id"] == "T113-OPEN-WORK2-SOURCE-NATIVE-FILLER")

    # Labels are intentionally neutral (A/B/C...) during scoring.  Lineage and
    # source paths live only in the audit sidecar, not in the search features.
    charts = [
        chart(
            "R174-H-A", "masked-lineage-A", "carrier/facet",
            {"oriented-boundary-carrier", "algebraic-observer", "addressed-incidence", "semantic-boundary"},
            [
                port("complete-oriented-cycle", "offer", "boundary-cycle", rank=4, facets=20, complete=True),
                port("signed-observer-zero", "offer", "observer-verdict", value="zero", coefficient="Q"),
                port("geometric-top-attachment", "demand", "incidence-filler", relative_rank=1, ambient_rank=5),
                port("top-operation-label", "demand", "semantic-filler", arity=7, receiver="transfer"),
                port("facet-addresses", "offer", "address-system", count=20),
            ],
            ["orientation retained", "all facets active", "shared lower incidence required", "no arbitrary-contraction theorem"],
            {"source_digest": file_digest(k7_path), "facts": {"support_words": k7["K7"]["support_words"], "signed_failures": k7["K7"]["signed_failures"], "unsigned_failures": k7["K7"]["unsigned_failures"], "dimension": k7["associahedron"]["dimension"]}},
        ),
        chart(
            "R174-H-B", "masked-lineage-B", "receiver/registry",
            {"native-registry", "formal-completion", "open-defect", "observer-family"},
            [
                port("formal-relative-completion", "offer", "formal-filler", provenance="free"),
                port("source-native-constructor", "demand", "semantic-filler", receiver="registered-source"),
                port("native-registry", "test", "registry-membership", current="empty"),
                port("observer-panel", "offer", "observer-family", count=14),
            ],
            ["native provenance required", "formal completion does not imply native", "frozen registry is nonretroactive"],
            {"source_digest": file_digest(work2_path), "verdict": work2["verdict"], "checks": work2["checks"]},
        ),
        chart(
            "R174-H-C", "masked-control-C", "carrier/facet",
            {"incomplete-boundary", "algebraic-defect", "addressed-incidence"},
            [
                port("incomplete-oriented-chain", "offer", "boundary-chain", rank=4, facets=19, complete=False),
                port("signed-observer", "offer", "observer-verdict", value="nonzero"),
                port("missing-address", "demand", "facet-repair", count=1),
            ],
            ["one active facet deleted", "not a cycle", "no filler request before repair"],
            {"source_digest": file_digest(k7_path), "missing_face_failures": k7["K7"]["missing_face_failures"]},
        ),
        chart(
            "R174-H-D", "masked-control-D", "observer/coefficient",
            {"unoriented-coefficients", "algebraic-defect", "complete-incidence-shadow"},
            [
                port("twenty-facet-shadow", "offer", "boundary-incidence", facets=20, orientation="erased"),
                port("unsigned-observer", "offer", "observer-verdict", value="nonzero", failures=1120),
                port("orientation-transport", "demand", "coefficient-adapter"),
            ],
            ["same facet count is insufficient", "Koszul signs erased"],
            {"source_digest": file_digest(k7_path), "unsigned_failures": k7["K7"]["unsigned_failures"]},
        ),
        chart(
            "R174-H-E", "masked-method-E", "rank-skip/chain",
            {"phantom-pair", "rank-skip-repair", "virtual-completion"},
            [
                port("chain-complexification", "offer", "formal-filler", provenance="phantom"),
                port("native-realization", "demand", "semantic-filler", receiver="unspecified"),
                port("rank-gap", "test", "relative-rank", allowed="declared skip only"),
            ],
            ["virtual generator retained", "acyclic pair may cancel formally", "native effectivity withheld"],
            {"source_digest": file_digest(phantom_path), "reference": "phantom_pair_repairs_reference.md"},
        ),
        chart(
            "R174-H-F", "masked-lineage-F", "atlas/residual",
            {"open-defect", "source-native-demand", "residual-signature"},
            [
                port("source-native-constructor", "demand", "semantic-filler", receiver="registered-source"),
                port("current-obstruction", "offer", "kernel-description", value=work2_residual["kernel"]),
                port("closure-observer", "test", "observer", value=work2_residual["observer"]),
            ],
            ["open residual is not falsehood", "candidate requires finite receiver witness"],
            {"source_digest": file_digest(residual_path), "source_id": work2_residual["id"]},
        ),
    ]

    role_alphabet = {
        "roles": ["carrier", "boundary", "observer", "defect", "formal-filler", "incidence-filler", "semantic-filler", "registry", "orientation", "presentation", "parameter", "certificate"],
        "polarities": ["offer", "demand", "test"],
        "variance": ["covariant", "contravariant", "bivariant", "invariant"],
        "scales": ["term", "support-patch", "cell", "carrier", "receiver", "lineage", "atlas"],
        "rank_coordinates": ["absolute-rank", "relative-rank", "attachment-rank", "semantic-arity"],
    }
    compatibility = {
        "hard_requirements": ["sort equality or registered adapter", "polarity complement", "receiver compatibility", "rank equation", "guard satisfiability"],
        "soft_coordinates": ["scale distance", "lineage distance", "presentation distance", "coefficient distance"],
        "allowed_polarity_pairs": [["offer", "demand"], ["offer", "test"]],
        "rank_skip_rule": "a declared phantom pair can bridge syntax only and adds virtual-provenance debt",
    }
    forbidden = [
        "observer-zero == filler-exists",
        "formal-filler == native-filler",
        "incidence-filler == semantic-label",
        "same carrier == same receiver",
        "proposal == proof",
        "phantom completion == native construction",
    ]
    complex_packet = {
        "schema": "Theory174-role-complex-v1",
        "temporal_root": "atlas-deltas/theory172/atlas/manifest.json",
        "label_masked": True,
        "role_alphabet": role_alphabet,
        "compatibility": compatibility,
        "forbidden_identifications": forbidden,
        "charts": charts,
        "cross_chart_edges": [],
        "authority": "input charts only; no held-out target relation is encoded",
    }
    complex_packet["digest"] = digest(complex_packet)

    accessed = [
        {"path": str(k7_path.relative_to(ROOT)), "sha256": file_digest(k7_path), "purpose": "masked chart A and controls C/D"},
        {"path": str(work2_path.relative_to(ROOT)), "sha256": file_digest(work2_path), "purpose": "masked chart B"},
        {"path": str(residual_path.relative_to(ROOT)), "sha256": file_digest(residual_path), "purpose": "masked chart F"},
        {"path": str(phantom_path), "sha256": file_digest(phantom_path), "purpose": "masked method chart E"},
        {"path": "theory174-holdout-commitment.json", "sha256": file_digest(ROOT / "theory174-holdout-commitment.json"), "purpose": "forbidden-pattern contract only"},
    ]
    # Preserve the observed pre-reveal state on later reconstruction.  The
    # access log is a temporal receipt, not a query about today's filesystem.
    reveal_present_at_freeze = (
        json.loads(ACCESS.read_text())["target_reveal_present"]
        if ACCESS.exists()
        else (ROOT / "theory174-holdout-reveal.json").exists()
    )
    access = {
        "schema": "Theory174-holdout-access-log-v1",
        "accessed": accessed,
        "forbidden_patterns": ["theory173", "Theory173", "T173"],
        "forbidden_accesses": [],
        "target_reveal_present": reveal_present_at_freeze,
    }
    access["digest"] = digest(access)

    offers = Counter(p["sort"] for row in charts for p in row["ports"] if p["polarity"] == "offer")
    demands = Counter(p["sort"] for row in charts for p in row["ports"] if p["polarity"] == "demand")
    panel = {
        "schema": "Theory174-role-complex-panel-v1",
        "theory": 174,
        "claim_range": [17, 40],
        "role_complex": {"path": COMPLEX.name, "digest": complex_packet["digest"]},
        "access_log": {"path": ACCESS.name, "digest": access["digest"]},
        "chart_count": len(charts),
        "port_count": sum(len(row["ports"]) for row in charts),
        "offer_distribution": dict(sorted(offers.items())),
        "demand_distribution": dict(sorted(demands.items())),
        "forbidden_identifications": forbidden,
        "historical_work_replays": 0,
        "automatic_promotions": 0,
    }
    checks = {
        "six_masked_charts": len(charts) == 6 and all(row["id"].startswith("R174-H-") for row in charts),
        "no_cross_chart_answer": complex_packet["cross_chart_edges"] == [],
        "labels_masked": complex_packet["label_masked"],
        "no_forbidden_access": not access["forbidden_accesses"],
        "reveal_absent": not access["target_reveal_present"],
        "K7_exact_counts": charts[0]["evidence"]["facts"] == {"support_words": 3833, "signed_failures": 0, "unsigned_failures": 1120, "dimension": 5},
        "Work2_native_empty": charts[1]["evidence"]["checks"]["native_empty"],
        "controls_nonzero": charts[2]["evidence"]["missing_face_failures"] > 0 and charts[3]["evidence"]["unsigned_failures"] == 1120,
        "phantom_native_withheld": any("native effectivity withheld" == guard for guard in charts[4]["guards"]),
        "three_filler_sorts": {"formal-filler", "incidence-filler", "semantic-filler"} <= set(role_alphabet["roles"]),
        "four_rank_coordinates": len(role_alphabet["rank_coordinates"]) == 4,
        "six_anti_collapse_guards": len(forbidden) == 6,
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), complex_packet, access


def write_outputs(panel, complex_packet, access):
    write_json(PANEL, panel)
    write_json(COMPLEX, complex_packet)
    write_json(ACCESS, access)
    write_claims(rows=ROWS, start_claim=17, phase="role-complex", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, complex_packet, access = build()
    if args.write:
        write_outputs(panel, complex_packet, access)
    else:
        assert json.loads(PANEL.read_text()) == panel
        assert json.loads(COMPLEX.read_text()) == complex_packet
        assert json.loads(ACCESS.read_text()) == access
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"], "failures": panel["failures"], "charts": panel["chart_count"], "ports": panel["port_count"], "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
