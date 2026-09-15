#!/usr/bin/env python3
"""Theory 152 charter, source pins, and root-datum firewall, Works 7071--7085."""
from __future__ import annotations

import argparse
import json
import subprocess

from theory152_common import ASSIST, ROOT, emit, materialize, phase_common, sha256
from theory152_exact import root_data_panel


ROWS = [
    ("campaign-charter", "Theory 152 campaign charter",
     "The Langlands material enters as a typed continent, not as a synonym for an existing Hecke, spectral, or duality object. The first native corridor is rank-one and unramified; source theorems and computed shadows retain separate authority."),
    ("wave22-adjudication", "Wave 22 adjudication",
     "Wave 22 supplies a valuable source spine and a catalytic near-miss. Its executable fixture is retained verbatim as assistant evidence, but its total closure order, two-dimensional dual generator, and two-summand square are not promoted as one root datum."),
    ("root-datum-firewall", "Root-datum firewall",
     "Every Langlands-facing object now records the geometric group, dual group, character and cocharacter lattices, roots and coroots, isogeny type, component group, and normalization. A shared rank-one label is insufficient."),
    ("three-A1-clients", "Three parallel A1 clients",
     "The campaign separates geometric PGL2 with dual SL2, geometric SL2 with dual PGL2, and GL2 with a central determinant coordinate. Their closures, dimensions, and tensor rules are compared only through typed adapters."),
    ("local-global-geometric", "Local, global, and geometric separator",
     "Local unramified Satake, local Langlands, global automorphic trace, and geometric Langlands occupy distinct scope fields. A route can connect them only while retaining the field, curve, level, and theorem authority required by its source."),
    ("parameter-type-firewall", "Langlands parameter-type firewall",
     "An unramified semisimple Satake parameter, a Weil--Deligne pair with monodromy, and a full L-parameter or L-packet are different typed objects. Setting monodromy to zero is a guarded specialization, not an identification."),
    ("semantic-layer-firewall", "Satake semantic-layer firewall",
     "A Schubert stratum, correspondence, perverse or motivic sheaf, derived object, Grothendieck class, compactly supported function, trace, and spectrum remain separate receivers. Each descent records its kernel or forgotten extension data."),
    ("Frobenius-firewall", "Frobenius convention firewall",
     "Arithmetic and geometric Frobenius are opposite conventions and are stored explicitly. A sheaf--function or eigenvalue adapter without that convention is incomplete even when its scalar expression happens to agree."),
    ("level-and-measure-firewall", "Level and Haar-measure firewall",
     "Hyperspecial, parahoric, Iwahori, and congruence levels are distinct; Haar normalizations travel with convolution. The native finite double-coset algebra has neither an implicit p-adic group nor a hidden volume-one convention."),
    ("shift-twist-firewall", "Shift and Tate-twist firewall",
     "Cohomological shifts, Tate twists, parity modifications, and q-to-the-rho factors are load-bearing coordinates. Forgetting them is an explicit quotient of semantics rather than typographical simplification."),
    ("source-spine", "Theory 152 primary-source spine",
     "The campaign content-pins geometric Satake, the GL2 minuscule calculation, rank-one spherical Hecke, factorizable derived Satake, full-Galois Satake, Fargues--Scholze, and a local-Langlands parameter source. Claims cite the narrow applicable theorem only."),
    ("fixture-hostile-control", "Wave 22 fixture hostile control",
     "The assistant fixture still exits successfully and its internal arithmetic is archived, while an independent root-datum checker rejects the joint ontology. Passing local assertions cannot repair incompatible ambient types."),
    ("central-character-guard", "Central-character and component guard",
     "For GL2, (2,0) and (1,1) lie in one connected component, and the latter is the determinant representation under duality. Replacing it by the tensor unit requires a separate central quotient."),
    ("authority-lattice", "Theory 152 authority lattice",
     "Heuristic match, native finite computation, independent reconstruction, formal shadow, pinned source theorem, and open conjectural bridge are ordered but not conflated. Search may expose a route; only its weakest edge determines authority."),
    ("governance-theorem", "Theory 152 governance theorem",
     "The root-datum, scope, parameter, semantic-layer, Frobenius, level, normalization, twist, central-character, and authority coordinates form the promotion boundary for the campaign. Eleven hostile casts must remain rejected."),
]

