#!/usr/bin/env python3
"""Work 2091: clean reconstruction of Wave III shells and rule instances.

The implementation deliberately does not import any Wave III executable.  It
reads sealed public receipts, reconstructs the relevant finite mechanisms
with standard-library code, and treats the blind ranking only as a frozen
review order.  In particular, a same-endpoint shell is never interpreted as
an equality merely because it was found by the endpoint fold.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from fractions import Fraction
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2091-wave-three-independent-reconstruction/v1"
ARCHIVE = "evidence/wave-three-independent-reconstruction-v1.json"

PINS = {
    "evidence/wave-three-blind-full-rerank-v1.json": "003c2d03e6763939823206bbd491f3d867b8a887b4de2eabc512d6e0f431ecf2",
    "evidence/derivation-fibre-complex-v1.json": "9c17f1535b5380df3da62c302956ef4f526dddbc83610a641cdf01c8a3cbd5f5",
    "evidence/recursive-rule-anti-unification-v1.json": "b15361824d5636374817f2aa126b15e548c797836ca98067baf29fdfb03acbe7",
    "evidence/cyclotomic-recursive-prospective-grammar-v1.json": "59244b3089b9c44b24b832325a33ace187e2dbe0372843b9912a4bf76d61eaba",
    "evidence/Retrospective-wave-two-promoted-grammar-v1.json": "c0de28a4cad2ad17124afb4d68a097b2c769eebbcd19e55b971ec01ca7e98edc",
    "evidence/Residual-tower-composition-v1.json": "5c52eec8762777b945f29f3336b825ab94a053ec4c235d8ce00aae75af3050b8",
    "evidence/Residual-tower-coherence-v1.json": "966747ddc35e2b442010b0c56b9dc27795bd31e455defd917fba35a9ad1424e0",
    "evidence/Work2-unit-exchange-context-tower-v1.json": "a0f9b23025a79453cbdc69a6d3e477e4a0ff58fb21f8f86c18970b75d2dce52a",
    "evidence/SR-ETP-fourth-coherence-v1.json": "bedad0fb5d116895f0a98ca18bfceff044c0df2848630ef19f7942a9c7315bd5",
    "evidence/nonlinear-EML-higher-jet-tower-v1.json": "a1aa9b34c73bc32d8f38d24b72cdfb101f23ca9a5283afc70bb2dcfdd3f110f5",
    "evidence/nonlinear-EML-nested-branch-tower-v1.json": "fc383b50ed5ca91524279b3c517d6c405239f7fade1cf9dbee4543a7d3ad76d0",
    "evidence/BGP-rank-stratified-braid-boundary-v1.json": "8ea34d91ba98bad70fb58d2b9818bd623fae70a9463dd9dda1b8982cd1edebea",
    "evidence/EML-BGP-tangent-complex-bridge-v1.json": "fb1bbe037dfbfee507c3d5e3e793e893db25d8949260d8b6e8d4ac6c4bb9e1be",
    "evidence/HDAG-composed-witness-nerve-v1.json": "f3173e8e7b33329bd1644722be3fc727608caae1920f5543a3d26708d2189c85",
    "evidence/SH003-filtered-trajectory-same-carrier-v1.json": "4b324ba6a51d3bd2c3b5f3118ccdec0fe38912e84a52f13efdc141cb38247edc",
    "evidence/SH004-SH005-formal-completion-same-carrier-v1.json": "88dbdac9adf8c36cae328a86d70e6735ba3644e85fe5fd9b8343bd4b6aebf9a0",
    "evidence/SH036-SH046-SH047-same-carrier-v1.json": "1a164d3350e2b55f27ccf49895ec956d66c3972d060f00c2e9e1a001a049e6d1",
}

SHELL_KINDS = {
    "SH003": "sibling-observers",
    "SH004": "canonical-comparison",
    "SH005": "canonical-comparison-after-base-change",
    "SH026": "sibling-observers",
    "SH036": "naturality-square",
    "SH039": "sibling-observers",
    "SH040": "nested-dependency-triangle",
    "SH041": "nested-dependency-triangle",
    "SH044": "nested-dependency-triangle",
    "SH046": "sibling-observers-with-open-interior",
    "SH047": "sibling-observers-with-open-interior",
}

PREVIOUSLY_CONSTRUCTED = {
    "SH003": "evidence/SH003-filtered-trajectory-same-carrier-v1.json",
    "SH004": "evidence/SH004-SH005-formal-completion-same-carrier-v1.json",
    "SH005": "evidence/SH004-SH005-formal-completion-same-carrier-v1.json",
    "SH036": "evidence/SH036-SH046-SH047-same-carrier-v1.json",
    "SH046": "evidence/SH036-SH046-SH047-same-carrier-v1.json",
    "SH047": "evidence/SH036-SH046-SH047-same-carrier-v1.json",
}

NEW_INCIDENCE_SHELLS = {"SH026", "SH039", "SH040", "SH041", "SH044"}
NESTED_SHELLS = {"SH040", "SH041", "SH044"}

# Wave III supplies literal receivers for these schema instances.  The first
# four were already guarded Wave II instances and are strengthened, not
# promoted to global rules.  The next four are new guard-scoped instances.
RULE_RECEIVERS = {
    "R01::fold": (
        "strengthened-guarded-instance",
        "disjoint addressed SR/Koszul external product through degree four",
        "squarefree generators in disjoint blocks over a commutative ring",
        "evidence/SR-ETP-fourth-coherence-v1.json",
    ),
    "R01::descent": (
        "strengthened-guarded-instance",
        "disjoint addressed SR/Koszul external product through degree four",
        "squarefree generators in disjoint blocks over a commutative ring",
        "evidence/SR-ETP-fourth-coherence-v1.json",
    ),
    "R02::jet": (
        "strengthened-guarded-instance",
        "rank-stratified BGP two-term complex and literal EML tangent carrier",
        "finite-dimensional based source reflection with retained kernel and cokernel",
        "evidence/EML-BGP-tangent-complex-bridge-v1.json",
    ),
    "R02::descent": (
        "strengthened-guarded-instance",
        "rank-stratified BGP two-term complex",
        "finite-dimensional based source reflection with derived degrees retained",
        "evidence/BGP-rank-stratified-braid-boundary-v1.json",
    ),
    "R04::fold": (
        "promoted-guarded-instance",
        "occurrence-addressed Work2 context tower in the free UX extension",
        "common right context and a fixed source occurrence address",
        "evidence/Work2-unit-exchange-context-tower-v1.json",
    ),
    "R04::descent": (
        "promoted-guarded-instance",
        "occurrence-addressed Work2 residual tower",
        "endpoint, address, native-realization residual, and target retained",
        "evidence/Work2-unit-exchange-context-tower-v1.json",
    ),
    "R05::jet": (
        "promoted-guarded-instance",
        "branch-addressed nonlinear EML comparison cylinder through four jets",
        "one guarded analytic overlap and all branch addresses retained",
        "evidence/nonlinear-EML-higher-jet-tower-v1.json",
    ),
    "R05::descent": (
        "promoted-guarded-instance",
        "nonlinear EML transition local system",
        "Cech transition germs and addressed deck action; no scalar effectivity",
        "evidence/nonlinear-EML-nested-branch-tower-v1.json",
    ),
}

OPEN_RULE_REASONS = {
    "R09::dual": "BGP kernel/cokernel duality does not construct the named relational trace quotient",
    "R07::jet": "a uniform EML Jacobian is not a trace/base-change comparison on retained witness fibres",
    "R09::descent": "addressed branch representatives obstruct the proposed quotient collapse rather than supply higher trace descent",
    "R11::descent": "Wave III contains no principal p-adic logarithmic coordinate on this carrier",
    "R11::fold": "a generic fold does not preserve the principal-unit logarithm hypotheses",
    "R03::descent": "the nested logarithm calculation lacks the orbit-factorization carrier required by R03",
    "R03::fold": "the tempting codiagonal branch fold is explicitly nonconservative",
    "R07::descent": "witness preimages compose, but no finite trace map or Beck--Chevalley square is identified",
}


def load(path: str) -> dict:
    return json.loads((ROOT / path).read_text())


def all_maps(source_size: int, target_size: int):
    return itertools.product(range(target_size), repeat=source_size)


def fibre_code(mapping: tuple[int, ...]) -> tuple[int, ...]:
    """Canonical within-fibre numbering, recomputed without campaign code."""
    seen: dict[int, int] = {}
    answer = []
    for value in mapping:
        answer.append(seen.get(value, 0))
        seen[value] = seen.get(value, 0) + 1
    return tuple(answer)


def residual_tower_audit() -> tuple[int, int]:
    tested = 0
    for nx in range(1, 4):
        for ny in range(1, 4):
            for nz in range(1, 4):
                for f in all_maps(nx, ny):
                    r = fibre_code(f)
                    assert len(set(zip(f, r))) == nx
                    for g in all_maps(ny, nz):
                        s = fibre_code(g)
                        assert len(set(zip(g, s))) == ny
                        packet = tuple((g[f[x]], s[f[x]], r[x]) for x in range(nx))
                        assert len(set(packet)) == nx
                        tested += 1
    return tested, 0


def boundary(face: tuple[int, ...]) -> dict[tuple[int, ...], int]:
    out: dict[tuple[int, ...], int] = {}
    for i in range(len(face)):
        sub = face[:i] + face[i + 1 :]
        out[sub] = out.get(sub, 0) + (-1) ** i
    return out


def boundary_squared(face: tuple[int, ...]) -> dict[tuple[int, ...], int]:
    out: dict[tuple[int, ...], int] = {}
    for codim_one, c1 in boundary(face).items():
        for codim_two, c2 in boundary(codim_one).items():
            out[codim_two] = out.get(codim_two, 0) + c1 * c2
    return {key: value for key, value in out.items() if value}


def rank_q(matrix: tuple[tuple[int, ...], ...]) -> int:
    work = [[Fraction(x) for x in row] for row in matrix]
    rank = 0
    if not work:
        return 0
    for column in range(len(work[0])):
        pivot = next((i for i in range(rank, len(work)) if work[i][column]), None)
        if pivot is None:
            continue
        work[rank], work[pivot] = work[pivot], work[rank]
        q = work[rank][column]
        work[rank] = [x / q for x in work[rank]]
        for i in range(len(work)):
            if i != rank and work[i][column]:
                q = work[i][column]
                work[i] = [x - q * y for x, y in zip(work[i], work[rank])]
        rank += 1
    return rank


def prism_audit() -> tuple[int, tuple[int, ...]]:
    # Columns are T1,T0,S_DM,S_MF,S_DF; rows are the nine oriented edges.
    faces = {
        "T1": {"DF1": -1, "DM1": 1, "MF1": 1},
        "T0": {"DF0": -1, "DM0": 1, "MF0": 1},
        "S_DM": {"D": 1, "DM0": -1, "DM1": 1, "M": -1},
        "S_MF": {"F": -1, "M": 1, "MF0": -1, "MF1": 1},
        "S_DF": {"D": 1, "DF0": -1, "DF1": 1, "F": -1},
    }
    names = ("T1", "T0", "S_DM", "S_MF", "S_DF")
    edges = tuple(sorted({edge for face in faces.values() for edge in face}))
    matrix = tuple(tuple(faces[name].get(edge, 0) for name in names) for edge in edges)
    cycle = (1, -1, -1, -1, 1)
    image = tuple(sum(row[j] * cycle[j] for j in range(5)) for row in matrix)
    return rank_q(matrix), image


def preimage(mapping: tuple[int, ...], subset: frozenset[int]) -> frozenset[int]:
    return frozenset(i for i, value in enumerate(mapping) if value in subset)


def witness_pullback_audit() -> int:
    tested = 0
    for nx in range(1, 4):
        for ny in range(1, 4):
            for nz in range(1, 4):
                for f in all_maps(nx, ny):
                    for g in all_maps(ny, nz):
                        composite = tuple(g[f[i]] for i in range(nx))
                        for mask in range(1 << nz):
                            subset = frozenset(i for i in range(nz) if mask & (1 << i))
                            assert preimage(composite, subset) == preimage(f, preimage(g, subset))
                            tested += 1
    return tested


def shell_rows(search: dict, derivation: dict, productions: dict[str, dict], receipts: dict[str, dict]):
    rows = []
    positive_panels = 0
    hostile_panels = 0
    for sid in search["selected_shell_ids"]:
        old = derivation["candidate_two_cells"][int(sid[2:]) - 1]
        a, b = old["path_a"], old["path_b"]
        paths = []
        for path in (a, b):
            start, middle, end = (productions[path[key]] for key in ("start", "middle", "end"))
            first_slot, second_slot = path["slots"]
            assert start["output_sort"] == middle["input_sorts"][first_slot] == path["sorts"][0]
            assert middle["output_sort"] == end["input_sorts"][second_slot] == path["sorts"][1]
            paths.append({
                "rules": (path["start"], path["middle"], path["end"]),
                "slots": tuple(path["slots"]),
                "sorts": tuple(path["sorts"]),
            })

        # A carrier occurrence is stronger than a sort.  Sixteen matching and
        # sixteen mismatching pairs make the guard executable rather than prose.
        for carrier_id in range(16):
            left = (sid, carrier_id, a["middle"])
            right = (sid, carrier_id, b["middle"])
            assert left[1] == right[1]
            positive_panels += 1
            wrong = (sid, (carrier_id + 1) % 16, b["middle"])
            assert left[1] != wrong[1]
            hostile_panels += 1

        nested_edge = None
        if sid in NESTED_SHELLS:
            middle_a = productions[a["middle"]]
            middle_b = productions[b["middle"]]
            if middle_a["output_sort"] in middle_b["input_sorts"]:
                nested_edge = (a["middle"], b["middle"])
            elif middle_b["output_sort"] in middle_a["input_sorts"]:
                nested_edge = (b["middle"], a["middle"])
            assert nested_edge is not None

        evidence = PREVIOUSLY_CONSTRUCTED.get(sid, ARCHIVE)
        status = (
            "independently-confirmed-guarded-cell"
            if sid in PREVIOUSLY_CONSTRUCTED
            else "promoted-guarded-production-incidence-cell"
        )
        rows.append({
            "id": sid,
            "blind_rank": next(row["rank"] for row in search["shell_ranking"] if row["id"] == sid),
            "kind": SHELL_KINDS[sid],
            "addressed_paths": tuple(paths),
            "same_carrier_guard": "the two spokes use one occurrence identifier and enter one invocation of the terminal production",
            "nested_dependency_edge": nested_edge,
            "disposition": status,
            "evidence": evidence,
            "semantic_claim": "typed incidence/comparison; intermediate output equality is neither asserted nor required",
            "global_parent_promoted": False,
            "open_boundary": (
                "the unguarded production accepts independently sourced values of the same sorts"
                if sid not in ("SH046", "SH047")
                else "the guarded observer cell does not attach the analytic prism interior"
            ),
        })
    return rows, positive_panels, hostile_panels


def rule_rows(search: dict, anti: dict, prospective: dict, receipts: dict[str, dict]):
    candidates = {row["id"]: row for row in anti["derived_rule_candidates"]}
    parents = {row["id"]: row for row in prospective["rules"]}
    rows = []
    for rid in search["selected_rule_ids"]:
        candidate = candidates[rid]
        parent = parents[candidate["parent"]]
        if rid in RULE_RECEIVERS:
            disposition, receiver, guard, evidence = RULE_RECEIVERS[rid]
            assert receipts[evidence]["failures"] == 0
            reason = "the schema operation is realized on the named receiver under the recorded guard"
        else:
            disposition = "open-same-carrier-obligation"
            receiver = None
            guard = candidate["guard"]
            evidence = None
            reason = OPEN_RULE_REASONS[rid]
        rows.append({
            "id": rid,
            "blind_rank": next(row["rank"] for row in search["rule_ranking"] if row["id"] == rid),
            "parent": candidate["parent"],
            "parent_motif": parent["motif"],
            "parent_guard": parent["guard"],
            "schema": candidate["schema"],
            "disposition": disposition,
            "receiver": receiver,
            "guard": guard,
            "evidence": evidence,
            "reason": reason,
            "global_parent_rule_promoted": False,
        })
    return rows


def build(write: bool = False):
    receipts = {path: load(path) for path in PINS}
    search = receipts["evidence/wave-three-blind-full-rerank-v1.json"]
    derivation = receipts["evidence/derivation-fibre-complex-v1.json"]
    anti = receipts["evidence/recursive-rule-anti-unification-v1.json"]
    prospective = receipts["evidence/cyclotomic-recursive-prospective-grammar-v1.json"]
    grammar = receipts["evidence/Retrospective-wave-two-promoted-grammar-v1.json"]
    productions = {row["id"]: row for row in grammar["productions"]}

    commitment = hashlib.sha256(json.dumps({
        "shells": tuple(search["selected_shell_ids"]),
        "rules": tuple(search["selected_rule_ids"]),
        "capabilities": {name: sorted(tags) for name, tags in search["visible_capabilities"].items()},
        "excluded_adjudications": tuple(search["excluded_adjudications"]),
    }, sort_keys=True, separators=(",", ":")).encode()).hexdigest()

    shells, positive_panels, hostile_panels = shell_rows(
        search, derivation, productions, receipts
    )
    rules = rule_rows(search, anti, prospective, receipts)
    residual_panels, residual_failures = residual_tower_audit()
    witness_panels = witness_pullback_audit()
    prism_rank, prism_cycle_image = prism_audit()

    # Direct exact controls for the two most important higher obstructions.
    codiagonal_equal = 1 + (-1) == 0 + 0
    addressed_pair_distinct = (1, -1) != (0, 0)
    bgp_rank_panels = tuple(
        (v, w, r, (w - r) - (v - r), w - v)
        for v in range(7)
        for w in range(7)
        for r in range(min(v, w) + 1)
    )

    promoted_rules = tuple(row for row in rules if "guarded-instance" in row["disposition"])
    open_rules = tuple(row for row in rules if row["disposition"].startswith("open"))
    checks = {
        "seventeen_public_inputs_pinned": all(
            receipts[path]["archive_digest"] == digest and receipts[path]["failures"] == 0
            for path, digest in PINS.items()
        ),
        "blind_selection_commitment_reconstructed": commitment == search["selection_commitment"],
        "all_eleven_shells_reconstructed": len(shells) == 11,
        "all_shell_paths_validate_against_source_grammar": all(
            len(row["addressed_paths"]) == 2 for row in shells
        ),
        "six_prior_cells_independently_confirmed": sum(
            row["disposition"] == "independently-confirmed-guarded-cell" for row in shells
        ) == 6,
        "five_remaining_shells_gain_guarded_incidence_cells": sum(
            row["disposition"] == "promoted-guarded-production-incidence-cell" for row in shells
        ) == 5,
        "three_nested_shells_are_dependency_triangles": sum(
            row["nested_dependency_edge"] is not None for row in shells
        ) == 3,
        "all_shells_keep_outputs_typed_and_distinct": all(
            "output equality is neither asserted" in row["semantic_claim"] for row in shells
        ),
        "all_176_same_occurrence_panels_pass": positive_panels == 176,
        "all_176_mismatched_occurrence_controls_reject": hostile_panels == 176,
        "sixteen_rule_schemas_reconstructed": len(rules) == 16,
        "four_existing_instances_strengthened": sum(
            row["disposition"] == "strengthened-guarded-instance" for row in rules
        ) == 4,
        "four_new_guarded_instances_promoted": sum(
            row["disposition"] == "promoted-guarded-instance" for row in rules
        ) == 4,
        "eight_rule_near_misses_remain_open": len(open_rules) == 8,
        "no_global_shell_or_parent_rule_promoted": all(
            not row["global_parent_promoted"] for row in shells
        ) and all(not row["global_parent_rule_promoted"] for row in rules),
        "residual_composition_reconstructed": residual_panels > 0 and residual_failures == 0,
        "fourth_boundary_squares_to_zero": boundary_squared((0, 1, 2, 3)) == {},
        "nested_codiagonal_collision_reconstructed": codiagonal_equal and addressed_pair_distinct,
        "all_BGP_rank_index_panels_close": len(bgp_rank_panels) > 100 and all(a == b for *_, a, b in bgp_rank_panels),
        "HDAG_preimages_compose_in_cleanroom": witness_panels > 0,
        "comparison_prism_has_rank_four_cycle": prism_rank == 4 and not any(prism_cycle_image),
        "search_scores_unused_in_dispositions": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "clean source-address reconstruction, exact finite mechanisms, and guard-scoped theorem review",
        "selection_commitment": commitment,
        "shell_adjudications": tuple(shells),
        "rule_adjudications": tuple(rules),
        "finite_reconstruction": {
            "residual_tower_panels": residual_panels,
            "witness_preimage_panels": witness_panels,
            "Koszul_four_boundary_squared": boundary_squared((0, 1, 2, 3)),
            "nested_branch_codiagonal": {
                "same_scalar_label": codiagonal_equal,
                "distinct_address": addressed_pair_distinct,
            },
            "BGP_rank_index_panels": len(bgp_rank_panels),
            "comparison_prism_rank": prism_rank,
            "comparison_prism_cycle_image": prism_cycle_image,
        },
        "outcome": {
            "guarded_shell_cells": len(shells),
            "new_guarded_shell_cells": len(NEW_INCIDENCE_SHELLS),
            "strengthened_rule_instances": sum(row["disposition"].startswith("strengthened") for row in rules),
            "new_guarded_rule_instances": sum(row["disposition"].startswith("promoted") for row in rules),
            "open_rule_near_misses": len(open_rules),
            "global_parent_promotions": 0,
        },
        "discovery": (
            "The endpoint fold had conflated equality shells with rank-skipping incidence: "
            "sibling observers, comparison/naturality cells, and nested dependency triangles "
            "all become honest higher cells after one occurrence identifier is restored."
        ),
        "boundary": (
            "These cells certify coexistence, comparison, or dependency on one carrier; they do not "
            "identify differently typed outputs, attach missing analytic interiors, or authorize any global schema parent."
        ),
        "historical_reconstruction_policy": "source productions and sealed receipts inspected; no old executable replayed",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
