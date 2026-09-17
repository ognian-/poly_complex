#!/usr/bin/env python3
"""Theory 178, Claims 1--16: freeze the extended successor campaign."""
from __future__ import annotations

import argparse
import json

from theory178_common import ROOT, canonical, digest, file_digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory178-governance-panel.json"
BASELINE = ROOT / "theory178-baseline-commitment.json"
RDIC = ROOT / "theory178-RDIC-spectral-contract.json"
ATTACH = ROOT / "theory178-native-attachment-contract.json"
AUTOMATA = ROOT / "theory178-typed-automata-contract.json"
TORIC = ROOT / "theory178-flag-decoration-source-contract.json"
HOLDOUT = ROOT / "theory178-paired-holdout-contract.json"
TRANSFER = ROOT / "theory178-regular-gauge-contract.json"

ROWS = (
    (11729,"campaign-charter","Theory 178 campaign charter","The campaign couples a positive three-halves spectral direction experiment, native attachment, typed automata, a toric flag-decoration client, paired holdouts, and a regular-gauge computation."),
    (11730,"baseline-freeze","Theory 177 baseline freeze","The complete Theory 177 closure and its open residuals are digest-addressed before construction."),
    (11731,"RDIC-spectral-contract","Spectral RDIC contract","The three-halves object must carry a non-scalar positive operator whose heat exponent is derived exactly."),
    (11732,"dimension-separation-contract","Dimension separation contract","Trace, radial, heat, homological, and attachment dimensions remain separate typed coordinates until comparison is proved."),
    (11733,"completion-contract","Three-halves completion contract","The three-halves object must admit a checked half-rank completion to rank two and denominator refinement."),
    (11734,"native-attachment-contract","Native attachment contract","A boundary must be derived from projection-module compatibility rather than obtained by scalar reweighting of an old complex."),
    (11735,"native-Stokes-contract","Native Stokes contract","Boundary, adjoint coboundary, Hodge operator, and pairing identity must be computed on the same attachment."),
    (11736,"automata-reactivation-contract","Typed automata reactivation contract","Occurrence, history, and search transitions share a typed residual-state interface without collapsing their native carriers."),
    (11737,"partiality-contract","Automata partiality contract","Failed guards remain absent transitions with residual obligations rather than being totalized through a sink."),
    (11738,"paper-source-contract","Flag-decoration source contract","arXiv:2609.17898 is used only for its stated permutohedral, toric, and sweep-polytope results."),
    (11739,"paper-authority-firewall","Paper authority firewall","Source-authorized theorems, independently reconstructed finite clients, and framework conjectures retain separate authority."),
    (11740,"paired-holdout-contract","Paired holdout contract","The search is frozen before revealing a known positive coarsening, known negative sweep control, and open RDIC attachment target."),
    (11741,"regular-gauge-contract","Regular-gauge contract","The campaign seeks an explicit polynomial contraction for the frozen CDGA family and accepts a sharp finite obstruction if bounded polynomial solving fails."),
    (11742,"search-authority-contract","Search authority contract","Automata and abductive ranking may request adapters and checks but cannot certify mathematical claims."),
    (11743,"negative-evidence-contract","Negative evidence contract","Every failed coarsening, missing attachment, incompatible dimension, and unsolved gauge equation remains published."),
    (11744,"campaign-freeze","Prospective campaign freeze","All eleven phases, 256 claims, work range, hostile controls, and closure conditions are fixed before results are computed."),
)

PARENTS = (
    "theory177-actual-closure-panel.json", "theory177-RDIC-authority-closure.json",
    "theory177-RDIC-dimension-comparison-nerve.json", "theory177-recursive-adjudication.json",
    "theory177-higher-transfer-obstruction.json", "theory170-three-automata-scorecard-panel.json",
    "theory171-partial-action-comparison-panel.json", "theory174-holdout-scorecard.json",
)


