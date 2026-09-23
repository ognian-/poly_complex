#!/usr/bin/env python3
"""Theory253 bounded, source-scoped feedback after the frozen negative preprobe.

The finite spectral calibration is inherited from Theory218, not a first-origin
answer to Q253-B.  Goal elaboration is advisory; only an explicit exact probe
adds the finite intermediate.  Nothing here constructs a contour-residue map.
"""
from __future__ import annotations

from copy import deepcopy
from fractions import Fraction
from itertools import product
import json
from math import prod
from pathlib import Path
from time import perf_counter_ns

from federated_atlas import sha_file
from mechanism_discovery import (
    append_guard_certificate, append_probe, certificate_applies, digest,
    validate_state,
)
from mechanism_runtime import callback_adapter, contract_adapter, feedback_round, run_round
from theory253_search import research_state
from theory253_mellin_probe import finite_atomic_packet
from theory218_spectral import atomic_packet
from theory241_common import valid_digest


ROOT = Path(__file__).resolve().parents[1]
PREPROBE = "theory253-global-search-preprobe.json"
PREPROBE_EXPECTED_SHA256 = "c6c347d922677b70532494ab17fdc722a4c84171586daf3ac58e0fe765c2715a"
FREEZE = "theory253-prospective-freeze.json"
LIBRARY = "theory251-techniques-v2.json"
SOURCE = "theory218-spectral.json"
SOURCE_EXPECTED_SHA256 = "e033ff005256a7851db77dd22201cac891c49ca4c8856b5cc8a54a3f40d7b297"
SOURCE_CONSTRUCTOR = "apoly/theory218_spectral.py"
SOURCE_CONSTRUCTOR_EXPECTED_SHA256 = "12ad2d3697198e060a262a3be276b5a30e4b013a3a88eabbe04ae3c8df0bdd8c"
MANUAL_RECEIVER = "theory253-mellin-probe.md"
MANUAL_CHECKER = "apoly/theory253_mellin_probe.py"
CONTRACT_ID = "spectral.finite-fox-sectorization.v1"


def pinned_inputs(root: Path = ROOT) -> tuple[dict, dict, list[dict]]:
    """Refuse a silently changed preprobe, source slice, or indexed baseline."""
    root = Path(root)
    if sha_file(root / PREPROBE) != PREPROBE_EXPECTED_SHA256:
        raise ValueError("frozen preprobe bytes changed")
    pre = json.loads((root / PREPROBE).read_text())
    freeze = json.loads((root / FREEZE).read_text())
    library = json.loads((root / LIBRARY).read_text())["contracts"]
    if pre["schema"] != "Theory253-global-search-preprobe-v1":
        raise ValueError("unexpected preprobe schema")
    if pre["freeze_sha256"] != sha_file(root / FREEZE):
        raise ValueError("prospective freeze changed after preprobe")
    if pre["code_sha256"] != sha_file(root / "apoly/theory253_search.py"):
        raise ValueError("preprobe search code changed")
    if pre["coverage"]["pins"]["reviewed_library_sha256"] != sha_file(root / LIBRARY):
        raise ValueError("reviewed contracts changed after preprobe")
    for key, path in (("atlas_manifest_sha256", "atlas-deltas/theory252/atlas/manifest.json"),
                      ("grammar_manifest_sha256", "atlas-deltas/theory252/grammar-manifest.json"),
                      ("coordinate_meta_sha256", "theory252-coordinate-delta.json")):
        if pre["coverage"]["pins"][key] != sha_file(root / path):
            raise ValueError(f"indexed baseline changed: {key}")
    if pre["automatic_promotions"] or not freeze["frozen_before_probe"]:
        raise ValueError("invalid nonpromoting freeze")
    if {q["id"] for q in pre["questions"]} != {q["id"] for q in freeze["questions"]}:
        raise ValueError("preprobe questions changed")
    return pre, freeze, library


def _role_domain(spec: dict, objects: dict) -> tuple[list[str], list[dict]]:
    valid, incompatible = [], []
    for oid, obj in objects.items():
        # The frozen source/target slots are typed requests, not supplied
        # mathematical objects or a native map producer.
        if obj.get("category") in {"supplied-source", "desired-target"} and (
            spec.get("category") != obj.get("category")
        ):
            continue
        if spec.get("sorts") and obj.get("sort") not in spec["sorts"]:
            continue
        if spec.get("category") and obj.get("category") != spec["category"]:
            continue
        wrong = [(axis, obj.get("axes", {}).get(axis), value)
                 for axis, value in spec.get("axes", {}).items()
                 if obj.get("axes", {}).get(axis) not in (None, value)]
        if wrong:
            incompatible.append({"object": oid, "axis_conflicts": wrong})
        else:
            valid.append(oid)
    return valid, incompatible


