#!/usr/bin/env python3
"""Guarded technique contracts and append-only investigation states.

This is a proposal service, not a theorem prover or a generic executor for
the atlas grammar. Contracts are reviewed, source-anchored interfaces. A match
may pose an exact-context question; it never creates a native map by itself.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from copy import deepcopy
from dataclasses import dataclass
import hashlib
import itertools
import json
from pathlib import Path
from fractions import Fraction
from typing import Any


CAPABILITIES = {"checked-instance", "research-recipe", "structural-analogy"}
PROBE_CLASSES = {
    "exact-positive", "exact-counterexample", "narrowed-hypothesis",
    "missing-native-input", "source-mismatch", "inconclusive",
}
NO_PATH_CLASSES = {
    "incompatible-supplied-producer", "no-visible-producer",
    "source-unexamined", "budget-stop", "proved-scoped-obstruction",
}
SERVICE_CLASSES = {
    "atlas-retrieval", "construction-sketch", "spectral-refinement",
    "contract-proposal", "abductive-question", "meta-grammar",
    "literature-mechanism", "trajectory-policy",
}


def canonical(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def digest(value: Any) -> str:
    return hashlib.sha256(canonical(value).encode("ascii")).hexdigest()


def _role_match(spec: dict, obj: dict, capability: str) -> bool:
    sorts = spec.get("sorts", ())
    if sorts and obj.get("sort") not in sorts:
        return False
    category = spec.get("category")
    if category and category != obj.get("category"):
        return False
    for axis, value in spec.get("axes", {}).items():
        actual = obj.get("axes", {}).get(axis)
        # Unknown is not a mathematical wildcard. It can become explicit debt
        # in a recipe, but cannot certify a checked instance.
        if actual not in (value, None):
            return False
        if actual is None and capability == "checked-instance":
            return False
    return True


def validate_contract(row: dict, root: Path | None = None) -> None:
    required = {
        "id", "family", "capability", "roles", "relations", "move",
        "required_guards", "source", "positive_instance", "hostile_instance",
        "cheapest_test", "preserves", "forgets", "authority", "atlas_ids",
        "expansion", "reviewed_by",
    }
    missing = required - row.keys()
    if missing:
        raise ValueError(f"{row.get('id', '?')}: missing {sorted(missing)}")
    if row["capability"] not in CAPABILITIES or not row["roles"] or not row["relations"]:
        raise ValueError(f"{row['id']}: invalid capability or empty relational trigger")
    if any(any(role not in row["roles"] for role in (rel[1], rel[2]))
           for rel in row["relations"]):
        raise ValueError(f"{row['id']}: relation mentions undeclared role")
    if row["capability"] == "checked-instance" and any(
        not spec.get("sorts") for spec in row["roles"].values()
    ):
        raise ValueError(f"{row['id']}: checked instance needs exact role sorts")
    if row["capability"] == "checked-instance" and row.get("checker") not in {
        "finite-trace-first-moment", "presented-gram-smith-2x2",
    }:
        raise ValueError(f"{row['id']}: unsupported bounded checker")
    if not row["source"].get("path") or not row["source"].get("anchor"):
        raise ValueError(f"{row['id']}: source path/anchor required")
    if root is not None:
        source = root / row["source"]["path"]
        if not source.is_file():
            raise ValueError(f"{row['id']}: source absent {source}")
        if row["source"]["anchor"] not in source.read_text():
            raise ValueError(f"{row['id']}: source anchor absent {source}")


def validate_library(rows: list[dict], root: Path | None = None) -> dict:
    ids = [row.get("id") for row in rows]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate stable technique ID")
    for row in rows:
        validate_contract(row, root)
    return {
        "contracts": len(rows),
        "families": len({row["family"] for row in rows}),
        "lineages": sorted({row["source"].get("lineage", "unknown") for row in rows}),
        "capabilities": dict(Counter(row["capability"] for row in rows)),
        "digest": digest(rows),
    }


def validate_state(state: dict) -> None:
    required = {"id", "question", "objects", "relations", "guards", "events", "branches", "budgets"}
    if required - state.keys():
        raise ValueError(f"state missing {sorted(required-state.keys())}")
    for rel in state["relations"]:
        if len(rel) != 3 or rel[1] not in state["objects"] or rel[2] not in state["objects"]:
            raise ValueError(f"invalid relation {rel}")
    if any(status not in {"certified", "unknown", "refuted"}
           for status in state["guards"].values()):
        raise ValueError("invalid guard status")
    for certificate in state.get("guard_certificates", ()):
        required = {"id", "guard", "bindings", "dependency_digest", "evidence",
                    "issuer", "source_versions"}
        if required - certificate.keys() or certificate["guard"] not in state["guards"]:
            raise ValueError("invalid guard certificate")
    for name, morphism in state.get("maps", {}).items():
        if not name or morphism.get("source") not in state["objects"] or (
            morphism.get("target") not in state["objects"]
        ) or morphism.get("authority") not in {
            "candidate", "source-scoped", "computational", "proved", "formally-verified"
        }:
            raise ValueError("invalid typed map")


def _certificate_dependencies(state: dict, bindings: dict[str, str],
                              source_versions: dict[str, str]) -> dict:
    """Snapshot bound occurrences and every incident relation/map fact.

    This is intentionally conservative: a new fact incident to a bound object
    changes the fingerprint. An unrelated object or relation does not.
    """
    ids = set(bindings.values())
    if any(oid not in state["objects"] for oid in ids):
        raise ValueError("certificate binding names absent object")
    relations = sorted((tuple(rel) for rel in state["relations"]
                        if rel[1] in ids or rel[2] in ids))
    maps = {name: morphism for name, morphism in state.get("maps", {}).items()
            if morphism.get("source") in ids or morphism.get("target") in ids}
    pinned = state.get("source_versions", {})
    if any(pinned.get(path) != value for path, value in source_versions.items()):
        raise ValueError("certificate source version is not the state pin")
    return {"bindings": dict(sorted(bindings.items())),
            "objects": {oid: state["objects"][oid] for oid in sorted(ids)},
            "relations": relations,
            "maps": dict(sorted(maps.items())),
            "source_versions": dict(sorted(source_versions.items()))}


def append_guard_certificate(state: dict, *, guard: str, bindings: dict[str, str],
                             evidence: str, issuer: str,
                             source_versions: dict[str, str] | None = None) -> dict:
    """Record a manually authorized, dependency-scoped certificate.

    A certificate checks *applicability* of a prior receiver-local judgment;
    this function does not prove the guard or promote theorem authority.
    """
    validate_state(state)
    if state["guards"].get(guard) != "certified" or not evidence or not issuer:
        raise ValueError("guard must already be certified with evidence and issuer")
    sources = source_versions or {}
    dependencies = _certificate_dependencies(state, bindings, sources)
    row = {"guard": guard, "bindings": dict(sorted(bindings.items())),
           "dependency_digest": digest(dependencies), "evidence": evidence,
           "issuer": issuer, "source_versions": dict(sorted(sources.items()))}
    row["id"] = digest(row)[:24]
    result = deepcopy(state)
    if row["id"] in {old["id"] for old in result.get("guard_certificates", ())}:
        raise ValueError("duplicate guard certificate")
    result.setdefault("guard_certificates", []).append(row)
    return result


def certificate_applies(state: dict, certificate: dict,
                        bindings: dict[str, str | None]) -> bool:
    if state["guards"].get(certificate["guard"]) != "certified":
        return False
    if any(bindings.get(role) != oid for role, oid in certificate["bindings"].items()):
        return False
    try:
        current = _certificate_dependencies(state, certificate["bindings"],
                                            certificate["source_versions"])
    except ValueError:
        return False
    return digest(current) == certificate["dependency_digest"]


@dataclass(frozen=True)
class Match:
    bindings: dict[str, str | None]
    matched_relations: tuple[tuple[str, str, str], ...]
    missing_roles: tuple[str, ...]
    type_debt: tuple[str, ...]


def _compatible_relation(pattern, state_relations, bindings):
    kind, left, right = pattern
    a, b = bindings.get(left), bindings.get(right)
    if a is None or b is None:
        return False
    return (kind, a, b) in state_relations


def _constraints(contract, state, bindings):
    debt = []
    for rule in contract.get("axis_equalities", ()):
        left_role, right_role, axis = rule
        a, b = bindings.get(left_role), bindings.get(right_role)
        if a is None or b is None:
            debt.append(f"unbound-axis:{axis}:{left_role}:{right_role}")
            continue
        av = state["objects"][a].get("axes", {}).get(axis)
        bv = state["objects"][b].get("axes", {}).get(axis)
        if av is not None and bv is not None and av != bv:
            return False, [f"hard-axis-mismatch:{axis}:{av}!={bv}"]
        if av is None or bv is None:
            debt.append(f"unknown-axis:{axis}:{left_role}:{right_role}")
    return True, debt


def match_contract(contract: dict, state: dict, allow_missing: bool = False,
                   max_bindings: int = 32) -> tuple[list[Match], list[dict]]:
    """Enumerate bounded relational matches without treating unknown axes as proof."""
    validate_state(state)
    roles = list(contract["roles"])
    objects = state["objects"]
    domains = []
    for role in roles:
        domain = [oid for oid, obj in objects.items()
                  if _role_match(contract["roles"][role], obj, contract["capability"])]
        domains.append(domain + ([None] if allow_missing else []))
    matches, rejections = [], []
    if any(not domain for domain in domains):
        return matches, [{"contract": contract["id"], "reason": "missing-typed-role"}]
    count = 0
    state_relations = {tuple(rel) for rel in state["relations"]}
    for choice in itertools.product(*domains):
        count += 1
        if count > max_bindings:
            rejections.append({"contract": contract["id"], "reason": "binding-budget-stop",
                               "limit": max_bindings})
            break
        # Distinct roles denote distinct occurrences unless explicitly shared.
        nonempty = [x for x in choice if x is not None]
        if len(nonempty) != len(set(nonempty)):
            continue
        bindings = dict(zip(roles, choice))
        matched = tuple(tuple(rel) for rel in contract["relations"]
                        if _compatible_relation(rel, state_relations, bindings))
        if not matched:
            continue
        unmatched = len(contract["relations"]) - len(matched)
        if unmatched and not allow_missing:
            continue
        # A missing structural fact is an explicit question, never a made-up
        # relation. Only one such omission is allowed in the bounded pilot.
        if unmatched > 1:
            continue
        okay, axis_debt = _constraints(contract, state, bindings)
        if not okay:
            rejections.append({"contract": contract["id"], "reason": "hard-axis-mismatch",
                               "detail": axis_debt})
            continue
        matches.append(Match(bindings, matched,
                             tuple(role for role, value in bindings.items() if value is None),
                             tuple(axis_debt + (["missing-relation"] if unmatched else []))))
    return matches, rejections


def _guard_debt(contract, state, bindings=None, strict_certificates=False):
    debt = []
    for guard in contract["required_guards"]:
        status = state["guards"].get(guard, "unknown")
        if status == "refuted":
            return None, guard
        if status != "certified":
            debt.append(guard)
        elif strict_certificates and not any(
            certificate["guard"] == guard and
            certificate_applies(state, certificate, bindings or {})
            for certificate in state.get("guard_certificates", ())
        ):
            debt.append(f"uncertified-context:{guard}")
    return debt, None


def _family_diverse(rows: list[dict], limit: int) -> list[dict]:
    grouped = defaultdict(list)
    for row in sorted(rows, key=lambda x: (len(x["missing_roles"]),
                                            len(x["guard_debt"]),
                                            len(x["type_debt"]), x["contract_id"],
                                            canonical(x["bindings"]))):
        grouped[row["family"]].append(row)
    result = []
    while grouped and len(result) < limit:
        for family in sorted(list(grouped)):
            result.append(grouped[family].pop(0))
            if not grouped[family]:
                del grouped[family]
            if len(result) >= limit:
                break
    return result


def run_checked_instance(contract: dict, state: dict, bindings: dict) -> dict:
    """Two exact finite checkers; the return is not transported theorem authority."""
    checker = contract.get("checker")
    if checker == "finite-trace-first-moment":
        left = state["objects"][bindings["left"]]["data"]["atoms"]
        right = state["objects"][bindings["right"]]["data"]["atoms"]
        def moments(atoms):
            parsed = [(Fraction(weight), Fraction(eigenvalue)) for weight, eigenvalue in atoms]
            if any(weight < 0 or eigenvalue < 0 for weight, eigenvalue in parsed):
                raise ValueError("negative trace weight or eigenvalue")
            return {
                "zero_mass": str(sum((weight for weight, eigenvalue in parsed
                                      if eigenvalue == 0), Fraction(0))),
                "positive_mass": str(sum((weight for weight, eigenvalue in parsed
                                          if eigenvalue > 0), Fraction(0))),
                "first_moment": str(sum((weight * eigenvalue for weight, eigenvalue in parsed
                                         if eigenvalue > 0), Fraction(0))),
            }
        a, b = moments(left), moments(right)
        return {"checker": checker, "left": a, "right": b,
                "same_coarse": (a["zero_mass"], a["positive_mass"]) ==
                               (b["zero_mass"], b["positive_mass"]),
                "separated_by_first_moment": a["first_moment"] != b["first_moment"],
                "authority": "exact finite arithmetic on supplied atoms only"}
    if checker == "presented-gram-smith-2x2":
        matrix = state["objects"][bindings["matrix"]]["data"]["entries"]
        if len(matrix) != 2 or any(len(row) != 2 for row in matrix):
            raise ValueError("checker requires 2x2 matrix")
        from math import gcd
        a, b, c, d = (int(matrix[0][0]), int(matrix[0][1]),
                      int(matrix[1][0]), int(matrix[1][1]))
        first = gcd(gcd(abs(a), abs(b)), gcd(abs(c), abs(d)))
        det = a * d - b * c
        second = abs(det) // first if first else 0
        return {"checker": checker, "smith_invariants": [first, second],
                "determinant": det,
                "authority": "presented integer matrix only; no lattice saturation"}
    raise ValueError(f"no bounded checker {checker}")


def propose(state: dict, contracts: list[dict], *, allow_missing=False,
            portfolio_limit=8, max_bindings=32,
            strict_certificates=False) -> dict:
    """Return proposal-only research moves and a measured visibility funnel."""
    validate_state(state)
    rows, rejections, visibility = [], [], Counter()
    for contract in contracts:
        visibility["reviewed_contracts"] += 1
        matches, local_rejections = match_contract(contract, state,
                                                    allow_missing=allow_missing,
                                                    max_bindings=max_bindings)
        rejections.extend(local_rejections)
        if matches:
            visibility["relationally_retrieved"] += 1
        for match in matches:
            debt, refuted = _guard_debt(contract, state, match.bindings,
                                       strict_certificates)
            if refuted:
                rejections.append({"contract": contract["id"], "reason": "hard-guard-refuted",
                                   "guard": refuted})
                continue
            if contract["capability"] == "checked-instance" and (
                debt or match.missing_roles or match.type_debt
            ):
                rejections.append({"contract": contract["id"],
                                   "reason": "checked-instance-needs-certified-inputs"})
                continue
            candidate = {
                "id": digest((state["id"], contract["id"], match.bindings))[:20],
                "state_id": state["id"], "contract_id": contract["id"],
                "family": contract["family"], "capability": contract["capability"],
                "bindings": match.bindings,
                "matched_relations": match.matched_relations,
                "missing_roles": match.missing_roles,
                "type_debt": match.type_debt,
                "guard_debt": debt,
                "move": contract["move"], "cheapest_test": contract["cheapest_test"],
                "source": contract["source"], "atlas_ids": contract["atlas_ids"],
                "authority": "proposal-only; manual receiver-local adjudication required",
            }
            if contract["capability"] == "checked-instance":
                try:
                    candidate["local_check"] = run_checked_instance(contract, state, match.bindings)
                except (KeyError, TypeError, ValueError, ZeroDivisionError) as error:
                    rejections.append({"contract": contract["id"],
                                       "reason": "bounded-checker-input-failed",
                                       "detail": str(error)})
                    continue
            rows.append(candidate)
    visibility["proposed_before_portfolio"] = len(rows)
    selected = _family_diverse(rows, portfolio_limit)
    visibility["retained_portfolio"] = len(selected)
    visibility["truncated_portfolio"] = len(rows) - len(selected)
    visibility["hard_rejections"] = len(rejections)
    return {"state_id": state["id"], "allow_missing": allow_missing,
            "portfolio": selected, "rejections": rejections,
            "visibility": dict(visibility), "automatic_promotions": 0}


def append_probe(state: dict, event: dict) -> dict:
    """Add an investigation event without rewriting the prior state/history."""
    validate_state(state)
    if event.get("outcome") not in PROBE_CLASSES:
        raise ValueError("invalid ProbeOutcome class")
    if not event.get("id") or not event.get("candidate_id") or not event.get("evidence"):
        raise ValueError("probe needs id, candidate and evidence")
    if event["id"] in {old["id"] for old in state["events"]}:
        raise ValueError("duplicate event ID")
    result = deepcopy(state)
    # A positive probe may disclose a new *candidate* object. It must not
    # silently replace a frozen object or turn a source fibre into a native
    # target-family construction.
    for oid, obj in event.get("new_objects", {}).items():
        if oid in result["objects"] or not obj.get("sort") or not obj.get("category"):
            raise ValueError("probe object must be fresh and typed")
        result["objects"][oid] = obj
    result["events"].append(event)
    for guard, status in event.get("guard_updates", {}).items():
        if status not in {"certified", "unknown", "refuted"}:
            raise ValueError("invalid guard update")
        result["guards"][guard] = status
    for relation in event.get("new_relations", ()):
        if len(relation) != 3:
            raise ValueError("invalid new relation")
        if relation not in result["relations"]:
            result["relations"].append(relation)
    for name, morphism in event.get("new_maps", {}).items():
        if name in result.get("maps", {}):
            raise ValueError("probe map must be fresh")
        result.setdefault("maps", {})[name] = morphism
    for path, version in event.get("source_version_updates", {}).items():
        if not path or not version:
            raise ValueError("invalid source version update")
        result.setdefault("source_versions", {})[path] = version
    validate_state(result)
    return result


def append_service_report(state: dict, report: dict) -> dict:
    """Preserve a proposal service's output without importing its authority.

    The service report may retain candidate addresses, rejected applications,
    and diagnostic partials. It never changes objects, guards, or relations;
    only an independently adjudicated ProbeOutcome may do that.
    """
    validate_state(state)
    required = {"id", "service", "source_digest", "scope", "candidates",
                "partials", "rejections", "spent", "authority"}
    if required - report.keys() or report.get("service") not in SERVICE_CLASSES:
        raise ValueError("invalid service report")
    if report["authority"] not in {"retrieval-only", "proposal-only", "bounded-finite-check"}:
        raise ValueError("service cannot assert theorem authority")
    if report["id"] in {old["id"] for old in state.get("service_reports", ())}:
        raise ValueError("duplicate service report")
    result = deepcopy(state)
    result.setdefault("service_reports", []).append(deepcopy(report))
    validate_state(result)
    return result


def branch_question(state: dict, branch: dict) -> dict:
    """A changed receiver/question retains an explicit comparison debt."""
    validate_state(state)
    if not branch.get("id") or not branch.get("question") or not branch.get("comparison_obligation"):
        raise ValueError("branch needs id, question and comparison obligation")
    result = deepcopy(state)
    if branch["id"] in {row["id"] for row in result["branches"]}:
        raise ValueError("duplicate branch ID")
    result["branches"].append({**branch, "parent_question": state["question"],
                               "status": "proposal-only"})
    return result


def source_and_atlas_receipt(rows: list[dict], root: Path, atlas) -> dict:
    """Check pointers to canonical records; do not infer source authority."""
    report = []
    for row in rows:
        source = root / row["source"]["path"]
        source_hash = hashlib.sha256(source.read_bytes()).hexdigest()
        anchors = []
        for rid in row["atlas_ids"]:
            pointer = atlas.handle(rid)
            payload = atlas.load(pointer)
            anchors.append({"id": rid, "payload_digest": pointer.payload_digest,
                            "status": payload.get("status", "unrecorded")})
        report.append({"contract_id": row["id"], "source_sha256": source_hash,
                       "atlas_anchors": anchors})
    return {"atlas_root_digest": atlas.root_digest, "contracts": report,
            "authority": "address verification only; no theorem transport"}
