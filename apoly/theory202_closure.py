#!/usr/bin/env python3
"""Theory 202, Claims 441--480: independent reconstruction and closure."""
from __future__ import annotations

import argparse
import json
import re
import subprocess

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory202_common import (
    ROOT, finalize_panel, load, seal, topic_rows, valid_digest, write_claims, write_json,
)
from theory202_math import (
    Q, annular_tl_packet, coxeter_a2_dl_packet, cyclic_cover_theorem_packet,
    cyclotomic_zero_packet, laurent_l2_packet, rank_one_soergel_packet,
    relation_mapping_cone_packet, resultant_factorization_packet, tame_gauss_packet,
    tlj_level_one_packet, trace_completion_separation_packet,
    two_color_pointed_tube_packet, weil_satake_family, z2_tube_packet,
)


PANEL = ROOT / "theory202-actual-closure-panel.json"
CLOSURE_TOPICS = (
    ("independent-reconstruction", "Theory202 independent reconstruction", "Every exact phase reconstructs without invoking its generating panel.", "Publication and commit ordering are checked separately."),
    ("closure-governance", "Governance closure", "Contract, phases, authority, axes, hostiles, residuals, and acceptance counts reconstruct.", "No historical work is replayed."),
    ("closure-laurent", "Laurent/cover closure", "Mahler, resultants, finite-cover convergence, factorization, and torsion clients reconstruct.", "The unit-root guard persists."),
    ("closure-cyclotomic", "Cyclotomic closure", "Zero modes, reduced determinants, and NS exponents reconstruct independently.", "Kernel and determinant coordinates remain separate."),
    ("closure-annular-tube", "Annular/tube closure", "Cyclic TL relations, Gram completion, pointed tube trace, and two-color controls reconstruct.", "Generic standard invariants remain open."),
    ("closure-k7", "K7 cone closure", "Relation counts, cycle ranks, and mapping-cone homology 120/266 reconstruct.", "No facet lift is silently added."),
    ("closure-weil", "Weil-Satake closure", "Unramified actions, Satake characters, Euler polynomials, and Gauss phases reconstruct.", "Ramified packet claims remain absent."),
    ("closure-a2", "A2/affine closure", "Coxeter point towers, brute rank controls, trace packets, and Soergel data reconstruct.", "The affine sheaf face remains open."),
    ("closure-search", "Search closure", "Coordinates, morphisms, queries, candidates, and benchmark halos reconstruct with zero promotion.", "Search is proposal infrastructure only."),
    ("closure-publication", "Publication and commit closure", "Grammar, atlas, proof receipts, source scope, negative evidence, and ordering close append-only.", "The final commit receipt is generated after Work 19360."),
)
ROWS = tuple(topic_rows(19321, CLOSURE_TOPICS))
PANELS = (
    "theory202-governance-panel.json","theory202-laurent-l2-panel.json",
    "theory202-cyclic-cover-panel.json","theory202-cyclotomic-panel.json",
    "theory202-annular-tl-panel.json","theory202-tube-fuss-panel.json",
    "theory202-k7-tube-panel.json","theory202-weil-satake-panel.json",
    "theory202-a2-affine-panel.json","theory202-integration-panel.json",
    "theory202-publication-panel.json",
)
SCRIPTS = (
    "apoly/theory202_common.py","apoly/theory202_math.py","apoly/theory202_campaign.py",
    "apoly/theory202_publication.py","apoly/theory202_closure.py","apoly/test_theory202.py",
)