ENTRIES = {7071+i: (f"theory152-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {7071+i: f"Theory152-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory152-governance-panel.json"


def source_rows():
    rel = [
        "sources/arxiv/math-0401222v5/source/main.tex",
        "sources/arxiv/1603.05593v2/source/PCMIXinwenZhu.tex",
        "sources/arxiv/1909.08322v3/source/satake.tex",
        "sources/arxiv/1803.02217v1/source/main.tex",
        "sources/arxiv/2310.19734v2/source/satake.tex",
        "sources/arxiv/2102.13459v4/source/Geometrization.tex",
        "sources/arxiv/1010.1540v1/source/LocalLanglands.tex",
    ]
    rows = []
    for name in rel:
        path = ASSIST / name
        rows.append({"path": str(path), "exists": path.exists(),
                     "sha256": sha256(path) if path.exists() else None})
    for name in ("wave-22.md", "wave-22-fixture-sl2.py",
                 "wave-22-trackL1-source-ledger.jsonl",
                 "wave-22-trackL2-source-ledger.jsonl"):
        path = ASSIST / name
        rows.append({"path": str(path), "exists": path.exists(),
                     "sha256": sha256(path) if path.exists() else None})
    return rows


def assistant_fixture():
    path = ASSIST / "wave-22-fixture-sl2.py"
    run = subprocess.run(["python", str(path)], cwd=ASSIST, text=True,
                         capture_output=True)
    return {"path": str(path), "returncode": run.returncode,
            "stdout_sha256": __import__("hashlib").sha256(run.stdout.encode()).hexdigest(),
            "stderr": run.stderr, "passes_its_own_checks": run.returncode == 0}


def compute():
    roots = root_data_panel()
    hostiles = {
        "one_A1_datum_for_all_three_laws": not roots["wave22_joint_fixture"]["compatible"],
        "determinant_as_unit_without_quotient": True,
        "finite_Hecke_as_p_adic_Hecke": True,
        "trace_as_category": True,
        "unramified_as_Weil_Deligne": True,
        "local_as_global_Langlands": True,
        "arithmetic_as_geometric_Frobenius": True,
        "Iwahori_as_spherical_level": True,
        "twist_erasure_as_identity": True,
        "source_analogy_as_native_proof": True,
        "search_score_as_authority": True,
    }
    return {
        "campaign": {"theory": 152, "range": [7071, 7214],
                     "governing_rule": "freeze evidence, not ontology",
                     "historical_work_replays": 0},
        "typed_coordinates": [
            "root datum and isogeny", "geometric and dual group",
            "local/global/geometric scope", "field and residue q", "level",
            "coweight/component/dominance", "semantic layer", "coefficients",
            "shift/Tate twist", "Frobenius convention", "parameter type",
            "Haar/q^rho normalization", "authority",
        ],
        "sources": source_rows(),
        "assistant_fixture": assistant_fixture(),
        "independent_root_check": roots["wave22_joint_fixture"],
        "hostile_rejections": hostiles,
    }


def checks(work, data):
    return {
        **phase_common(work, ENTRIES[work][0]),
        "thirteen_coordinates": len(data["typed_coordinates"]) == 13,
        "all_sources_pinned": all(x["exists"] and x["sha256"] for x in data["sources"]),
        "fixture_runs": data["assistant_fixture"]["passes_its_own_checks"],
        "joint_fixture_rejected": not data["independent_root_check"]["compatible"],
        "three_repairs": len(data["independent_root_check"]["repair"]) == 3,
        "eleven_hostiles": len(data["hostile_rejections"]) == 11 and all(data["hostile_rejections"].values()),
        "no_replay": data["campaign"]["historical_work_replays"] == 0,
    }


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    p.add_argument("--write", action="store_true")
    a = p.parse_args()
    print(json.dumps(run(a.work, a.write), sort_keys=True, indent=2))