def elaborate_goals(state: dict, contracts: list[dict], *, binding_cap: int = 64,
                    card_cap: int = 16) -> dict:
    """Expose one missing role/relation, never coerce a supplied mismatch.

    An exact sort or a non-generic category must anchor a card.  This is a
    bounded relational *question* enumerator, not a constructor executor.
    """
    validate_state(state)
    if binding_cap < 1 or card_cap < 1:
        raise ValueError("positive elaboration caps required")
    cards, rejections = [], []
    examined = 0
    losses = {"binding_cap": 0, "card_cap": 0, "unanchored": 0,
              "too_many_holes": 0}
    facts = {tuple(row) for row in state["relations"]}
    for contract in contracts:
        roles = list(contract["roles"])
        domains = {}
        anchored = False
        excluded = {}
        for role, spec in contract["roles"].items():
            valid, wrong = _role_domain(spec, state["objects"])
            domains[role] = valid if valid else [None]
            if wrong:
                excluded[role] = wrong
                rejections.extend({"contract": contract["id"], "role": role,
                                   "reason": "hard-axis-mismatch", **item}
                                  for item in wrong)
            anchored |= bool(valid) and (bool(spec.get("sorts")) or
                                            spec.get("category") not in
                                            (None, "supplied-source", "desired-target"))
        if not anchored:
            losses["unanchored"] += 1
            continue
        total_bindings = prod(len(domains[role]) for role in roles)
        for number, choice in enumerate(product(*(domains[role] for role in roles))):
            if number >= binding_cap:
                losses["binding_cap"] += total_bindings - binding_cap
                break
            examined += 1
            bindings = dict(zip(roles, choice))
            present = [oid for oid in choice if oid is not None]
            if len(present) != len(set(present)):
                continue
            missing = [role for role, oid in bindings.items() if oid is None]
            if len(missing) > 1 or not present:
                losses["too_many_holes"] += 1
                continue
            hard = []
            axis_debt = []
            for left, right, axis in contract.get("axis_equalities", ()):
                a, b = bindings[left], bindings[right]
                if a is None or b is None:
                    axis_debt.append(f"unbound-axis:{axis}:{left}:{right}")
                    continue
                av = state["objects"][a].get("axes", {}).get(axis)
                bv = state["objects"][b].get("axes", {}).get(axis)
                if av is not None and bv is not None and av != bv:
                    hard.append(f"{axis}:{av}!={bv}")
                elif av is None or bv is None:
                    axis_debt.append(f"unknown-axis:{axis}:{left}:{right}")
            if hard:
                rejections.append({"contract": contract["id"],
                                   "reason": "hard-axis-mismatch",
                                   "bindings": bindings, "detail": hard})
                continue
            if any(state["guards"].get(guard) == "refuted"
                   for guard in contract["required_guards"]):
                rejections.append({"contract": contract["id"],
                                   "reason": "hard-guard-refuted", "bindings": bindings})
                continue
            goals = []
            matched = []
            for kind, left, right in contract["relations"]:
                triple = (kind, bindings[left], bindings[right])
                (matched if None not in triple and triple in facts else goals).append(triple)
            if not missing and not goals:
                continue  # Existing fully matched contracts belong to contract_adapter.
            if len(goals) > 1:
                losses["too_many_holes"] += 1
                continue
            # A wholly absent relation between two unrelated objects is not
            # evidence of a link.  Require an actual matched relation or one
            # missing typed role with a named relational goal.
            if not missing and not matched:
                continue
            debt = [g for g in contract["required_guards"]
                    if state["guards"].get(g) != "certified"]
            card = {
                "id": (f"goal:{contract['id']}:"
                       f"{'|'.join(str(x) for x in choice)}:"
                       f"{digest((state['id'], contract['id'], bindings, goals))[:8]}"),
                "family": contract["family"], "lineage": contract["source"].get("lineage"),
                "contract_id": contract["id"], "bindings": bindings,
                "missing_roles": missing, "relation_goals": [list(row) for row in goals],
                "type_debt": axis_debt, "guard_debt": debt,
                "rejected_supplied_producers": excluded,
                "source": contract["source"], "cheapest_test": contract["cheapest_test"],
                "authority": "source-reviewed relational goal; proposal-only",
            }
            cards.append(card)
    cards.sort(key=lambda row: (len(row["missing_roles"]) + len(row["relation_goals"]),
                                len(row["guard_debt"]),
                                row["source"]["path"] not in state.get("source_versions", {}),
                                row["contract_id"],
                                tuple(str(row["bindings"][role]) for role in sorted(row["bindings"]))))
    # Same contract and binding may have a different ordered route: no family
    # deduplication here; the runtime portfolio is a separate review cap.
    retained = cards[:card_cap]
    losses["card_cap"] = len(cards) - len(retained)
    return {"candidates": retained, "partials": [], "rejections": rejections,
            "spent": {"binding_trials": examined, "exact_checker_calls": 0},
            "visibility": {"eligible_goal_cards": len(cards), "retained": len(retained),
                           "losses": losses},
            "authority": "proposal-only"}