def governance_reconstruction():
    names = ("theory202-campaign-contract.json","theory202-phase-plan.json",
             "theory202-authority-boundary.json","theory202-source-ledger.json",
             "theory202-hard-axis-contract.json","theory202-completion-types.json",
             "theory202-hostile-controls.json","theory202-successor-residuals.json",
             "theory202-acceptance-tests.json","theory202-theorem-matrix.json")
    rows = [load(name) for name in names]
    contract, plan, authority, sources, axes, kinds, hostiles, residuals, acceptance, matrix = rows
    checks = {
        "digests": all(valid_digest(row) for row in rows),
        "range": contract["work_range"] == [18881,19360] and contract["claim_count"] == 480,
        "phases": len(plan["phases"]) == 12,
        "authority": len(authority["levels"]) == 5,
        "sources": len(sources["primary"]) == 3,
        "axes": len(axes["axes"]) == 19,
        "types": len(kinds["types"]) == 3,
        "hostiles": len(hostiles["controls"]) == 32,
        "residuals": len(residuals["open"]) == 12,
        "acceptance": len(acceptance["tests"]) == 48,
        "matrix": len(matrix["rows"]) == 7,
        "zero": contract["historical_work_replays"] == 0 and not contract["automatic_promotion"],
    }
    return seal({"schema":"Theory202-closure-governance-v1","checks":checks})


def laurent_reconstruction():
    linear = laurent_l2_packet("linear-two", tuple(range(2,25)))
    golden = laurent_l2_packet("golden-reciprocal", tuple(range(2,25)))
    mixed = laurent_l2_packet("mixed-unit", tuple(range(2,25)))
    covers = cyclic_cover_theorem_packet()
    factor = resultant_factorization_packet()
    checks = {
        "linear": linear["fk_determinant"] == 2 and linear["all_resultants"],
        "golden": golden["l2_acyclic"] and golden["all_resultants"],
        "mixed": not mixed["l2_acyclic"] and mixed["fk_determinant"] == 2,
        "ordinary_zero": all(row["determinant"] == 0 for row in mixed["cover_rows"]),
        "cover_errors": all(value < 1e-10 for value in covers["terminal_errors"].values()),
        "factor": factor["all_multiplicative"],
        "stored": load("theory202-laurent-linear-two.json")["fk_determinant"] == 2,
        "fold": load("theory202-cyclic-fold-tower.json")["genuine_covers"],
    }
    return seal({"schema":"Theory202-closure-laurent-v1","checks":checks,
                 "linear":linear,"golden":golden,"mixed":mixed})


def cyclotomic_reconstruction():
    zeros = cyclotomic_zero_packet()
    checks = {
        "four": len(zeros["powers"]) == 4,
        "alphas": [row["novikov_shubin_convention"] for row in zeros["powers"]] == [Q(1),Q(1,2),Q(1,3),Q(1,4)],
        "kernels": all(item["kernel_dimension"] == 1 for row in zeros["powers"] for item in row["finite_rows"]),
        "pseudo": all(item["pseudo_determinant_d"] == item["N"]**row["power"] for row in zeros["powers"] for item in row["finite_rows"]),
        "density": all(row["finite_rows"][-1]["normalized_kernel"] < row["finite_rows"][0]["normalized_kernel"] for row in zeros["powers"]),
        "stored": len(load("theory202-cyclotomic-zero-modes.json")["powers"]) == 4,
        "strata": len(load("theory202-factorization-spectral-strata.json")["strata"]) == 4,
    }
    return seal({"schema":"Theory202-closure-cyclotomic-v1","checks":checks,"zeros":zeros})


def annular_tube_reconstruction():
    a4, a6, wall = annular_tl_packet(4,2), annular_tl_packet(6,2), annular_tl_packet(4,1)
    tlj, tube, two = tlj_level_one_packet(), z2_tube_packet(), two_color_pointed_tube_packet()
    checks = {
        "dims": (a4["dimension"],a6["dimension"]) == (2,5),
        "relations": all(a4["affine_TL_relations"].values()) and all(a6["affine_TL_relations"].values()),
        "gram": a4["generators_gram_self_adjoint"] and a6["gram_principal_minors_nonnegative"],
        "rotation": a6["rotation_order"] and a6["rotation_covariance"],
        "wall": wall["gram_radical_dimension"] == 1 and tlj["root_gram_rank"] == 1,
        "tube": len(tube["minimal_central_sectors"]) == 4 and sum(x["trace_mass"] for x in tube["laplacian_spectral_measure"]) == 1,
        "two": two["tube_dimension"] == 16 and sum(x["trace_mass"] for x in two["spectral_measure"]) == 1,
        "fuss_guard": two["guard"].startswith("tensor product is not"),
    }
    return seal({"schema":"Theory202-closure-annular-tube-v1","checks":checks,
                 "annular6":a6,"tube":tube,"two_color":two})


