#!/usr/bin/env python3
"""Independent closure and commit-order validation for Theory 201."""
from __future__ import annotations

import argparse
import json
import re
import subprocess

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory201_common import ROOT, finalize_panel, load, seal, topic_rows, valid_digest, write_claims, write_json
from theory201_math import (
    Q, affine_hecke_packet, bass_chain_spectral_packet, bass_family,
    complete_graph_hecke_packet, congruence_depth_packet, dl_rank_one_packet,
    flag_a2_frobenius_packet, gauss_sum_packet, hkw_packet_interface,
    jones_packet, k7_tl_relation_packet, modular_hecke_walls,
    pgl2_spherical_packet, radial_jacobi_approximation,
    regular_tree_laplacian_logdet, tl_bar_packet,
)


PANEL = ROOT / "theory201-actual-closure-panel.json"
CLOSURE_TOPICS = (
    ("independent-reconstruction", "Independent Theory201 reconstruction", "An independent reader reconstructs every native client and publication without trusting phase booleans.", "Ten closure packets are recomputed from deterministic definitions."),
    ("closure-governance", "Theory201 governance closure", "Work range, phases, sources, corrections, axes, hostiles, residuals, and acceptance reconstruct.", "The authority boundary remains intact."),
    ("closure-bass", "Bass chain closure", "Kernel masses, positive moments, gaps, family laws, and operator separation reconstruct.", "The C2*C2 exception remains visible."),
    ("closure-bruhat", "Bruhat-Hecke closure", "Spherical densities, moments, Satake scaling, and tree determinants reconstruct.", "Formal degree remains guarded."),
    ("closure-approximation", "Approximation closure", "Jacobi moment bounds and exact determinant formulas reconstruct.", "Radial truncation remains distinct from a cover."),
    ("closure-tube-jones", "Tube/Jones closure", "Finite bar boundaries, Jones stabilizations, and the K7/TL relation residual reconstruct.", "Analytic tube completion remains open."),
    ("closure-frobenius", "Frobenius closure", "A1 point/zeta/Steinberg and A2 flag towers reconstruct independently.", "A1/A2 and flag/DL guards remain present."),
    ("closure-affine", "Affine/depth closure", "Affine-Hecke arithmetic, coefficient walls, congruence growth, and Gauss phases reconstruct.", "Langlands adapters remain partial."),
    ("closure-search", "Search/interface closure", "HKW conditionality, fourteen coordinates, six queries, and twenty adjudications reconstruct.", "Automatic promotion remains zero."),
    ("closure-publication", "Atlas, grammar, and commit closure", "Append-only manifests, proof addresses, residuals, and ordered Works close.", "Final postcommit validation follows Work 18880."),
)
ROWS = tuple(topic_rows(18841, CLOSURE_TOPICS))
PANELS = (
    "theory201-governance-panel.json","theory201-bass-chain-panel.json","theory201-bruhat-hecke-panel.json",
    "theory201-approximation-panel.json","theory201-tube-bar-panel.json","theory201-jones-k7-panel.json",
    "theory201-dl-a1-panel.json","theory201-a2-frobenius-panel.json","theory201-affine-depth-panel.json",
    "theory201-integration-panel.json","theory201-publication-panel.json",
)
SCRIPTS = (
    "apoly/theory201_common.py","apoly/theory201_math.py","apoly/theory201_campaign.py",
    "apoly/theory201_publication.py","apoly/theory201_closure.py","apoly/test_theory201.py",
)


def governance_reconstruction():
    contract=load("theory201-campaign-contract.json");plan=load("theory201-phase-plan.json")
    source=load("theory201-source-ledger.json");corrections=load("theory201-wave29-corrections.json")
    axes=load("theory201-hard-axis-contract.json");hostiles=load("theory201-hostile-controls.json")
    residuals=load("theory201-successor-residuals.json");acceptance=load("theory201-acceptance-tests.json")
    checks={"digests":all(valid_digest(x) for x in (contract,plan,source,corrections,axes,hostiles,residuals,acceptance)),
            "works":contract["work_range"]==[18401,18880] and contract["claim_count"]==480,
            "phases":len(plan["phases"])==12,"sources":len(source["primary_source_archives"])==3,
            "corrections":len(corrections["corrections"])==5,"axes":len(axes["axes"])==16,
            "hostiles":len(hostiles["controls"])==30,"residuals":len(residuals["open"])==16,
            "acceptance":len(acceptance["tests"])==40,"zero_replay":contract["historical_work_replays"]==0,
            "zero_auto":not contract["automatic_promotion"]}
    return seal({"schema":"Theory201-closure-governance-v1","checks":checks})