def build():
    parents = [{"path": p, "sha256": file_digest(ROOT / p)} for p in PARENTS]
    baseline = {
        "schema": "Theory178-baseline-commitment-v1", "parent_theory": 177,
        "parent_head": "aaaa59d9752f68beb358e8707be947d3ef4e4b4c",
        "parents": parents,
        "open_inputs": ["fractional DirectionObject", "native fractional attachment", "heat comparison horn", "explicit regular contraction", "prospective unrelated-target recovery"],
        "historical_work_replays": 0, "automatic_promotions": 0,
    }; baseline["digest"] = digest(baseline)
    rdic = {
        "schema":"Theory178-RDIC-spectral-contract-v1", "target_rank":"3/2",
        "required":["normalized trace module", "non-scalar positive operator", "exact heat asymptotic", "spectral zeta pole", "rank-two completion", "denominator refinement"],
        "guards":["finite matrix rank is not heat dimension", "fractional operator order is not cell rank", "scalar partition response is not full direction geometry"],
    }; rdic["digest"] = digest(rdic)
    attach = {
        "schema":"Theory178-native-attachment-contract-v1",
        "required":["projection-native correspondence", "three-term chain object", "B squared zero", "adjoint Stokes", "Hodge spectrum", "non-reweighting control"],
        "scope":"algebraic/spectral native attachment; not yet a classical-space realization",
    }; attach["digest"] = digest(attach)
    automata = {
        "schema":"Theory178-typed-automata-contract-v1",
        "tracks":["occurrence/factorization", "tree/history", "prospective search"],
        "state_coordinates":["carrier", "metric rank", "homological degree", "orientation", "domain guard", "observer", "residual", "proof authority"],
        "rules":["guarded partial transition", "typed composition", "higher-cell coherence", "no proof promotion"],
    }; automata["digest"] = digest(automata)
    toric = {
        "schema":"Theory178-flag-decoration-source-contract-v1", "arxiv":"2609.17898v1",
        "title":"Toric vector bundles with trivial Chern class and flag decorations", "author":"Sergio Cristancho",
        "url":"https://arxiv.org/abs/2609.17898", "submitted":"2026-09-15",
        "source_claims":[
            "flag decorations of a permutohedron induce fan coarsenings via square and hexagon properties",
            "simultaneous basis adaptation holds on every maximal coarsening cone",
            "under trivial Chern class and affine independence, the bundle factors after character twist through a coarsening of the rank-r permutohedral fan",
            "general sweep-polytope convexity and the dependent-root factorization can fail",
        ],
        "not_claimed":["fractional dimension", "spectral RDIC realization", "all sweep decorations are convex", "vanishing Chern class implies equivariant triviality"],
    }; toric["digest"] = digest(toric)
    holdout = {
        "schema":"Theory178-paired-holdout-contract-v1", "revealed_after_freeze":False,
        "targets":[
            {"id":"positive","masked":"permutohedral flag decoration","expected_kind":"fan coarsening"},
            {"id":"negative","masked":"general sweep decoration","expected_kind":"polygon obstruction"},
            {"id":"open","masked":"three-halves RDIC direction plus shell","expected_kind":"native attachment proposal or obstruction"},
        ],
        "ranking_axes":["typed fit", "local coherence", "exact testability", "cross-lineage novelty", "residual cost"],
    }; holdout["digest"] = digest(holdout)
    transfer = {
        "schema":"Theory178-regular-gauge-contract-v1", "family":"dc=ab; dd=ac; de=-t(ab+ac+ad)+(1-2t)bc",
        "fixed_inclusion":"Theory176 global polynomial cohomology basis", "unknowns":["polynomial projection", "polynomial homotopy"],
        "identities":["p i=1", "p d=0", "d h+h d=1-i p", "p h=0", "h i=0"],
        "fallback":"publish the first inconsistent bounded coefficient system as a bounded obstruction, not a universal no-go",
    }; transfer["digest"] = digest(transfer)
    panel = {
        "schema":"Theory178-governance-panel-v1", "theory":178, "claim_range":[1,16], "work_range":[11729,11984], "claim_count":256,
        "baseline":{"path":BASELINE.name,"digest":baseline["digest"]}, "RDIC":{"path":RDIC.name,"digest":rdic["digest"]},
        "attachment":{"path":ATTACH.name,"digest":attach["digest"]}, "automata":{"path":AUTOMATA.name,"digest":automata["digest"]},
        "toric":{"path":TORIC.name,"digest":toric["digest"]}, "holdout":{"path":HOLDOUT.name,"digest":holdout["digest"]},
        "transfer":{"path":TRANSFER.name,"digest":transfer["digest"]}, "phase_lengths":[16,32,24,32,32,32,24,16,16,16,16],
        "governing_rule":"freeze evidence, not ontology", "historical_work_replays":0, "automatic_promotions":0,
    }
    checks = {
        "eight_parent_artifacts":len(parents)==8 and all((ROOT/x["path"]).exists() for x in parents),
        "parent_closure_green":json.loads((ROOT/PARENTS[0]).read_text())["failures"]==0,
        "work_range_256":11984-11729+1==256,
        "eleven_phase_lengths":len(panel["phase_lengths"])==11 and sum(panel["phase_lengths"])==256,
        "five_open_inputs":len(baseline["open_inputs"])==5,
        "spectral_three_halves":rdic["target_rank"]=="3/2",
        "attachment_not_geometric_overclaim":"not yet" in attach["scope"],
        "three_automata_tracks":len(automata["tracks"])==3,
        "eight_state_coordinates":len(automata["state_coordinates"])==8,
        "paper_identifier_exact":toric["arxiv"]=="2609.17898v1",
        "four_source_claims":len(toric["source_claims"])==4,
        "three_masked_targets":len(holdout["targets"])==3 and not holdout["revealed_after_freeze"],
        "five_contraction_identities":len(transfer["identities"])==5,
        "zero_replays":panel["historical_work_replays"]==0,
        "zero_promotions":panel["automatic_promotions"]==0,
    }
    return finalize_panel(panel,checks), baseline,rdic,attach,automata,toric,holdout,transfer


def write_outputs(values):
    panel,*items=values
    for path,value in zip((PANEL,BASELINE,RDIC,ATTACH,AUTOMATA,TORIC,HOLDOUT,TRANSFER),(panel,*items)):
        write_json(path,value)
    write_claims(rows=ROWS,start_claim=1,phase="governance",panel_path=PANEL,panel=panel)


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();values=build()
    if args.write:write_outputs(values)
    else:
        for path,value in zip((PANEL,BASELINE,RDIC,ATTACH,AUTOMATA,TORIC,HOLDOUT,TRANSFER),values):
            assert canonical(json.loads(path.read_text()))==canonical(value)
    panel=values[0];print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"digest":panel["digest"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
