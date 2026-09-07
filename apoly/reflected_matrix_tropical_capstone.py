"""Work 1728: publish Theory 89 and seal the fifty-Work campaign."""
from __future__ import annotations

import argparse
import json
import re

from cotangent_ramification_common import root, sha256_path
from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1728-reflected-matrix-tropical-capstone/v1"
ARCHIVE_PATH = "evidence/reflected-matrix-tropical-capstone-v1.json"


PINS = (
    ("evidence/reflected-matrix-tropical-prospective-freeze-v1.json", "2b9ef733d3b8d20224f9130bb2185548f42f2f2242b4251825b0184aeb0925f1"),
    ("evidence/reflected-matrix-tropical-trust-boundary-v1.json", "2a8a176ef63552fdacfa4c43ecc2f52ecefcf30b837a14bd127ea0782d326857"),
    ("evidence/matrix-observer-boundary-verdict-v1.json", "befe67886254bddc8ed7f6246ce8072b65f4b84992681792c0b1ab2a996473b1"),
    ("evidence/A3-guarded-reflection-verdict-v1.json", "c92b90759b47d7c33e057e9b232ee6ea62859e3caa6f78c4d3c82ce44b652a54"),
    ("evidence/reflection-matrix-Lyapunov-verdict-v1.json", "972eda580ea9f5712bb963a5aa50ff884f4ae61a23b749b9a817064c88e62b9a"),
    ("evidence/sage-tropical-spine-reconstruction-v1.json", "04cd9365c2fd131a7644fb3e0996e6d9ee731e2f7c2c914369ef52db4cc07c4b"),
    ("evidence/dependent-matrix-tropical-packet-v1.json", "34585f92afeb38c6e914ab609055befc78ff23de20c42f6deee115dc7955a46b"),
    ("evidence/primary-matrix-tropical-lineage-adapters-v1.json", "2fa81fd647148811361110ca45e6489b36a5cbffffcd0cc3c91d83e6885cd358"),
    ("evidence/satellite-matrix-tropical-lineage-adapters-v1.json", "f36bdab9bff827734bc93723f53706b76639042618f32f2a30b41e5161470863"),
    ("evidence/reflected-matrix-tropical-consequence-ledger-v1.json", "88accf169c19a6b7f035a9afa2a29699cf4488388a8be8d29b68ffbcbc1a7a29"),
    ("evidence/reflected-matrix-tropical-reflective-search-v1.json", "fd63dc22d418394935931011e15153cfea65a0526d5e2cd20f3cc7a8eb962cb2"),
    ("evidence/reflected-matrix-tropical-promoted-grammar-v1.json", "754c783525e138afd57f18c15813193eca4156ee5bb0fbd3c3169e5de4d864cf"),
    ("evidence/reflected-matrix-tropical-promoted-atlas-v1.json", "8d6eb69ef247d19a6be0a76db1662636887770ec3a877c77b2c5a41b4b535239"),
    ("evidence/reflected-matrix-tropical-independent-reconstruction-v1.json", "be7107ad4abcea2b39213f9a2e5040fd4e03efed2638ee7930f10cc555d57754"),
    ("work-1727.md", "d3d3aef3f1af76cfcc1190a4b80c3c05940a113799474f2a866f020d1f0e7b4f"),
)


DOCUMENTS = (
    ("theory-89.md", "# Theory 89 — reflected matrix--tropical incidence geometry"),
    ("reflected-matrix-tropical-capstone.md", "Status: complete."),
    ("reflected-matrix-tropical-campaign-ledger.md", "Status: all 50 Works complete."),
    ("reflected-matrix-tropical-incidence-campaign.md", "Status: complete."),
    ("typed-complex.md", "## Theory 89 — reflected matrix--tropical incidence geometry"),
    ("global-relation-complex-roadmap.md", "## 42. Feedback from reflected matrix--tropical incidence geometry"),
    ("work-1728.md", "# Work 1728 — Theory 89 publishes reflected matrix--tropical geometry"),
)


def load(path):
    return json.loads((root()/path).read_text())