def goal_adapter(contracts: list[dict], source_digest: str):
    return callback_adapter("relational-goal-elaboration", "abductive-question",
                            source_digest, {"objects", "relations", "guards",
                                            "source_versions", "maps"},
                            lambda state: elaborate_goals(state, contracts))


def _atoms(packet: dict) -> list[list[str]]:
    return [[str(atom["weight"]), str(atom["eigenvalue"])]
            for atom in packet["atoms"]]


def register_source_calibration(state: dict, preprobe_card: dict,
                                source: dict, source_sha: str) -> dict:
    """A source-scoped ProbeOutcome: no native question is answered."""
    if len(source["packets"]) < 2 or source.get("automatic_promotions"):
        raise ValueError("finite calibration source malformed")
    a, b = source["packets"][:2]
    if (a["id"], b["id"]) != ("A", "B"):
        raise ValueError("expected pinned A/B calibration packets")
    objects = {
        f"theory218_{packet['id']}": {
            "sort": "FiniteTraceSpectrum", "category": "spectral-measure",
            "axes": {"coefficient": "Q", "receiver": "Theory218 finite atomic calibration"},
            "data": {"atoms": _atoms(packet)},
            "source_scope": SOURCE,
        } for packet in (a, b)
    }
    event = {
        "id": "Q253-B-source-calibration", "candidate_id": preprobe_card["id"],
        "outcome": "narrowed-hypothesis",
        "evidence": f"{SOURCE} sha256={source_sha}; source-scoped A/B, not the frozen receiver",
        "new_objects": objects,
        "new_relations": [["same_coarse_observer", "theory218_A", "theory218_B"]],
        "source_version_updates": {SOURCE: source_sha},
    }
    return append_probe(state, event)


def finite_spectral_probe(source: dict) -> dict:
    """One exact batched receiver-local request, independently reconstructed."""
    results = {}
    for packet in source["packets"][:2]:
        atoms = [(Fraction(weight), Fraction(eigenvalue))
                 for weight, eigenvalue in _atoms(packet)]
        if any(weight < 0 or eigenvalue < 0 for weight, eigenvalue in atoms):
            raise ValueError("negative trace weight or eigenvalue")
        zero = sum((w for w, e in atoms if e == 0), Fraction(0))
        positive = [(w, e) for w, e in atoms if e > 0]
        pos_mass = sum((w for w, _ in positive), Fraction(0))
        first = sum((w * e for w, e in positive), Fraction(0))
        sectors = [[str(w), str(e)] for w, e in positive]
        if (str(zero), str(pos_mass), str(first)) != (
            packet["zero_mass"], packet["positive_mass"], packet["power_moments"]["1"]
        ):
            raise ValueError("source packet and independent arithmetic disagree")
        if sectors != [[row["coefficient"], row["scale"]] for row in packet["fox_sectors"]]:
            raise ValueError("source sector list dropped an atom or multiplicity")
        results[packet["id"]] = {"zero_mass": str(zero),
                                 "positive_mass": str(pos_mass),
                                 "first_positive_moment": str(first),
                                 "ordered_sectors": sectors}
    if not (results["A"]["zero_mass"] == results["B"]["zero_mass"] and
            results["A"]["positive_mass"] == results["B"]["positive_mass"] and
            results["A"]["first_positive_moment"] != results["B"]["first_positive_moment"]):
        raise ValueError("hostile coarse collision was not reconstructed")
    return {"packets": results, "checker": "Fraction finite atomic reconstruction",
            "authority": "exact only for supplied Theory218 finite packets"}