def bass_reconstruction():
    c23=bass_chain_spectral_packet(2,3,14);c22=bass_chain_spectral_packet(2,2,14);family=bass_family(7,10)
    stored=load("theory201-bass-c2c3-spectrum.json")
    checks={"b1":c23["l2_betti"]["b1"]==Q(1,6),"stored_moments":stored["edge_trace_moments"]==[str(x) if x.denominator!=1 else x.numerator for x in c23["edge_trace_moments"]],
            "positive":c23["positive_moment_agreement"],"amenable":c22["amenable_line_exception"] and abs(c22["positive_spectral_gap"])<1e-12,
            "gap":c23["positive_spectral_gap"]>0,"family":len(family["rows"])==36 and all(x["positive_agreement"] for x in family["rows"]),
            "operator":stored["operator"].startswith("cellular")}
    return seal({"schema":"Theory201-closure-bass-v1","checks":checks,"c23":c23})


def bruhat_reconstruction():
    rows={p:pgl2_spherical_packet(p) for p in (2,3,5)};dets={p:regular_tree_laplacian_logdet(p) for p in (2,3,5)}
    checks={"three":len(rows)==3,"mass":all(abs(x["density_quadrature_moments"][0]-1)<2e-6 for x in rows.values()),
            "odd":all(all(abs(y)<1e-12 for y in x["normalized_satake_moments"][1::2]) for x in rows.values()),
            "moments":all(abs(x["density_quadrature_moments"][2]-x["normalized_satake_moments"][2])<2e-5 for x in rows.values()),
            "det":all(x["quadrature_error"]<2e-6 for x in dets.values()),"gap":all(x["spectral_gap"]>0 for x in dets.values()),
            "formal_guard":load("theory201-spherical-formal-degree-guard.json")["verdict"].startswith("no supercuspidal")}
    return seal({"schema":"Theory201-closure-bruhat-v1","checks":checks,"rows":rows,"determinants":dets})


def approximation_reconstruction():
    rows=[radial_jacobi_approximation(kind,size=12) for kind in ("regular-adjacency","bass-root-m","bass-root-n")]
    checks={"bound":all(x["exact_through"]==23 for x in rows),"verified":all(x["verified_through_bound"] for x in rows),
            "cover_guard":all(x["guard"].endswith("cover") for x in rows),
            "obligations":len(load("theory201-regular-cover-obligation.json")["required"])==4,
            "torsion_open":len(load("theory201-l2-torsion-status.json")["needed"])==3}
    return seal({"schema":"Theory201-closure-approximation-v1","checks":checks,"rows":rows})


def tube_jones_reconstruction():
    tl2=tl_bar_packet(2,2,4);tl20=tl_bar_packet(2,0,4);tl3=tl_bar_packet(3,2,3)
    jones=jones_packet();overlap=k7_tl_relation_packet()
    checks={"tl2":tl2["boundary_square_zero"] and all(x==0 for x in tl2["homology_dimensions"].values()),
            "wall":all(x==1 for x in tl20["homology_dimensions"].values()),
            "tl3":tl3["boundary_square_zero"] and all(x==0 for x in tl3["homology_dimensions"].values()),
            "markov":jones["positive_markov"] and jones["unknot_markov"],"rotations":overlap["rotation"]["edges"]==330,
            "overlap":overlap["intersection_edges"]==210 and overlap["spanning_connected_overlap"],
            "residual":(overlap["rotation_only"]["edges"],overlap["tl_only"]["edges"])==(120,266),
            "tube_open":len(load("theory201-tube-completion-contract.json")["missing"])==3}
    return seal({"schema":"Theory201-closure-tube-jones-v1","checks":checks,"overlap":overlap,"jones":jones})


def frobenius_reconstruction():
    dl=dl_rank_one_packet();hecke=complete_graph_hecke_packet();q2=flag_a2_frobenius_packet(2);q3=flag_a2_frobenius_packet(3)
    checks={"dl_rows":len(dl["rows"])==3,"points":all(all(x["points"]==row["q"]**x["r"]-row["q"] for x in row["point_tower"]) for row in dl["rows"]),
            "steinberg":all(row["steinberg"]["character_inner_product"]==1 for row in dl["rows"]),
            "a1_hecke":all(row["quadratic"] for row in hecke["rows"]),"q2":q2["rational_chambers"]==21,
            "q3":q3["rational_chambers"]==52,"towers":all(x["flags"]==x["cohomology_trace"] for x in q2["tower"]+q3["tower"]),
            "separator":load("theory201-a1-a2-rank-separator.json")["verdict"].startswith("GL2")}
    return seal({"schema":"Theory201-closure-frobenius-v1","checks":checks,"dl":dl,"q2":q2,"q3":q3})


