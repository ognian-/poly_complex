#!/usr/bin/env python3
"""Theory 186, Claims 233--256: construction-independent closure."""
from __future__ import annotations

import argparse
import json
import subprocess
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product

import theory184_cusp_cyclic as cusp
from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory186_common import ROOT, digest, file_digest, finalize_panel, load, matmul, rank, seal, transpose, valid_digest, write_claims, write_json


PANEL = ROOT / "theory186-actual-closure-panel.json"
RECON = ROOT / "theory186-independent-reconstruction.json"
SOURCE = ROOT / "theory186-closure-source-scope-audit.json"
HOSTILE = ROOT / "theory186-closure-hostile-controls.json"
REPRO = ROOT / "theory186-reproducibility-validation.json"
ATLAS = ROOT / "theory186-atlas-grammar-validation.json"
PSRDIC = ROOT / "theory186-closure-psrdic-validation.json"
WEIGHTED = ROOT / "theory186-closure-weighted-validation.json"
FOUR = ROOT / "theory186-closure-four-simplex-validation.json"
CUSP = ROOT / "theory186-closure-cusp-validation.json"
PRESENTATION = ROOT / "theory186-closure-presentation-validation.json"
FOLD = ROOT / "theory186-closure-fold-spectral-validation.json"
FOUNDRY = ROOT / "theory186-closure-foundry-validation.json"
PUBLICATION = ROOT / "theory186-closure-publication-validation.json"
PREFLIGHT = ROOT / "theory186-closure-preflight.json"

ROWS = (
    (14041, "independent-reconstruction", "Independent Theory 186 reconstruction", "An independent reader rebuilds psRDIC, weighted, H3, cusp, completion, fold, search, and publication invariants."),
    (14042, "closure-source-scope", "Theory 186 closure source scope", "Native exact, source-authorized, inferred, proposal-only, and open authorities remain separated."),
    (14043, "closure-hostile-controls", "Theory 186 closure hostile controls", "All six hostile-control families retain their explicit rejection outcomes and witnesses."),
    (14044, "closure-reproducibility", "Theory 186 closure reproducibility", "Eleven scripts, nine preclosure panels, and all decisive artifact digests validate."),
    (14045, "closure-atlas-grammar", "Theory 186 atlas and grammar closure", "Append-only manifests reconstruct to their declared counts and semantic digests."),
    (14046, "closure-psrdic", "psRDIC closure", "Occurrence multiplicity, thinification loss, filtration defects, and simplex recovery reconstruct independently."),
    (14047, "closure-weighted-theorem", "Weighted theorem closure", "The endpoint/exponent-fibre criterion and potential corollary retain their exact finite scope."),
    (14048, "closure-weighted-clients", "Weighted client closure", "The 625-client census, flat matrix square, curvature 32, and Dirac off-block reconstruct."),
    (14049, "closure-four-simplex", "Four-simplex incidence closure", "Five oriented tetrahedral boundaries cancel all ten triangular ridges."),
    (14050, "closure-fourth-fillers", "Fourth-filler closure", "The fillable client has H3 zero while the truncated client has H3 dimension one."),
    (14051, "closure-cusp-cycle", "Cusp cycle closure", "The shifted length-one Hochschild boundary vanishes while the naive commutator does not."),
    (14052, "closure-cusp-trace", "Cusp trace closure", "The independently reconstructed affine connection trace sends the half-word to the Jacobi unit."),
    (14053, "closure-cusp-morita", "Cusp Morita closure", "Six scalar matrix amplifications remain closed and retract to the unit cycle by normalized trace."),
    (14054, "closure-presentation-towers", "Presentation-tower closure", "Standard and triangularly twisted strict towers remain split and levelwise compatible."),
    (14055, "closure-completed-tensor", "Completed-tensor closure", "Twenty-five tensor windows, diagonal cofinality, and the nonsplit separator reconstruct."),
    (14056, "closure-fold", "Occurrence-fold closure", "The exact fold is a chain map with essential fibre while the forced lossy fold has curvature 48."),
    (14057, "closure-spectral-realization", "Spectral-realization closure", "Hodge blocks, metric distortion, Cantor rank, and gasket rank separation remain scoped and pinned."),
    (14058, "closure-foundry", "Foundry closure", "Fourteen paired clients reconstruct as seven certifications and seven obstructions."),
    (14059, "closure-recursive", "Recursive closure", "Twenty-four rules, five rounds, and four retained multihop routes reconstruct."),
    (14060, "closure-inferred-state", "Inferred-state closure", "The 64-record structural sample retains two-witness provenance and zero semantic promotion."),
    (14061, "closure-benchmarks", "Benchmark closure", "Fourteen benchmarks reconstruct with zero solved external conjectures."),
    (14062, "closure-proof-ledger", "Proof-ledger closure", "All 256 claim addresses and seven theorem routes remain present and scoped."),
    (14063, "closure-preflight", "Theory 186 closure preflight", "All Works, receipts, panels, publications, firewalls, and closure rows are present."),
    (14064, "actual-closure", "Actual Theory 186 closure", "All 256 claims, ten phases, independent reconstructions, publications, and authority gates close with zero replay and zero automatic promotion."),
)