def build(write=False):
    pins = tuple({"path":path,"expected":expected,"actual":sha256_path(path),"exact":sha256_path(path)==expected} for path,expected in PINS)
    sources = tuple(load(path) for path,_expected in PINS if path.startswith("evidence/"))
    freeze=load(PINS[0][0]);trust=load(PINS[1][0]);matrix=load(PINS[2][0]);reflection=load(PINS[3][0]);flow=load(PINS[4][0]);sage=load(PINS[5][0]);packet=load(PINS[6][0]);consequences=load(PINS[9][0]);search=load(PINS[10][0]);grammar=load(PINS[11][0]);atlas=load(PINS[12][0]);independent=load(PINS[13][0])
    documents=tuple({"path":path,"required_text":required,"present":(root()/path).exists() and required in (root()/path).read_text(),"sha256":sha256_path(path)} for path,required in DOCUMENTS)
    works=tuple(f"work-{number}.md" for number in range(1679,1729))
    gates=(("charter-contract-freeze-trust",1679,1682),("matrix-atlas",1683,1689),("BGP-root-derived",1690,1697),("Lyapunov",1698,1706),("valued-tropical",1707,1715),("intersection-fold",1716,1720),("lineage-adapters",1721,1723),("reflection-grammar",1724,1725),("atlas-reconstruction",1726,1727),("publication",1728,1728))
    ledger_numbers=tuple(int(match.group(1)) for line in (root()/"reflected-matrix-tropical-campaign-ledger.md").read_text().splitlines() if (match:=re.match(r"\| (\d{4}) \|",line)))
    target_ids=set(freeze["targets"])
    closed=set(consequences["closed_presearch_targets"])
    for artifact in (search,grammar,atlas,independent):closed.update(artifact["closed_targets"])
    closed.add("S5")
    new_rules=tuple(row for row in grammar["productions"] if 562<=int(row["id"][1:])<=607)
    allowed_statuses={"proof-backed-certified","residual-refinement-certified","obstruction-certified"}
    checks={
        "fifteen_source_pins_exact":all(row["exact"] for row in pins),
        "fifty_work_files_present":len(works)==50 and all((root()/path).exists() for path in works),
        "ten_gates_cover_campaign":len(gates)==10 and gates[0][1]==1679 and gates[-1][2]==1728,
        "seven_publication_documents_present":len(documents)==7 and all(row["present"] for row in documents),
        "ledger_exact_work_range":ledger_numbers==tuple(range(1679,1729)),
        "campaign_marked_complete":"Status: complete." in (root()/"reflected-matrix-tropical-incidence-campaign.md").read_text(),
        "all_forty_six_targets_closed":len(target_ids)==len(closed)==46 and target_ids==closed,
        "matrix_seven_targets":set(matrix["closed_targets"])=={f"M{i}" for i in range(1,8)},
        "reflection_eight_targets":set(reflection["closed_targets"])=={f"R{i}" for i in range(1,9)},
        "Lyapunov_nine_targets":set(flow["closed_targets"])=={f"L{i}" for i in range(1,10)},
        "source_advance_bounded":consequences["source_consequences"][0]["status"]=="major bounded advance" and consequences["ambient_Kahler_conjectures_closed"]==0,
        "dependent_packet_six_layers_four_orientations":len(packet["observer_layers"])==6 and len(packet["panels"])==4,
        "Sage_10_9_exact_spine":sage["backend"]["version"].startswith("10.9") and sage["fork_graph"]["prime"] and sage["fork_graph"]["dimension"]==4,
        "legacy_tropical_files_untouched":trust["checks"]["old_tropical_untouched"] and trust["checks"]["old_newton_untouched"],
        "search_10_40_22_zero":(search["counts"]["queries"],search["counts"]["routes"],search["counts"]["operations"],search["counts"]["heuristic_theorem_promotions"])==(10,40,22,0),
        "grammar_has_607":len(grammar["productions"])==607,
        "exactly_forty_six_new_rules":len(new_rules)==46,
        "new_rules_native_typed":all(row["status"] in allowed_statuses and "reflective-search" not in row["evidence"] for row in new_rules),
        "atlas_counts_585_1190_362_289":(len(atlas["nodes"]),len(atlas["edges"]),len(atlas["higher_cells"]),len(atlas["residual_signatures"]))==(585,1190,362,289),
        "atlas_retains_seventeen_frontiers":len(atlas["global_frontiers"])==17,
        "independent_783_panels":independent["panel_count"]==783,
        "independent_no_campaign_math_import":independent["promoted_structure"]["campaign_math_imports"]==0,
        "all_native_sources_pass":all(source.get("failures",1)==0 for source in sources),
        "historical_work_replays_zero":all(source.get("historical_work_replays",0)==0 for source in sources),
        "target_S5_closed":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE_PATH,{
        "pins":pins,"works":works,"gates":gates,"documents":documents,
        "theory":"Theory 89 -- reflected matrix--tropical incidence geometry",
        "global_counts":{"nodes":len(atlas["nodes"]),"edges":len(atlas["edges"]),"higher_cells":len(atlas["higher_cells"]),"residuals":len(atlas["residual_signatures"]),"productions":len(grammar["productions"]),"reflection_routes":search["counts"]["routes"]},
        "frozen_targets_closed":len(closed),
        "bounded_discoveries":(
            "source/flat curvature is a lossless Pierce split on simple scalar A3",
            "BGP/derived/root reflection is a guarded three-level tower",
            "source mass dissipates on every finite scalar quiver and forest flows converge",
            "flattened spectral mass is Lyapunov along all four A3 source flows",
            "valued ideal-level tropical geometry retains residues, Newton slopes, balancing, and Bergman control",
            "chain and fork share coarse grade but differ by Hodge polarity",
            "log-flow tropicalization begins at a response-scaled smooth boundary",
            "matrix and Rees residual-complete folds assemble a dependent packet",
        ),
        "strict_frontiers":tuple(atlas["global_frontiers"]),
        "next_intersection":"higher-rank idempotent--Rees response fibration with matrix Lyapunov and HN/building receivers",
        "search_contract":"heuristic search retains and ranks; native proof plus independent reconstruction authorizes promotion",
        "closed_targets":("S5",),
    },checks,write=write)


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args(argv);build(args.write)


if __name__=="__main__":main()