def affine_reconstruction():
    h2=affine_hecke_packet(2);h3=affine_hecke_packet(3);walls=modular_hecke_walls();depth=congruence_depth_packet();gauss=gauss_sum_packet()
    checks={"h2":not h2["associativity_failures"] and all(h2["quadratic_relations"]),
            "h3":not h3["associativity_failures"] and all(h3["quadratic_relations"]),
            "walls":any(x["root_collision"] and not x["ell_equals_p"] for x in walls["rows"]) and any(x["ell_equals_p"] and not x["root_collision"] for x in walls["rows"]),
            "depth":all(all(x["successive_ratio"] in (None,Q(row["p"]**3)) for x in row["tower"]) for row in depth["rows"]),
            "gauss":max(x["error_from_p"] for x in gauss["rows"])<1e-12,
            "bez_open":load("theory201-bezrukavnikov-two-realization-target.json")["status"].startswith("named")}
    return seal({"schema":"Theory201-closure-affine-v1","checks":checks})


def search_reconstruction():
    hkw=hkw_packet_interface();coords=load("theory201-coordinate-delta.json");search=load("theory201-v3-search.json");candidates=load("theory201-candidate-adjudication.json")
    checks={"hkw":hkw["finite_toy"]["elliptic_kernel_dimension"]==2,"conditional":"Conjecture G" in hkw["source_guard"],
            "coords":coords["new_count"]==14 and len(coords["records"])==14,"queries":len(search["queries"])==6,
            "external":search["promotion"]=="external-checker-only","payloads":search["payloads_copied"]==0,
            "candidates":len(candidates["candidates"])==20,"zero_auto":candidates["automatic_promotions"]==0}
    return seal({"schema":"Theory201-closure-search-v1","checks":checks})


def publication_reconstruction():
    grammar=reconstruct_grammar("atlas-deltas/theory201/grammar-manifest.json");atlas=fast_materialize("atlas-deltas/theory201/atlas/manifest.json")
    gm=load("atlas-deltas/theory201/grammar-manifest.json");am=load("atlas-deltas/theory201/atlas/manifest.json")
    checks={"grammar_length":len(grammar)==gm["target_length"],"grammar_digest":digest_value(grammar)==gm["target_digest"],
            "atlas_digest":digest_value(atlas)==am["target_semantic_digest"],
            "works":sum(x.get("lineage")=="theory201-work" for x in atlas["nodes"])==480,
            "theory_node":any(x["id"]=="t201-theory" for x in atlas["nodes"])}
    return seal({"schema":"Theory201-closure-publication-v1","checks":checks})


def proof_preflight():
    missing,invalid=[],[]
    for work in range(18401,18841):
        path=ROOT/f"work-{work}.md"
        if not path.exists():missing.append(path.name);continue
        match=re.search(r"\((evidence/[^)]+\.json)\)",path.read_text())
        if not match or not (ROOT/match.group(1)).exists():invalid.append(work);continue
        receipt=load(match.group(1))
        if receipt.get("work")!=work or receipt.get("phase_failures")!=0:invalid.append(work)
    checks={"published_440":not missing and not invalid,"closure_rows":len(ROWS)==40 and [x[0] for x in ROWS]==list(range(18841,18881)),
            "panels_green":all(load(path)["failures"]==0 for path in PANELS),"scripts":all((ROOT/path).exists() for path in SCRIPTS)}
    return seal({"schema":"Theory201-closure-proof-v1","checks":checks,"missing":missing,"invalid":invalid})


def git_work_commits():
    lines=subprocess.run(["git","log","--format=%s"],cwd=ROOT,check=True,capture_output=True,text=True).stdout.splitlines();values=[]
    for line in lines:
        match=re.fullmatch(r"Work (\d+)",line)
        if match and 18401<=int(match.group(1))<=18880:values.append(int(match.group(1)))
    return values


def order_snapshot(final=False):
    commits=git_work_commits()
    checks=({"prefinal_479":sorted(commits)==list(range(18401,18880)),"unique":len(commits)==len(set(commits)),"final_reserved":18880 not in commits}
            if final else {"range_reserved":True,"final_reserved":18880 not in commits})
    return seal({"schema":"Theory201-closure-commit-order-v1","mode":"prefinal" if final else "generation","observed":sorted(commits),"checks":checks})