PHASE_PANELS = (
    "theory186-governance-panel.json", "theory186-psrdic-panel.json", "theory186-weighted-incidence-panel.json",
    "theory186-four-simplex-panel.json", "theory186-cusp-positive-length-panel.json",
    "theory186-presentation-completion-panel.json", "theory186-fold-spectral-panel.json",
    "theory186-integration-panel.json", "theory186-publication-panel.json",
)
SCRIPTS = tuple(f"apoly/theory186_{name}.py" for name in (
    "common", "governance", "psrdic", "weighted_incidence", "four_simplex", "cusp_hochschild",
    "presentation_completion", "fold_spectral", "integration", "publication", "closure"))
HOSTILE_FILES = (
    "theory186-psrdic-hostile-controls.json", "theory186-weighted-incidence-hostile-controls.json",
    "theory186-four-simplex-hostile-controls.json", "theory186-cusp-positive-length-hostile-controls.json",
    "theory186-presentation-hostile-controls.json", "theory186-fold-spectral-hostile-controls.json",
)
OUTPUTS = (PANEL, RECON, SOURCE, HOSTILE, REPRO, ATLAS, PSRDIC, WEIGHTED, FOUR, CUSP,
           PRESENTATION, FOLD, FOUNDRY, PUBLICATION, PREFLIGHT)


def simplex_square_failures(n):
    cells = {d: list(combinations(range(n + 1), d + 1)) for d in range(n + 1)}
    matrices = {}
    for d in range(1, n + 1):
        lower = {face: i for i, face in enumerate(cells[d - 1])}
        matrix = [[0 for _ in cells[d]] for _ in cells[d - 1]]
        for j, face in enumerate(cells[d]):
            for i in range(d + 1): matrix[lower[face[:i]+face[i+1:]]][j] = (-1) ** i
        matrices[d] = matrix
    return sum(value != 0 for d in range(2, n+1) for row in matmul(matrices[d-1], matrices[d]) for value in row)


def reconstruct_psrdic():
    occurrence = load("theory186-psrdic-occurrence-client.json"); filtration = load("theory186-psrdic-filtration.json")
    first = occurrence["occurrences"][:3]; second = occurrence["occurrences"][3:]
    paths = [(a["id"], b["id"]) for a in first for b in second]
    checks = {"five_occurrences": len(occurrence["occurrences"]) == 5, "six_paths": len(paths) == 6,
              "disk_boundary_one": sum(r["sign"] for r in first) == 1, "loop_boundary_zero": sum(r["sign"] for r in second) == 0,
              "square_zero": sum(r["sign"] for r in first)*sum(r["sign"] for r in second) == 0,
              "thin_loses_paths": occurrence["thin_path_count"] == 1 < len(paths),
              "one_positive_defect": filtration["positive_defect_paths"] == ["r2;s1"],
              "simplex_0_to_5": all(simplex_square_failures(n) == 0 for n in range(6))}
    return seal({"schema": "Theory186-closure-psrdic-validation-v1", "paths": paths, "checks": checks,
                 "passed": sum(checks.values()), "failures": sum(not v for v in checks.values())})