def verify_source_calibration(source: dict, source_sha: str, constructor_sha: str) -> dict:
    """The calibration cannot quietly inherit altered source or constructor bytes."""
    if source_sha != SOURCE_EXPECTED_SHA256 or constructor_sha != SOURCE_CONSTRUCTOR_EXPECTED_SHA256:
        raise ValueError("Theory218 source or constructor pin changed")
    if not valid_digest(source):
        raise ValueError("Theory218 source seal invalid")
    return finite_spectral_probe(source)


def manual_q253b_probe() -> dict:
    """Recheck the independently/manual-originated Q253-B finite receiver.

    Rational coefficients are exact.  Gamma's simple-pole law and contour
    conditions remain in the separate manual/analytic receipt.
    """
    atoms = [("zero", 0, Fraction(5)), ("e1", 2, Fraction(1, 2)),
             ("e2", 2, Fraction(3, 2)), ("e3", 3, Fraction(1))]
    try:
        finite_atomic_packet(atoms, subtract_zero_mode=False, through=3)
    except ValueError as error:
        if "zero atom must be projected" not in str(error):
            raise
    else:
        raise ValueError("unprojected zero atom was not rejected")
    packet = finite_atomic_packet(atoms, subtract_zero_mode=True, through=3)
    inherited = atomic_packet("Q253-B", [(weight, lam) for _, lam, weight in atoms])
    if (packet["zero_mass"] != "5" or packet["moments"] != ["3", "7", "17", "43"] or
            packet["gamma_pole_residues"] != ["3", "-7", "17/2", "-43/6"] or
            packet["folded_positive_atoms"]["2"] !=
            {"weight": "2", "addresses": ["e1", "e2"]} or
            packet["gamma_pole_orders"] != [1, 1, 1, 1]):
        raise ValueError("manual Q253-B receiver did not reproduce exact separator")
    if (inherited["positive_mass"] != packet["moments"][0] or
            inherited["power_moments"] != {"1": "7", "2": "17", "3": "43"} or
            [(sector["coefficient"], sector["scale"])
             for sector in inherited["fox_sectors"]] !=
            [("1/2", "2"), ("3/2", "2"), ("1", "3")] or
            any("Log_0" not in sector["local_EML_term"] or
                "H_{0,1}^{1,0}" not in sector["macrocell"]
                for sector in inherited["fox_sectors"])):
        raise ValueError("inherited Theory218 finite-sector construction disagrees")
    packet["fox_sectors"] = inherited["fox_sectors"]
    packet["reduced_heat_trace"] = inherited["reduced_heat_trace"]
    packet["mellin_over_gamma"] = inherited["mellin_over_gamma"]
    packet["fox_sector_authority"] = (
        "Theory218 source-scoped symbolic sector identity; rational coefficients rechecked")
    return packet


def _negative_receipts(pre: dict) -> list[dict]:
    rows = []
    for question in pre["questions"]:
        construction = next(row for row in question["services"]
                            if row["service"] == "bidirectional-grammar")
        funnel = construction["visibility"]
        if (funnel["typed_paths_before_cap"] != 0 or
                question["candidate_count"] != 1 or
                question["portfolio"][0]["family"] != "generic-missing-producer-question"):
            raise ValueError("frozen negative preprobe no longer has its recorded scope")
        rows.append({
            "question_id": question["id"], "class": "no-visible-producer",
            "conclusion": "no certified complete typed source-to-target route in frozen visible slice",
            "typed_paths_before_cap": funnel["typed_paths_before_cap"],
            "search_bound": {"grammar_hops": 2, "alias_budget": 2,
                             "portfolio_cap": 4,
                             "atlas_grammar_coordinate_pins": pre["coverage"]["pins"]},
            "retained_preprobe_cards": question["candidate_count"],
            "reopen": ["review a source-native producer or exact sort adapter",
                       "add a verified intermediate with its relation and guard dependencies",
                       "expand the frozen two-hop/alias/portfolio bounds"],
            "not_claimed": "universal impossibility or atlas theorem",
        })
    return rows