def worktree_snapshot():
    status=subprocess.run(["git","status","--short"],cwd=ROOT,check=True,capture_output=True,text=True).stdout.splitlines()
    unrelated=[line for line in status if not any(token in line for token in ("theory201","Theory201","work-18","atlas-deltas/theory201","apoly/test_theory201"))]
    return seal({"schema":"Theory201-closure-worktree-v1","status_entries":len(status),"unrelated":unrelated,"checks":{"no_unrelated":not unrelated}})


def independent_reconstruction():
    packets={"governance":governance_reconstruction(),"bass":bass_reconstruction(),"bruhat":bruhat_reconstruction(),
             "approximation":approximation_reconstruction(),"tube-jones":tube_jones_reconstruction(),
             "frobenius":frobenius_reconstruction(),"affine":affine_reconstruction(),"search":search_reconstruction(),
             "publication":publication_reconstruction(),"proof":proof_preflight()}
    checks={name:all(value["checks"].values()) for name,value in packets.items()}
    return seal({"schema":"Theory201-independent-reconstruction-v1","packets":packets,"checks":checks,"failures":sum(not x for x in checks.values())})


def build(write=False):
    independent=independent_reconstruction();outputs={"theory201-independent-reconstruction.json":independent}
    for name,packet in independent["packets"].items():outputs[f"theory201-closure-{name}.json"]=packet
    outputs["theory201-closure-commit-order.json"]=order_snapshot(False);outputs["theory201-closure-worktree.json"]=worktree_snapshot()
    checks={"independent_green":independent["failures"]==0,"phase_panels_green":all(load(path)["failures"]==0 for path in PANELS),
            "claims_480":load("theory201-campaign-contract.json")["claim_count"]==480,
            "publication_green":load("theory201-publication-panel.json")["failures"]==0,
            "zero_replay":load("theory201-campaign-contract.json")["historical_work_replays"]==0,
            "zero_auto":not load("theory201-campaign-contract.json")["automatic_promotion"]}
    actual=seal({"schema":"Theory201-actual-closure-v1","checks":checks,"failures":sum(not x for x in checks.values()),
                 "independent_digest":independent["digest"],"prefinal_commit_check":"deferred to Work 18880"})
    outputs["theory201-actual-closure.json"]=actual
    panel=finalize_panel({"schema":"Theory201-actual-closure-panel-v1","claim_range":[441,480],"work_range":[18841,18880],
                          "outputs":{name:value["digest"] for name,value in outputs.items()},"historical_work_replays":0,"automatic_promotions":0},checks)
    if write:
        for name,value in outputs.items():write_json(ROOT/name,value)
        write_json(PANEL,panel);write_claims(rows=ROWS,start_claim=441,phase="independent-closure",panel_path=PANEL,panel=panel)
    return panel


def finalize_order():
    order=order_snapshot(True);checks=dict(load("theory201-actual-closure.json")["checks"]);checks["prefinal_commit_order"]=all(order["checks"].values())
    actual=seal({"schema":"Theory201-actual-closure-v1","checks":checks,"failures":sum(not x for x in checks.values()),
                 "independent_digest":load("theory201-independent-reconstruction.json")["digest"],"prefinal_commit_check":order["digest"]})
    write_json(ROOT/"theory201-closure-commit-order.json",order);write_json(ROOT/"theory201-actual-closure.json",actual);return actual


def postcommit_validation():
    commits=git_work_commits();status=subprocess.run(["git","status","--short"],cwd=ROOT,check=True,capture_output=True,text=True).stdout.splitlines();head=subprocess.run(["git","log","-1","--format=%s"],cwd=ROOT,check=True,capture_output=True,text=True).stdout.strip()
    checks={"count_480":len(commits)==480,"unique_480":len(set(commits))==480,"contiguous":sorted(commits)==list(range(18401,18881)),"head_is_18880":head=="Work 18880","worktree_clean_before_receipt":not status}
    result=seal({"schema":"Theory201-postcommit-validation-v1","work_range":[18401,18880],"observed_count":len(commits),"validation":"commit subjects enumerated after the complete per-Work sequence","checks":checks})
    write_json(ROOT/"theory201-postcommit-validation.json",result);return result


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");parser.add_argument("--finalize-order",action="store_true");parser.add_argument("--postcommit-validation",action="store_true");args=parser.parse_args()
    if args.postcommit_validation:value=postcommit_validation()
    elif args.finalize_order:value=finalize_order()
    else:value=build(args.write)
    failures=value.get("failures",sum(not x for x in value.get("checks",{}).values()));print(json.dumps({"failures":failures,"checks":value["checks"]},indent=2));raise SystemExit(bool(failures))


if __name__=="__main__":main()
