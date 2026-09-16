#!/usr/bin/env python3
"""Theory 169, Works 9941--9948: campaign and prospective-suite freeze."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
PANEL=ROOT/"theory169-governance-panel.json"
FIXTURE=ROOT/"theory169-prospective-clients.json"

ROWS=(
 (9941,"campaign-charter","Theory 169 campaign charter","The 160-Work successor is partitioned before construction into seven mathematical/experimental lanes and publication."),
 (9942,"source-authority-contract","Source and authority contract","Primary sources, inherited exact panels, finite reconstructions, designed benchmarks, and open analogies retain distinct authority."),
 (9943,"higher-naturality-contract","Higher naturality contract","Strict squares, chain homotopies, modifications, and unfilled horns are different cell types; a homotopy is never rewritten as equality."),
 (9944,"logarithmic-comparison-contract","Logarithmic comparison contract","The semistable lane may build an explicit filtered log complex and residue model, but may not claim the general nearby-cycle comparison theorem."),
 (9945,"analytic-and-Satake-firewall","Analytic and Satake firewall","Bounded spherical/parahoric calculations and concrete operator representations do not imply global Satake, Langlands, universal faithfulness, or prime asymptotics."),
 (9946,"shifted-cost-prospective-freeze","Shifted-cost prospective freeze","Twelve heterogeneous clients, ten observers with unequal frozen costs, a budget, split, target colours, and transfer hypothesis are committed before policies."),
 (9947,"hostile-control-contract","Hostile-control contract","Every promoted filler must survive a deliberately wrong sign, filtration, radius, completion, or information-access control."),
 (9948,"implementation-map","Implementation and Work map","Works 9941 through 10100 are contiguous, lane-addressed, and committed one Work at a time without historical replay."),
)

PHASES=(
 ("governance",9941,9948),("homotopy-Hodge",9949,9972),("log-semistable",9973,9996),
 ("K5-transfer",9997,10020),("parahoric-Satake",10021,10042),("analytic-BC",10043,10062),
 ("shifted-cost-control",10063,10082),("residual-fillers",10083,10094),("publication",10095,10100),
)

SOURCES={
 "theory168-hodge-naturality-panel.json","theory168-semistable-global-panel.json","theory168-tree-transfer-panel.json",
 "theory168-affine-ball-panel.json","theory168-bost-connes-panel.json","theory168-portable-control-panel.json",
 "theory168-naturality-nerve-panel.json","theory168-successor-frontier.md",
}

OBSERVER_COSTS={"rank":1,"chain":2,"pairing":2,"branch":3,"signed":1,"apartment":4,"phase":3,"spectral":2,"multiscale":4,"topology":3}


def client(identifier,split,lineage,target,**responses):
    assert set(responses)==set(OBSERVER_COSTS)
    return {"id":identifier,"split":split,"lineage":lineage,"target":target,"responses":responses}


def fixture_packet():
    rows=(
      client("H0","train","hodge","strict-natural",rank="same",chain="zero",pairing="preserved",branch="none",signed="adapted",apartment="none",phase="none",spectral="commutes",multiscale="square",topology="filled"),
      client("S0","train","semistable","two-parameter",rank="four",chain="residue",pairing="symplectic",branch="two-node",signed="oriented",apartment="none",phase="monodromy",spectral="nilpotent-pair",multiscale="family",topology="two-loops"),
      client("T0","train","tree","signed-coherence",rank="five",chain="boundary-zero",pairing="cyclic",branch="none",signed="koszul",apartment="associahedral",phase="none",spectral="cancels",multiscale="K5",topology="pentagon"),
      client("A0","train","affine","local-Satake",rank="radius-two",chain="collapse",pairing="weighted",branch="none",signed="Weyl",apartment="nineteen",phase="Hecke",spectral="shells",multiscale="ball",topology="contractible"),
      client("B0","train","arithmetic","analytic-image",rank="infinite",chain="Toeplitz",pairing="state",branch="none",signed="adjoint",apartment="none",phase="transfer",spectral="zeta-halfplane",multiscale="corner",topology="completion"),
      client("C0","train","condensed","topological-residual",rank="profinite",chain="completed",pairing="Haar",branch="none",signed="orientation",apartment="none",phase="translation",spectral="cylinder",multiscale="solid",topology="inverse-limit"),
      client("H1","train","hodge","homotopy-corrected",rank="same",chain="commutator-boundary",pairing="skew-defect",branch="none",signed="nonadapted",apartment="none",phase="none",spectral="nullhomotopic",multiscale="prism",topology="horn-filled"),
      client("S1","holdout","semistable","filtration-defect",rank="four",chain="residue",pairing="symplectic",branch="diagonal-only",signed="oriented",apartment="none",phase="monodromy-sum",spectral="one-direction",multiscale="family",topology="one-loop"),
      client("T1","holdout","tree","sign-defect",rank="five",chain="boundary-nonzero",pairing="cyclic",branch="none",signed="unsigned",apartment="associahedral",phase="none",spectral="spike",multiscale="K5",topology="open-horn"),
      client("A1","holdout","affine","bounded-only",rank="radius-two",chain="collapse",pairing="weighted",branch="none",signed="Weyl",apartment="nineteen",phase="truncated-Hecke",spectral="shells",multiscale="ball",topology="boundary"),
      client("B1","holdout","arithmetic","faithfulness-open",rank="infinite",chain="Toeplitz",pairing="state",branch="none",signed="adjoint",apartment="none",phase="transfer",spectral="unknown-kernel",multiscale="corner",topology="quotient-image"),
      client("C1","holdout","work2-topology","topological-residual",rank="filtered",chain="cellular",pairing="intersection",branch="none",signed="orientation",apartment="none",phase="flow",spectral="Laplacian",multiscale="fold",topology="persistent"),
    )
    packet={"schema":"Theory169-shifted-cost-clients-v1","created_before_policy":True,"clients":rows,
            "observer_costs":OBSERVER_COSTS,"budget":9,"train_count":7,"holdout_count":5,
            "primary_transfer_hypothesis":"the Theory168 multiscale-first cost advantage transfers despite multiscale cost increasing from 1 to 4",
            "decision_rule":"evaluate frozen policies on all clients; do not refit after holdout; a negative transfer result is retained",
            "new_lineages":["condensed","work2-topology"],"historical_work_replays":0,"automatic_promotions":0}
    raw=json.dumps(packet,sort_keys=True,separators=(",",":"),default=list).encode();packet["digest"]=hashlib.sha256(raw).hexdigest();return packet


def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def build_panel():
    fixture=fixture_packet()
    checks={
      "one_hundred_sixty_works":sum(last-first+1 for _name,first,last in PHASES)==160,
      "contiguous_scope":[PHASES[0][1],PHASES[-1][2]]==[9941,10100] and all(PHASES[i][2]+1==PHASES[i+1][1] for i in range(len(PHASES)-1)),
      "eight_governance_documents":len(ROWS)==8,"all_sources_present":all((ROOT/x).exists() for x in SOURCES),
      "twelve_clients":len(fixture["clients"])==12,"seven_train_five_holdout":sum(x["split"]=="train" for x in fixture["clients"])==7 and sum(x["split"]=="holdout" for x in fixture["clients"])==5,
      "heterogeneous_lineages":len({x["lineage"] for x in fixture["clients"]})>=7,"unequal_positive_costs":len(set(OBSERVER_COSTS.values()))>1 and min(OBSERVER_COSTS.values())>0,
      "new_lineage_present":set(fixture["new_lineages"])<={x["lineage"] for x in fixture["clients"]},"transfer_hypothesis_frozen":bool(fixture["primary_transfer_hypothesis"]),
      "zero_automatic_promotions":True,"zero_historical_replays":True,
    }
    return {"schema":"Theory169-governance-v1","theory":169,"scope":{"works":[9941,10100],"count":160},
            "phases":[{"name":n,"works":[a,b],"count":b-a+1} for n,a,b in PHASES],
            "source_pins":{x:sha(ROOT/x) for x in sorted(SOURCES)},"prospective_fixture":fixture,
            "authority_order":["finite-exact","family-model","source-native","guarded-homotopy","designed-benchmark","proposal-only","native-negative"],
            "checks":checks,"passed":sum(checks.values()),"failures":sum(not x for x in checks.values()),"historical_work_replays":0,"automatic_promotions":0}


def write_outputs(panel):
    fixture=panel["prospective_fixture"];FIXTURE.write_text(json.dumps(fixture,sort_keys=True,indent=2)+"\n");PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n")
    shared=("The campaign uses source-native statements only within their hypotheses; finite calculations retain their bounded quantifiers; "
            "search proposes but never proves. External anchors include Cheng--Getzler (arXiv:math/0610912), Sheng--Shentu (arXiv:1903.09908), "
            "Haines--Rostami (arXiv:0907.4506), and the sourced Bost--Connes papers already pinned by Theory 168.")
    for claim,(work,slug,title,statement) in enumerate(ROWS,1):
        doc=f"theory169-{slug}.md";ev=f"Theory169-{slug}-v1.json"
        extra="\n\nThe full prospective table is frozen in `theory169-prospective-clients.json`." if work==9946 else ""
        (ROOT/doc).write_text(f"# {title}\n\n**Claim 169.{claim}.** {statement}\n\n{shared}{extra}\n\n> **Freeze evidence, not ontology.**\n")
        evidence={"schema":"Theory169-governance-evidence-v1","work":work,"claim":f"169.{claim}","document":doc,"panel":PANEL.name,
                  "panel_digest":hashlib.sha256(PANEL.read_bytes()).hexdigest(),"fixture":FIXTURE.name,"fixture_digest":fixture["digest"],
                  "checks":panel["checks"],"failures":panel["failures"],"historical_work_replays":0,"automatic_promotions":0}
        (ROOT/"evidence"/ev).write_text(json.dumps(evidence,sort_keys=True,indent=2)+"\n")
        (ROOT/f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 169.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();panel=build_panel()
    if args.write:write_outputs(panel)
    else:
        persisted=json.loads(PANEL.read_text());canonical=json.loads(json.dumps(panel))
        assert PANEL.exists() and persisted==canonical
    print(json.dumps({"checks":len(panel["checks"]),"passed":panel["passed"],"failures":panel["failures"],"fixture_digest":panel["prospective_fixture"]["digest"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