def k7_reconstruction():
    cone = relation_mapping_cone_packet()
    stored = load("theory202-k7-tl-mapping-cone.json")
    checks = {
        "edges": cone["edge_counts"] == {"K7":330,"TL6":476,"common":210},
        "cycles": cone["cycle_ranks"] == {"K7":199,"TL6":345,"common":79},
        "cone": cone["mapping_cone_homology"] == {"H2":120,"H1":266,"H0":0},
        "stored": stored["mapping_cone_homology"] == {"H0":0,"H1":266,"H2":120},
        "incidence": load("theory202-k7-incidence-import.json")["face_profile"] == [132,330,300,120,20,1],
        "request": len(load("theory202-k7-tube-adapter-request.json")["required"]) == 4,
    }
    return seal({"schema":"Theory202-closure-k7-v1","checks":checks,"cone":cone})


def weil_reconstruction():
    family, tame = weil_satake_family(), tame_gauss_packet()
    checks = {
        "four": len(family["clients"]) == 4,
        "action": family["all_actions"],
        "tempered": family["tempered_count"] == 3,
        "central": all(abs(row["central_character"]-1)<1e-10 for row in family["clients"]),
        "gauss": tame["max_norm_error"]<1e-10 and tame["max_quadratic_error"]<1e-10,
        "square": len(load("theory202-unramified-satake-weil-square.json")["corners"]) == 4,
        "open": len(load("theory202-weil-constructor-status.json")["open"]) == 5,
    }
    return seal({"schema":"Theory202-closure-weil-v1","checks":checks,
                 "family":family,"tame":tame})


def a2_reconstruction():
    q2, q3, soergel = coxeter_a2_dl_packet(2), coxeter_a2_dl_packet(3), rank_one_soergel_packet()
    checks = {
        "q2": all(row["agree"] for row in q2["tower"]) and q2["tower"][2]["points"] == 24,
        "q3": all(row["agree"] for row in q3["tower"]) and q3["tower"][2]["points"] == 432,
        "brute": q2["brute_rank_control"]["agree"] and q3["brute_rank_control"]["agree"],
        "betti": q2["ordinary_betti"] == [1,6,8] and q3["ordinary_betti"] == [1,12,27],
        "soergel": soergel["native_algebraic"] and soergel["graded_summands"] == [1,-1],
        "sheaf": len(load("theory202-affine-sheaf-status.json")["open"]) == 4,
    }
    return seal({"schema":"Theory202-closure-a2-v1","checks":checks,"q2":q2,"q3":q3})


def search_reconstruction():
    separation = trace_completion_separation_packet()
    coords, search, candidates = (load("theory202-coordinate-delta.json"),
                                   load("theory202-v3-search.json"),
                                   load("theory202-candidate-adjudication.json"))
    checks = {
        "no_go": separation["counterexamples"][0]["positive_total_trace"] == 2 and separation["counterexamples"][0]["supertrace"] == 0,
        "coords": coords["new_count"] == 16 and len(coords["records"]) == 16,
        "morphisms": len(load("theory202-coordinate-morphisms.json")["morphisms"]) == 12,
        "queries": len(search["queries"]) == 7,
        "external": search["promotion"] == "external-checker-only",
        "payloads": search["payloads_copied"] == 0,
        "candidates": len(candidates["candidates"]) == 24 and candidates["automatic_promotions"] == 0,
        "benchmark": len(load("theory202-benchmark-halo.json")["tracks"]) == 7,
    }
    return seal({"schema":"Theory202-closure-search-v1","checks":checks})