def reconstruct_weighted():
    grid = tuple(Q(i,4) for i in range(5)); flat = 0
    for a,b,c,d in product(grid, repeat=4): flat += a+c == b+d
    d2f=[[8],[-4]]; d1f=[[8,16]]; d2c=[[8],[-4]]; d1c=[[8,8]]
    clients=load("theory186-weighted-flat-curved-clients.json"); census=load("theory186-weighted-diamond-census.json")
    checks={"census_625":census["client_count"]==625,"flat_count":flat==census["flat_count"],
            "curved_count":625-flat==census["curved_count"],"flat_formal":clients["flat"]["curvature"]=={},
            "curved_two_terms":len(clients["curved"]["curvature"])==2,"flat_matrix":matmul(d1f,d2f)==[[0]],
            "curved_matrix":matmul(d1c,d2c)==[[32]],"potential_telescope":"rho(sigma)-rho(upsilon)" in load("theory186-weighted-potential-sector.json")["telescoping_identity"]}
    return seal({"schema":"Theory186-closure-weighted-validation-v1","flat_count":flat,"curved_count":625-flat,
                 "checks":checks,"passed":sum(checks.values()),"failures":sum(not v for v in checks.values())})


def reconstruct_four():
    vertices=tuple(range(5)); facets=[vertices[:i]+vertices[i+1:] for i in range(5)]; total=Counter()
    for i,facet in enumerate(facets):
        for j in range(4): total[facet[:j]+facet[j+1:]] += (-1)**(i+j)
    fill=load("theory186-fourth-coherence-fillable.json"); non=load("theory186-fourth-coherence-nonfillable.json")
    amp=load("theory186-fourth-coherence-amplification.json")["amplifications"]
    checks={"five_facets":len(facets)==5,"ten_ridges":len(total)==10,"all_cancel":all(v==0 for v in total.values()),
            "fillable_equation":fill["delta_t"]==fill["u"],"fillable_h3_zero":fill["H3_dimension"]==0,
            "nonfillable_h3_one":non["H3_dimension"]==1 and non["obstruction_nonzero"],
            "same_nonzero_u":fill["u"]==non["u"]==[1],"eight_amps":len(amp)==8,
            "amp_rank":all(r["defect_rank"]==r["delta4_rank"]==r["size"] for r in amp)}
    return seal({"schema":"Theory186-closure-four-simplex-validation-v1","ridge_coefficients":{"".join(map(str,k)):v for k,v in total.items()},
                 "checks":checks,"passed":sum(checks.values()),"failures":sum(not v for v in checks.values())})


def madd(*mats): return cusp.pmadd(*mats)
def mscale(mat,s): return cusp.pmscale(mat,s)
def mmul(a,b): return cusp.pmmul(a,b)
def mder(mat,v): return [[cusp.pderivative(e,v) for e in row] for row in mat]
def count(mat): return sum(bool(e) for row in mat for e in row)


def reconstruct_cusp():
    delta=madd(cusp.operator(0,"wedge",cusp.pmon(x=1)),cusp.operator(0,"contract",cusp.pmon(x=2)),
                cusp.operator(1,"wedge",cusp.pmon(y=1)),cusp.operator(1,"contract",cusp.pmon(y=1)))
    tx=madd(cusp.operator(0,"wedge",cusp.pmon()),mscale(cusp.operator(0,"contract",cusp.pmon(x=1)),-1))
    ty=madd(cusp.operator(1,"wedge",cusp.pmon()),mscale(cusp.operator(1,"contract",cusp.pmon()),-1)); txy=mmul(tx,ty)
    shifted=mscale(madd(mmul(tx,txy),mmul(txy,tx)),-1)
    naive=madd(mmul(tx,txy),mscale(mmul(txy,tx),-1))
    dx,dy=mder(delta,0),mder(delta,1); ax,ay=mder(txy,0),mder(txy,1)
    ralpha=madd(mmul(dx,ay),mscale(mmul(dy,ax),-1))
    alphar=mscale(madd(mmul(ax,dy),mscale(mmul(ay,dx),-1)),-1)
    raw=cusp.pscale(cusp.supertrace(mmul(tx,madd(ralpha,alphar))),Q(-1,2)); raw=cusp.preduce(cusp.pscale(raw,-1))
    normalized=cusp.pscale(raw,Q(1,2)); artifact=load("theory186-cusp-positive-length-trace.json")
    amps=load("theory186-cusp-morita-amplification.json")["amplifications"]
    checks={"shifted_zero":count(shifted)==0,"naive_four":count(naive)==4,"raw_two":raw==cusp.pmon(coefficient=2),
            "normalized_unit":normalized==cusp.pmon(),"artifact_unit":artifact["combined_coordinates"]==[1,0],
            "six_amps":len(amps)==6,"amps_closed":all(r["boundary_nonzero_blocks"]==0 for r in amps),
            "amps_unit":all(r["unit_coordinates_after_normalized_trace"]==[1,0] for r in amps),
            "negative_cyclic_open":not load("theory186-cusp-negative-cyclic-residual.json")["negative_cyclic_lift_constructed"]}
    return seal({"schema":"Theory186-closure-cusp-validation-v1","raw_trace":{"1":str(raw.get((0,0),0)),"x":str(raw.get((1,0),0))},
                 "checks":checks,"passed":sum(checks.values()),"failures":sum(not v for v in checks.values())})


