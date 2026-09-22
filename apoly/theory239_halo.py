#!/usr/bin/env python3
"""Condition the four-client blind benchmark halo on Theory239 evidence."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory239_common import ROOT, finalize_panel, seal, write_json


HODGE_GAINS = {
    "HODGE-CYCLE-CLASS-PASSAGE": {
        "conditioned_status": "strict-restricted-family-advance",
        "authority": "mixed exact/source; restricted split-family scope",
        "gain": "The same-object Q(2) cycle-class map, its rank-343 image, and S8^3-equivariant family descent are explicit on the separated-variable octic subvariation.",
        "remaining": "No cycle producer or surjectivity theorem exists for an arbitrary selected rational Hodge class outside the restricted split family.",
    },
    "HODGE-GLOBAL-CYCLE-SPAN": {
        "conditioned_status": "strict-obstruction-sharpening",
        "authority": "finite exact negative theorem; literal-plane scope",
        "gain": "The exact codimension-at-least-36 incidence wall proves that the 512 literal plane supports cannot deform into generic octic directions.",
        "remaining": "A new effective codimension-two cycle, proper correspondence, or different Hodge-locus mechanism beyond literal planes is still required.",
    },
    "HODGE-FILTERED-PERIOD": {
        "conditioned_status": "strict-restricted-family-advance",
        "authority": "mixed exact/source; restricted split-family scope",
        "gain": "The Tate-normalized Betti/de Rham comparison commutes on all 343 named relative cycles and descends equivariantly on the smooth split family.",
        "remaining": "Filtered nearby/limiting comparison through collisions and an arbitrary-class receiver remain open.",
    },
}


OTHER_CLIENTS = {
    "categorical-kahler": {
        "conditioned_status": "unchanged-open",
        "receipt": "Blind sentinel found no typed Theory239 trigger; Hodge source methods were not recast as proofs of the five categorical Kahler conjectures.",
        "reopening": "A same-carrier categorical cycle-class or filtered comparison adapter would justify a deep pass.",
    },
    "discrete-lie": {
        "conditioned_status": "unchanged-open",
        "receipt": "Blind sentinel found no discrete-Lie obligation changed; S8^3 monodromy is used only inside the split-octic family and is not a lattice/building globalization theorem.",
        "reopening": "A typed building, Cartan, or action-groupoid interface into the Hodge family would justify a deep pass.",
    },
    "condensed-perfectoid": {
        "conditioned_status": "unchanged-open",
        "receipt": "Blind sentinel found no condensed or perfectoid comparison output; coefficient-completion sources remained guards rather than receivers.",
        "reopening": "A finite-free condensed comparison or native perfectoid realization on the same Hodge object would justify a deep pass.",
    },
}


def render(result):
    lines = [
        "# Theory 239 conditioned benchmark halo",
        "",
        "Theory239 was a Hodge-centered detour. It made three strict but bounded Hodge advances and no hard benchmark discharge. The other three recurring clients received blind sentinels and compact no-change receipts.",
        "",
        "## Classical Hodge",
        "",
        "| Obligation | Status | Remaining debt |",
        "|---|---|---|",
    ]
    hodge = result["clients"][0]
    for row in hodge["obligations"]:
        lines.append(f"| `{row['id']}` | {row['conditioned_status']} | {row['remaining']} |")
    lines.extend(["", "## Other standing clients", ""])
    for client in result["clients"][1:]:
        lines.append(f"- **{client['client']} — {client['conditioned_status']}.** {client['receipt']}")
    lines.extend([
        "",
        "## Verdict",
        "",
        "The split-octic cycle sub-VHS and filtered period square are now mixed exact/source restricted-family bridges; the literal-plane wall is an exact negative theorem. The missing global effective-cycle mechanism, relative Chow specialization, and limiting comparison prevent a classical-Hodge discharge. Automatic promotions: 0.",
        "",
    ])
    return "\n".join(lines)


def build(write=False):
    blind = json.loads((ROOT / "theory239-blind.json").read_text())
    bridge = json.loads((ROOT / "theory239-hodge-bridge.json").read_text())
    adjudication = json.loads((ROOT / "theory239-adjudication.json").read_text())

    hodge_rows = []
    for row in blind["obligations"]:
        gain = HODGE_GAINS[row["id"]]
        hodge_rows.append({
            **row,
            **gain,
            "hard_discharge": False,
        })

    clients = [{
        "client": "classical-hodge",
        "conditioned_status": "strict-bounded-advance",
        "obligations": hodge_rows,
        "orthogonal_control": "Bl_{P1}(P3) realizes the three interfaces on a Tate object but does not widen the octic or universal claim",
        "hard_discharges": 0,
    }]
    for client in blind["other_benchmark_sentinels"]:
        clients.append({
            "client": client,
            **OTHER_CLIENTS[client],
            "deep_attack": False,
            "hard_discharges": 0,
        })

    result = seal({
        "schema": "Theory239-conditioned-four-client-benchmark-halo-v1",
        "blind_parent": blind["digest"],
        "bridge_parent": bridge["digest"],
        "adjudication_parent": adjudication["digest"],
        "clients": clients,
        "client_status_counts": dict(Counter(client["conditioned_status"] for client in clients)),
        "deep_trigger_outcomes": [
            {
                "trigger": "FAMILY-VHS",
                "outcome": "successful restricted rank-343 horizontal algebraic sub-VHS with unordered S8^3 descent",
                "remaining": "arbitrary-class receiver and global cycle manufacture",
            },
            {
                "trigger": "FILTERED-PERIOD-ON-NAMED-CYCLES",
                "outcome": "successful generatorwise Tate-normalized Betti/de Rham comparison on the smooth split family",
                "remaining": "nearby/limiting comparison across collisions",
            },
            {
                "trigger": "WALL-EFFECTIVITY",
                "outcome": "exact negative result: literal planes meet a codimension-at-least-36 wall",
                "remaining": "proper relative correspondence or new effective cycle mechanism",
            },
        ],
        "hard_discharges": 0,
        "automatic_promotions": 0,
        "verdict": "three strict but restricted Hodge gains; zero universal discharges; other three recurring clients unchanged",
    })
    bridge_delta = {row["id"]: row for row in bridge["obligation_delta"]}
    checks = {
        "four_standing_clients_present": len(clients) == 4 and {row["client"] for row in clients} == {"classical-hodge", *OTHER_CLIENTS},
        "three_hodge_obligations_retained": len(hodge_rows) == 3 and {row["id"] for row in hodge_rows} == set(HODGE_GAINS),
        "bridge_statuses_preserved": all(row["conditioned_status"] == bridge_delta[row["id"]]["status"] for row in hodge_rows),
        "all_hodge_scope_bounded": all(
            "restricted" in row["authority"] or "literal-plane" in row["authority"] for row in hodge_rows
        ),
        "cycle_passage_not_universal": "arbitrary selected rational Hodge class" in HODGE_GAINS["HODGE-CYCLE-CLASS-PASSAGE"]["remaining"],
        "plane_wall_not_all_cycles": "beyond literal planes" in HODGE_GAINS["HODGE-GLOBAL-CYCLE-SPAN"]["remaining"],
        "nearby_period_remains_open": "nearby/limiting" in HODGE_GAINS["HODGE-FILTERED-PERIOD"]["remaining"],
        "other_three_are_compact_no_change": all(client["conditioned_status"] == "unchanged-open" and not client["deep_attack"] for client in clients[1:]),
        "all_other_receipts_have_reopening": all(client["receipt"] and client["reopening"] for client in clients[1:]),
        "adjudication_has_no_hard_discharge": adjudication["benchmark_hard_discharges"] == 0,
        "hard_discharges_zero": result["hard_discharges"] == 0 and all(client["hard_discharges"] == 0 for client in clients),
        "automatic_promotions_zero": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory239-halo-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory239-halo.json", result)
        write_json(ROOT / "theory239-halo-computation-panel.json", panel)
        (ROOT / "theory239-halo.md").write_text(render(result))
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "clients": len(result["clients"]),
        "status_counts": result["client_status_counts"],
        "hard_discharges": result["hard_discharges"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))