def run_followup(root: Path = ROOT) -> dict:
    """Run the deterministic finite calibration plus one actual feedback round."""
    root = Path(root)
    pre, freeze, contracts = pinned_inputs(root)
    q = next(row for row in freeze["questions"] if row["id"] == "Q253-B-mellin-spectrum")
    prior = next(row for row in pre["questions"] if row["id"] == q["id"])
    source_sha = sha_file(root / SOURCE)
    constructor_sha = sha_file(root / SOURCE_CONSTRUCTOR)
    started = perf_counter_ns()
    source = json.loads((root / SOURCE).read_text())
    source_parse_ms = (perf_counter_ns() - started) / 1_000_000
    source_check_started = perf_counter_ns()
    source_check = verify_source_calibration(source, source_sha, constructor_sha)
    source_check_ms = (perf_counter_ns() - source_check_started) / 1_000_000
    state = register_source_calibration(research_state(q, freeze), prior["portfolio"][0],
                                        source, source_sha)
    g_adapter = goal_adapter(contracts, pre["coverage"]["pins"]["reviewed_library_sha256"])
    c_adapter = contract_adapter(contracts, limit=8, index_limit=32)
    contract_only = run_round(state, [c_adapter], round_id="Q253-B:contract-only",
                              portfolio_limit=8, protected_slots=0)
    first = run_round(state, [g_adapter, c_adapter], round_id="Q253-B:goal-elaboration",
                      portfolio_limit=8, protected_slots=0)
    goal = next((row for row in first["portfolio"]
                 if row.get("contract_id") == CONTRACT_ID and
                 row["bindings"].get("measure") == "theory218_A" and
                 row["bindings"].get("target") is None), None)
    if goal is None:
        raise ValueError("finite-sector relational goal not visible under review cap")
    probe_started = perf_counter_ns()
    exact = manual_q253b_probe()
    probe_ms = (perf_counter_ns() - probe_started) / 1_000_000
    manual_sha = sha_file(root / MANUAL_RECEIVER)
    checker_sha = sha_file(root / MANUAL_CHECKER)
    event = {
        "id": "Q253-B-finite-sector-probe", "candidate_id": goal["id"],
        "outcome": "exact-positive",
        "evidence": (f"{MANUAL_RECEIVER} sha256={manual_sha}; {MANUAL_CHECKER} "
                     f"sha256={checker_sha}; exact finite coefficients; "
                     f"inherited source-scoped sectors {SOURCE} sha256={source_sha}, "
                     f"{SOURCE_CONSTRUCTOR} sha256={constructor_sha}"),
        "origin": "manual receiver-local construction, not search first origin",
        "new_objects": {
            "q253b_finite_measure": {
                "sort": "FiniteTraceSpectrum", "category": "spectral-measure",
                "axes": {"coefficient": "Q", "receiver": "Q253-B named finite atomic spectrum"},
                "data": {"atoms": [[name, str(lam), str(weight)]
                                   for name, lam, weight in
                                   [("zero", 0, Fraction(5)), ("e1", 2, Fraction(1, 2)),
                                    ("e2", 2, Fraction(3, 2)), ("e3", 3, Fraction(1))]]},
                "source_scope": MANUAL_RECEIVER,
            },
            "q253b_positive_measure": {
                "sort": "PositiveAtomicTraceMeasure", "category": "source-scoped-intermediate",
                "axes": {"coefficient": "Q", "receiver": "Q253-B named finite atomic spectrum"},
                "data": {"positive_atoms": exact["positive_atoms"],
                         "folded_positive_atoms": exact["folded_positive_atoms"]},
                "source_scope": MANUAL_RECEIVER,
            },
            "q253b_mellin_coefficients": {
                "sort": "FiniteMellinResidueCoefficients", "category": "finite-observer",
                "axes": {"coefficient": "Q", "receiver": "Q253-B named finite atomic spectrum"},
                "data": {"moments": exact["moments"],
                         "gamma_pole_residues": exact["gamma_pole_residues"]},
                "source_scope": MANUAL_RECEIVER,
            },
            "q253b_fox_sum": {
            "sort": "FiniteFoxSectorSum", "category": "Fox-receiver",
            "axes": {"coefficient": "Q", "receiver": "Q253-B named finite atomic spectrum"},
            "data": {"folded_positive_atoms": exact["folded_positive_atoms"],
                     "occurrence_addresses_retained": ["e1", "e2", "e3"],
                     "fox_sectors": exact["fox_sectors"],
                     "reduced_heat_trace": exact["reduced_heat_trace"],
                     "mellin_over_gamma": exact["mellin_over_gamma"],
                     "branch": "principal real Log_0 on positive eigenvalues",
                     "sector_authority": exact["fox_sector_authority"]},
            "source_scope": MANUAL_RECEIVER,
        }},
        "new_relations": [
            ["positive_projection_of", "q253b_positive_measure", "q253b_finite_measure"],
            ["mellin_coefficient_data_for", "q253b_mellin_coefficients", "q253b_positive_measure"],
            ["fox_candidate_for", "q253b_finite_measure", "q253b_fox_sum"],
        ],
        "guard_updates": {"finite-positive-atoms": "certified",
                          "zero-mode-subtracted": "certified",
                          "spectral-degeneracy-implies-double-gamma-pole": "refuted"},
        "source_version_updates": {MANUAL_RECEIVER: manual_sha,
                                   MANUAL_CHECKER: checker_sha,
                                   SOURCE: source_sha,
                                   SOURCE_CONSTRUCTOR: constructor_sha},
        "hard_rejections": [{
            "reason": "spectral-occurrence-multiplicity-is-not-gamma-pole-order",
            "witness": "e1,e2 at eigenvalue 2 fold to weight 2; Gamma poles remain simple",
            "scope": "Q253-B finite atomic receiver only",
        }],
    }
    second = feedback_round(first, event, [g_adapter, c_adapter],
                            round_id="Q253-B:feedback", portfolio_limit=8,
                            protected_slots=0)
    scoped = deepcopy(second["state"])
    bindings = {"measure": "q253b_finite_measure", "target": "q253b_fox_sum"}
    cert_ids = []
    for guard in ("finite-positive-atoms", "zero-mode-subtracted"):
        scoped = append_guard_certificate(
            scoped, guard=guard, bindings=bindings, evidence=event["evidence"],
            issuer="Theory253 manual Q253-B finite receiver", source_versions={
                MANUAL_RECEIVER: manual_sha, MANUAL_CHECKER: checker_sha,
                SOURCE: source_sha, SOURCE_CONSTRUCTOR: constructor_sha})
        cert_ids.append(scoped["guard_certificates"][-1]["id"])
    certificate_checks = {}
    for label, mutate in (
        ("changed_bound_object", lambda s: s["objects"]["q253b_finite_measure"]["axes"].update({"coefficient": "F2"})),
        ("changed_incident_map", lambda s: s.setdefault("maps", {}).update({
            "new_candidate_leg": {"source": "q253b_finite_measure", "target": "q253b_fox_sum",
                                  "authority": "candidate"}})),
        ("changed_incident_relation", lambda s: s["relations"].append(
            ["new_context_relation", "q253b_finite_measure", "q253b_fox_sum"])),
        ("changed_source_pin", lambda s: s["source_versions"].update({MANUAL_RECEIVER: "changed-digest"})),
        ("changed_sector_constructor_pin", lambda s: s["source_versions"].update({SOURCE_CONSTRUCTOR: "changed-digest"})),
    ):
        hypothetical = deepcopy(scoped)
        mutate(hypothetical)
        certificate_checks[label] = all(not certificate_applies(hypothetical, cert, bindings)
                                        for cert in scoped["guard_certificates"])
    certificate_checks["unchanged_context_applies"] = all(
        certificate_applies(scoped, cert, bindings) for cert in scoped["guard_certificates"])
    certified_round = run_round(scoped, [c_adapter], round_id="Q253-B:certified-context",
                                portfolio_limit=8, protected_slots=0)
    finite_cards = [row for row in certified_round["portfolio"]
                    if row.get("contract_id") == CONTRACT_ID and
                    row.get("bindings") == bindings]
    if not finite_cards or finite_cards[0]["guard_debt"]:
        raise ValueError("scoped finite recipe did not become applicable")
    if second["state"]["guards"].get(
        "spectral-degeneracy-implies-double-gamma-pole"
    ) != "refuted":
        raise ValueError("exact multiplicity mismatch was lost in feedback")
    if second["state"].get("maps") or any(
        rel[1] == "target" or rel[2] == "target"
        for rel in second["state"]["relations"] if rel[0] != "requests_bridge"
    ):
        raise ValueError("feedback silently constructed a target map")
    return {
        "schema": "Theory253-search-followup-v1",
        "preprobe_sha256": sha_file(root / PREPROBE),
        "source_sha256": source_sha,
        "source_constructor_sha256": constructor_sha,
        "source_calibration_check": source_check,
        "manual_receiver_sha256": manual_sha,
        "manual_checker_sha256": checker_sha,
        "pins": pre["coverage"]["pins"],
        "negative_preprobe_preserved": True,
        "no_path_receipts": _negative_receipts(pre),
        "source_registration": state["events"][0],
        "first_goal": goal,
        "probe_event": event,
        "exact_probe": exact,
        "feedback": {
            "changed_fields": second["changed_fields"],
            "skipped_services": second["skipped_services"],
            "contract_cards": [row for row in second["portfolio"]
                               if row.get("contract_id") == CONTRACT_ID],
            "certificate_ids": cert_ids,
            "certificate_checks": certificate_checks,
            "certified_recipe_card": finite_cards[0],
            "hard_guard_status": second["state"]["guards"]["spectral-degeneracy-implies-double-gamma-pole"],
        },
        "post_feedback_no_path": {
            "class": "no-visible-producer",
            "conclusion": "finite coefficients and a guarded Fox-sum recipe, but no checked ContourResiduePacket map",
            "visible_slice": {"preprobe_sha256": sha_file(root / PREPROBE),
                              "manual_receiver_sha256": manual_sha,
                              "reviewed_library_sha256": pre["coverage"]["pins"]["reviewed_library_sha256"]},
            "budget": {"exact_probe_requests": 1, "grammar_hops": 2, "alias_budget": 2},
            "remaining_guards": ["named contour line and shift direction",
                                 "Gamma decay/analytic contour justification",
                                 "branch and source-native comparison"],
            "reopen": "register and receiver-locally check a typed finite Mellin-to-contour map",
            "not_claimed": "no contour expansion or general Fox-H theorem established by this loop",
        },
        "ablations": {
            "frozen_metadata_preprobe": {"candidate_count": prior["candidate_count"],
                                          "typed_paths": 0,
                                          "checker_calls": 0,
                                          "manual_seconds": None,
                                          "source_read_seconds": None},
            "contract_only_after_source_intake": {"candidate_count": contract_only["candidate_count"],
                                                  "checker_calls": 0,
                                                  "actual_service_wall_ms": sum(
                                                      row["spent"]["actual_service_wall_ms"]
                                                      for row in contract_only["reports"])},
            "relational_goal_after_source_intake": {"candidate_count": first["candidate_count"],
                                                     "reviewed_goal_cards": len(first["portfolio"]),
                                                     "checker_calls": 0,
                                                     "actual_service_wall_ms": sum(
                                                         row["spent"]["actual_service_wall_ms"]
                                                         for row in first["reports"])},
            "one_exact_feedback": {"probe_requests": 1, "checker_calls": 1,
                                   "checker_wall_ms": round(probe_ms, 3),
                                   "theory218_json_parse_wall_ms": round(source_parse_ms, 3),
                                   "theory218_source_check_wall_ms": round(source_check_ms, 3),
                                   "actual_service_wall_ms": sum(
                                       row["spent"]["actual_service_wall_ms"]
                                       for row in second["reports"]),
                                   "manual_seconds": None,
                                   "source_read_seconds": None},
            "comparison_caveat": "source-calibrated, unblinded diagnostic; unequal actual checker use; not discovery-rate evidence",
            "equal_checker_request_cap": 1,
            "separately_reported_manual_probe": {
                "origin": "manual receiver packet, not timed by this code",
                "utc_interval": "2026-09-23 15:10:42--15:11:27",
                "manual_seconds_approx": 45,
                "DLMF_lookup_seconds_approx": 2,
            },
        },
        "first_origin": "manual Q253-B receiver-local construction; no search credit",
        "new_native_contour_map": False,
        "automatic_promotions": 0,
    }


if __name__ == "__main__":
    result = run_followup()
    print(json.dumps({"schema": result["schema"],
                      "probe_outcome": result["probe_event"]["outcome"],
                      "first_goal": result["first_goal"]["contract_id"],
                      "feedback_contract_cards": len(result["feedback"]["contract_cards"]),
                      "certificate_checks": result["feedback"]["certificate_checks"],
                      "first_origin": result["first_origin"],
                      "automatic_promotions": result["automatic_promotions"]},
                     indent=2, sort_keys=True))