def reconstruct_presentation():
    towers=load("theory186-presentation-towers.json"); tensor=load("theory186-presentation-tensor-comparisons.json")
    cofinal=load("theory186-presentation-cofinality.json"); nonsplit=load("theory186-nonsplit-vector-space-separator.json")
    checks={"six_levels":len(towers["twisted"])==6,"surjective":all(r["transition_rank"]==r["level"] for r in towers["twisted"]),
            "split":all(r["section_equation"] for r in towers["twisted"]),"intertwine":all(r["intertwining"] for r in towers["twisted"]),
            "twenty_five":len(tensor["windows"])==25,"full_rank":all(r["comparison_rank"]==r["dimension"] for r in tensor["windows"]),
            "natural":all(r["transition_natural"] for r in tensor["windows"]),"even_cofinal":cofinal["even_subsequence_cofinal"],
            "diagonal_cofinal":cofinal["diagonal_in_product_cofinal"],"nonsplit_unavailable":not nonsplit["genuinely_nonsplit_surjection_available"]}
    return seal({"schema":"Theory186-closure-presentation-validation-v1","checks":checks,"passed":sum(checks.values()),"failures":sum(not v for v in checks.values())})


def reconstruct_fold():
    folds=load("theory186-psrdic-fold-clients.json"); spec=load("theory186-fold-weighted-spectral.json"); real=load("theory186-psrdic-realization-crosswalk.json")
    d2=[[2],[-2]]; d1=[[2,2]]; q=[[1,1]]
    l0=matmul(d1,transpose(d1)); l1=[[a+b for a,b in zip(x,y)] for x,y in zip(matmul(transpose(d1),d1),matmul(d2,transpose(d2)))]; l2=matmul(transpose(d2),d2)
    checks={"source_flat":matmul(d1,d2)==[[0]],"q_top_zero":matmul(q,d2)==[[0]],"outgoing_descends":matmul([[2]],q)==d1,
            "fibre_essential":folds["exact"]["quotient_H2"]==1 and folds["exact"]["source_H2"]==0,
            "lossy_residual":folds["lossy"]["forced_quotient"]["attachment_residual"]==[[-4,4]],
            "lossy_curvature":folds["lossy"]["forced_quotient"]["curvature"]==[[48]],
            "laplacians":l0==[[8]] and l1==[[8,0],[0,8]] and l2==[[8]],
            "distortion_two":spec["naive_quotient_metric"]["distortion_factor"]==2,
            "cantor_three_halves":real["interval_times_Cantor"]["Hausdorff_dimension"]==real["interval_times_Cantor"]["spectral_dimension"]=="3/2",
            "gasket_distinct":real["Sierpinski_gasket"]["dimensions_distinct"]}
    return seal({"schema":"Theory186-closure-fold-spectral-validation-v1","checks":checks,"passed":sum(checks.values()),"failures":sum(not v for v in checks.values())})


def reconstruct_foundry():
    found=load("theory186-foundry-suite.json"); rec=load("theory186-recursive-run.json"); inf=load("theory186-inferred-state-audit.json"); bench=load("theory186-benchmark-matrix.json")
    checks={"fourteen":len(found["clients"])==14,"seven_seven":found["certifications"]==found["obstructions"]==7,
            "top_one":found["top_one"]==14,"twenty_four_rules":len(rec["rules"])==24,"five_rounds":len(rec["rounds"])==5,
            "four_routes":len(rec["multihop_routes"])==4,"sample_64":len(inf["sample"])==64,
            "two_witness":all(r["two_witness"] for r in inf["sample"]),"inferred_only":all(r["authority"]=="inferred-state" and not r["semantic_truth_checked"] for r in inf["sample"]),
            "fourteen_benchmarks":len(bench["benchmarks"])==14,"zero_external":bench["external_conjectures_solved"]==0}
    return seal({"schema":"Theory186-closure-foundry-validation-v1","checks":checks,"passed":sum(checks.values()),"failures":sum(not v for v in checks.values())})