def publication_reconstruction():
    grammar = reconstruct_grammar("atlas-deltas/theory202/grammar-manifest.json")
    atlas = fast_materialize("atlas-deltas/theory202/atlas/manifest.json")
    gm, am = load("atlas-deltas/theory202/grammar-manifest.json"), load("atlas-deltas/theory202/atlas/manifest.json")
    checks = {
        "grammar_length": len(grammar) == gm["target_length"],
        "grammar_digest": digest_value(grammar) == gm["target_digest"],
        "atlas_digest": digest_value(atlas) == am["target_semantic_digest"],
        "works": sum(row.get("lineage") == "theory202-work" for row in atlas["nodes"]) == 480,
        "theory": any(row["id"] == "t202-theory" for row in atlas["nodes"]),
    }
    return seal({"schema":"Theory202-closure-publication-v1","checks":checks})


def proof_preflight():
    missing, invalid = [], []
    for work in range(18881, 19321):
        path = ROOT / f"work-{work}.md"
        if not path.exists():
            missing.append(path.name)
            continue
        match = re.search(r"\((evidence/[^)]+\.json)\)", path.read_text())
        if not match or not (ROOT / match.group(1)).exists():
            invalid.append(work)
            continue
        receipt = load(match.group(1))
        if receipt.get("work") != work or receipt.get("phase_failures") != 0:
            invalid.append(work)
    checks = {
        "published_440": not missing and not invalid,
        "closure_rows": len(ROWS) == 40 and [row[0] for row in ROWS] == list(range(19321,19361)),
        "panels_green": all(load(path)["failures"] == 0 for path in PANELS),
        "scripts": all((ROOT/path).exists() for path in SCRIPTS),
    }
    return seal({"schema":"Theory202-closure-proof-v1","checks":checks,
                 "missing":missing,"invalid":invalid})


def git_work_commits():
    lines = subprocess.run(["git","log","--format=%s"],cwd=ROOT,check=True,
                           capture_output=True,text=True).stdout.splitlines()
    values = []
    for line in lines:
        match = re.fullmatch(r"Work (\d+)", line)
        if match and 18881 <= int(match.group(1)) <= 19360:
            values.append(int(match.group(1)))
    return values


def order_snapshot(final=False):
    commits = git_work_commits()
    checks = ({"prefinal_479":sorted(commits)==list(range(18881,19360)),
               "unique":len(commits)==len(set(commits)),"final_reserved":19360 not in commits}
              if final else {"range_reserved":True,"final_reserved":19360 not in commits})
    return seal({"schema":"Theory202-closure-commit-order-v1",
                 "mode":"prefinal" if final else "generation","observed":sorted(commits),"checks":checks})


def worktree_snapshot():
    status = subprocess.run(["git","status","--short"],cwd=ROOT,check=True,
                            capture_output=True,text=True).stdout.splitlines()
    unrelated = [line for line in status if not any(token in line for token in
                 ("theory202","Theory202","work-18","work-19","atlas-deltas/theory202","apoly/test_theory202"))]
    return seal({"schema":"Theory202-closure-worktree-v1","status_entries":len(status),
                 "unrelated":unrelated,"checks":{"no_unrelated":not unrelated}})


def independent_reconstruction():
    packets = {"governance":governance_reconstruction(),"laurent":laurent_reconstruction(),
               "cyclotomic":cyclotomic_reconstruction(),"annular-tube":annular_tube_reconstruction(),
               "k7":k7_reconstruction(),"weil":weil_reconstruction(),"a2":a2_reconstruction(),
               "search":search_reconstruction(),"publication":publication_reconstruction(),
               "proof":proof_preflight()}
    checks = {name:all(value["checks"].values()) for name,value in packets.items()}
    return seal({"schema":"Theory202-independent-reconstruction-v1","packets":packets,
                 "checks":checks,"failures":sum(not value for value in checks.values())})