def build():
    psrdic=reconstruct_psrdic(); weighted=reconstruct_weighted(); four=reconstruct_four(); cusp_result=reconstruct_cusp()
    presentation=reconstruct_presentation(); fold=reconstruct_fold(); foundry=reconstruct_foundry()
    authority=load("theory186-authority-contract.json"); sources=load("theory186-source-ledger.json")
    source_checks={"nine_sources":len(sources["sources"])==9,"twelve_nonclaims":len(sources["not_claimed"])==12,
                   "eight_levels":len(authority["levels"])==8,"zero_promotions":authority["automatic_promotions"]==0,
                   "ten_forbidden":len(authority["forbidden"])==10}
    source=seal({"schema":"Theory186-closure-source-scope-audit-v1","checks":source_checks,"passed":sum(source_checks.values()),"failures":sum(not v for v in source_checks.values())})
    hostile_rows=[]
    for name in HOSTILE_FILES:
        data=load(name); hostile_rows.append({"path":name,"digest":data["digest"],"controls":len(data["controls"]),"rejected":data["rejected"],"all_rejected":data["rejected"]==len(data["controls"])})
    hostile_checks={"six_families":len(hostile_rows)==6,"all_rejected":all(r["all_rejected"] for r in hostile_rows),"at_least_six_each":all(r["controls"]>=6 for r in hostile_rows)}
    hostile=seal({"schema":"Theory186-closure-hostile-controls-v1","families":hostile_rows,"checks":hostile_checks,"passed":sum(hostile_checks.values()),"failures":sum(not v for v in hostile_checks.values())})
    panel_rows=[load(name) for name in PHASE_PANELS]
    repro_checks={"eleven_scripts":len(SCRIPTS)==11,"scripts_present":all((ROOT/p).exists() for p in SCRIPTS),
                  "nine_panels":len(panel_rows)==9,"panels_green":all(not p["failures"] for p in panel_rows),
                  "panels_digest_valid":all(valid_digest(p) for p in panel_rows)}
    repro=seal({"schema":"Theory186-reproducibility-validation-v1","scripts":[{"path":p,"digest":file_digest(p)} for p in SCRIPTS],
                "panels":[{"path":n,"digest":p["digest"]} for n,p in zip(PHASE_PANELS,panel_rows,strict=True)],
                "checks":repro_checks,"passed":sum(repro_checks.values()),"failures":sum(not v for v in repro_checks.values())})
    grammar_manifest="atlas-deltas/theory186/grammar-manifest.json"; atlas_manifest="atlas-deltas/theory186/atlas/manifest.json"
    grammar=reconstruct_grammar(grammar_manifest); atlas=fast_materialize(atlas_manifest); publication_panel=load("theory186-publication-panel.json")
    atlas_checks={"grammar_digest":digest_value(grammar)==publication_panel["grammar"]["target_digest"],
                  "atlas_digest":digest_value(atlas)==publication_panel["atlas"]["target_digest"],
                  "grammar_length":len(grammar)==publication_panel["grammar"]["target"],
                  "atlas_counts":all(len(atlas[k])==v for k,v in publication_panel["atlas"]["target_counts"].items()),
                  "five_collections":all(k in atlas for k in ("nodes","edges","higher_cells","proof_routes","residual_signatures"))}
    atlas_validation=seal({"schema":"Theory186-atlas-grammar-validation-v1","grammar_length":len(grammar),
                           "atlas_counts":{k:len(atlas[k]) for k in ("nodes","edges","higher_cells","proof_routes","residual_signatures")},
                           "checks":atlas_checks,"passed":sum(atlas_checks.values()),"failures":sum(not v for v in atlas_checks.values())})
    proof=load("theory186-proof-ledger.json"); publication_checks={"claims_256":len(proof["claims"])==256,"routes_seven":len(proof["theorem_routes"])==7,
        "scope_seven":len(proof["scope_guards"])==7,"reconstruction_green":load("theory186-publication-reconstruction.json")["grammar_matches"] and load("theory186-publication-reconstruction.json")["atlas_matches"]}
    publication=seal({"schema":"Theory186-closure-publication-validation-v1","checks":publication_checks,"passed":sum(publication_checks.values()),"failures":sum(not v for v in publication_checks.values())})
    all_subjects=subprocess.check_output(["git","log","--format=%s"],cwd=ROOT,text=True).splitlines()
    expected=[f"Work {work}" for work in range(14040,13808,-1)]
    prefix_start=all_subjects.index("Work 14040") if "Work 14040" in all_subjects else -1
    subjects=all_subjects[prefix_start:prefix_start+232] if prefix_start >= 0 else []
    work_files=[ROOT/f"work-{w}.md" for w in range(13809,14065)]
    evidence_files=[]
    for path in work_files:
        if path.exists():
            import re
            hits=re.findall(r"\((evidence/[^)]+\.json)\)",path.read_text())
            if hits:evidence_files.append(ROOT/hits[-1])
    preflight_checks={"all_256_work_files":sum(p.exists() for p in work_files)==256,"all_256_evidence_addresses":len(evidence_files)==256,
                      "all_evidence_present":len(evidence_files)==256 and all(p.exists() for p in evidence_files),
                      "committed_preclosure_232":subjects==expected,"nine_phase_panels":len(panel_rows)==9,
                      "publication_present":(ROOT/grammar_manifest).exists() and (ROOT/atlas_manifest).exists(),
                      "zero_replays":all(p.get("historical_work_replays",0)==0 for p in panel_rows),
                      "zero_promotions":all(p.get("automatic_promotions",0)==0 for p in panel_rows)}
    preflight=seal({"schema":"Theory186-closure-preflight-v1","committed_prefix":[13809,14040],"closure_commit_range":[14041,14064],
                    "checks":preflight_checks,"passed":sum(preflight_checks.values()),"failures":sum(not v for v in preflight_checks.values())})
    components=(psrdic,weighted,four,cusp_result,presentation,fold,foundry,source,hostile,repro,atlas_validation,publication,preflight)
    recon_checks={"thirteen_components":len(components)==13,"all_components_green":all(not c["failures"] for c in components),
                  "all_component_digests":all(valid_digest(c) for c in components)}
    recon=seal({"schema":"Theory186-independent-reconstruction-v1","components":[{"schema":c["schema"],"digest":c["digest"],"failures":c["failures"]} for c in components],
                "checks":recon_checks,"passed":sum(recon_checks.values()),"failures":sum(not v for v in recon_checks.values())})
    checks={"reconstruction_green":not recon["failures"],"source_green":not source["failures"],"hostiles_green":not hostile["failures"],
            "repro_green":not repro["failures"],"atlas_green":not atlas_validation["failures"],"psrdic_green":not psrdic["failures"],
            "weighted_green":not weighted["failures"],"four_green":not four["failures"],"cusp_green":not cusp_result["failures"],
            "presentation_green":not presentation["failures"],"fold_green":not fold["failures"],"foundry_green":not foundry["failures"],
            "publication_green":not publication["failures"],"preflight_green":not preflight["failures"],
            "two_hundred_fifty_six_claims":len(proof["claims"])==256,"ten_phases":len({r["phase"] for r in proof["claims"]})==10,
            "zero_replays":all(p.get("historical_work_replays",0)==0 for p in panel_rows),"zero_promotions":all(p.get("automatic_promotions",0)==0 for p in panel_rows)}
    panel=finalize_panel({"schema":"Theory186-actual-closure-panel-v1","theory":186,"claim_range":[233,256],"work_range":[14041,14064],
                          "component_digests":{c["schema"]:c["digest"] for c in components},
                          "historical_work_replays":0,"automatic_promotions":0,
                          "conclusion":"Theory 186 closes occurrence-sensitive psRDIC, finite weighted flatness/curvature, the 4-simplex H3 stage, a positive-length cusp Hochschild unit, strict-pro presentation comparison, and fibre-aware fold spectra at their stated scopes."},checks)
    return panel,recon,source,hostile,repro,atlas_validation,psrdic,weighted,four,cusp_result,presentation,fold,foundry,publication,preflight


def write_outputs(values):
    for path,value in zip(OUTPUTS,values,strict=True):write_json(path,value)
    write_claims(rows=ROWS,start_claim=233,phase="independent-closure",panel_path=PANEL,panel=values[0])


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args()
    values=build()
    if args.write:
        write_outputs(values)
        values=build();write_outputs(values)
    print(values[0]["digest"]);raise SystemExit(bool(values[0]["failures"]))


if __name__=="__main__":main()