def build(write=False):
    independent = independent_reconstruction()
    outputs = {"theory202-independent-reconstruction.json":independent}
    for name, packet in independent["packets"].items():
        outputs[f"theory202-closure-{name}.json"] = packet
    outputs["theory202-closure-commit-order.json"] = order_snapshot(False)
    outputs["theory202-closure-worktree.json"] = worktree_snapshot()
    checks = {"independent_green":independent["failures"] == 0,
              "phase_panels_green":all(load(path)["failures"] == 0 for path in PANELS),
              "claims480":load("theory202-campaign-contract.json")["claim_count"] == 480,
              "publication_green":load("theory202-publication-panel.json")["failures"] == 0,
              "zero_replay":load("theory202-campaign-contract.json")["historical_work_replays"] == 0,
              "zero_auto":not load("theory202-campaign-contract.json")["automatic_promotion"]}
    actual = seal({"schema":"Theory202-actual-closure-v1","checks":checks,
                   "failures":sum(not value for value in checks.values()),
                   "independent_digest":independent["digest"],
                   "prefinal_commit_check":"deferred to Work 19360"})
    outputs["theory202-actual-closure.json"] = actual
    panel = finalize_panel({"schema":"Theory202-actual-closure-panel-v1",
                            "claim_range":[441,480],"work_range":[19321,19360],
                            "outputs":{name:value["digest"] for name,value in outputs.items()},
                            "historical_work_replays":0,"automatic_promotions":0}, checks)
    if write:
        for name, value in outputs.items():
            write_json(ROOT/name, value)
        write_json(PANEL, panel)
        write_claims(rows=ROWS, start_claim=441, phase="independent-closure",
                     panel_path=PANEL, panel=panel)
    return panel


def finalize_order():
    order = order_snapshot(True)
    checks = dict(load("theory202-actual-closure.json")["checks"])
    checks["prefinal_commit_order"] = all(order["checks"].values())
    actual = seal({"schema":"Theory202-actual-closure-v1","checks":checks,
                   "failures":sum(not value for value in checks.values()),
                   "independent_digest":load("theory202-independent-reconstruction.json")["digest"],
                   "prefinal_commit_check":order["digest"]})
    write_json(ROOT/"theory202-closure-commit-order.json", order)
    write_json(ROOT/"theory202-actual-closure.json", actual)
    return actual


def postcommit_validation():
    commits = git_work_commits()
    status = subprocess.run(["git","status","--short"],cwd=ROOT,check=True,
                            capture_output=True,text=True).stdout.splitlines()
    head = subprocess.run(["git","log","-1","--format=%s"],cwd=ROOT,check=True,
                          capture_output=True,text=True).stdout.strip()
    checks = {"count480":len(commits)==480,"unique480":len(set(commits))==480,
              "contiguous":sorted(commits)==list(range(18881,19361)),
              "head_is_19360":head=="Work 19360","worktree_clean_before_receipt":not status}
    result = seal({"schema":"Theory202-postcommit-validation-v1","work_range":[18881,19360],
                   "observed_count":len(commits),
                   "validation":"commit subjects enumerated after the complete per-Work sequence",
                   "checks":checks})
    write_json(ROOT/"theory202-postcommit-validation.json", result)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    parser.add_argument("--finalize-order",action="store_true")
    parser.add_argument("--postcommit-validation",action="store_true")
    args = parser.parse_args()
    if args.postcommit_validation:
        value = postcommit_validation()
    elif args.finalize_order:
        value = finalize_order()
    else:
        value = build(args.write)
    failures = value.get("failures",sum(not item for item in value.get("checks",{}).values()))
    print(json.dumps({"failures":failures,"checks":value["checks"]}, indent=2))
    raise SystemExit(bool(failures))


if __name__ == "__main__":
    main()
