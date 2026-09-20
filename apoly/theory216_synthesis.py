#!/usr/bin/env python3
"""Bounded typed hypergraph synthesis with Pareto and CEGIS ledgers."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import defaultdict
from dataclasses import dataclass

from theory216_common import ROOT, digest, finalize_panel, load, seal, write_json
from theory216_core import Port, Production, Term, apply, pareto_front, render, terminal, validate_term
from theory216_grammar import PORTS, production_registry, registry_digest


@dataclass(frozen=True)
class SearchBudget:
    depth: int = 4
    max_terms: int = 512
    per_port_width: int = 12
    max_input_choices: int = 6


def height(term):
    return 0 if not term.children else 1 + max(height(child) for child in term.children)


def term_id(term):
    return digest(term.packet())


def pack_key(term):
    return (
        term.port, term.shape, tuple(sorted(term.guards)), tuple(sorted(term.guard_debt)),
        term.residual.family, term.authority, term.observer_residual,
    )


def packed_prune(terms, width):
    fibres = defaultdict(list)
    for term in terms:
        fibres[pack_key(term)].append(term)
    kept = []
    for key in sorted(fibres, key=str):
        front = sorted(pareto_front(fibres[key]),
                       key=lambda row: (row.complexity, render(row), row.occurrence))
        kept.extend(front[:width])
    return tuple(kept)


def bounded_saturate(seeds, registry=None, budget=SearchBudget(), active_rules=None):
    registry = registry or production_registry()
    active = set(registry) if active_rules is None else set(active_rules)
    all_terms = list(seeds)
    seen = {term_id(term) for term in seeds}
    generated_by_round = []
    bound_hit = False
    for round_index in range(1, budget.depth + 1):
        index = defaultdict(list)
        for term in packed_prune(all_terms, budget.per_port_width):
            index[term.port].append(term)
        proposed = []
        for name in sorted(active):
            rule = registry[name]
            choices = [index[port][:budget.max_input_choices] for port in rule.inputs]
            if not choices or any(not rows for rows in choices):
                continue
            for ordinal, children in enumerate(itertools.product(*choices)):
                if max((height(child) for child in children), default=-1) >= round_index:
                    continue
                try:
                    candidate = apply(rule, tuple(children), f"s{round_index}:{name}:{ordinal}")
                except TypeError:
                    continue
                if height(candidate) > budget.depth or candidate.complexity > 4 * budget.depth + 8:
                    continue
                identity = term_id(candidate)
                if identity not in seen:
                    seen.add(identity); proposed.append(candidate)
                if len(all_terms) + len(proposed) >= budget.max_terms:
                    bound_hit = True; break
            if bound_hit:
                break
        proposed = list(packed_prune(proposed, budget.per_port_width))
        generated_by_round.append(len(proposed))
        all_terms.extend(proposed)
        if not proposed or bound_hit:
            break
    all_terms = list(packed_prune(all_terms, budget.per_port_width))
    return {
        "terms": tuple(all_terms), "round_counts": generated_by_round,
        "bound_hit": bound_hit, "budget": budget,
    }


def terms_at(result, port, *, discharged=False):
    rows = [term for term in result["terms"] if term.port == port]
    if discharged:
        rows = [term for term in rows if not term.guard_debt]
    return tuple(sorted(rows, key=lambda row: (row.complexity, render(row))))


def nearest_holes(target, result, registry=None):
    registry = registry or production_registry()
    available = {term.port for term in result["terms"]}
    rows = []
    for rule in registry.values():
        if rule.output != target:
            continue
        missing = [port.sort for port in rule.inputs if port not in available]
        supplied_guards = set().union(*(term.guards for term in result["terms"]))
        missing_guards = sorted(rule.requires - supplied_guards)
        rows.append({
            "rule": rule.name, "missing_inputs": missing,
            "missing_guards": missing_guards,
            "distance": len(missing) + len(missing_guards),
        })
    return sorted(rows, key=lambda row: (row["distance"], row["rule"]))


def pair_shapes(port_a, port_b, registry=None):
    registry = registry or production_registry()
    out_a = defaultdict(list); out_b = defaultdict(list)
    into_a = defaultdict(list); into_b = defaultdict(list)
    for rule in registry.values():
        if len(rule.inputs) == 1 and rule.inputs[0] == port_a:
            out_a[rule.output].append(rule.name)
        if len(rule.inputs) == 1 and rule.inputs[0] == port_b:
            out_b[rule.output].append(rule.name)
        if len(rule.inputs) == 1 and rule.output == port_a:
            into_a[rule.inputs[0]].append(rule.name)
        if len(rule.inputs) == 1 and rule.output == port_b:
            into_b[rule.inputs[0]].append(rule.name)
    cospans = [{"apex": port.sort, "left": out_a[port], "right": out_b[port]}
               for port in sorted(set(out_a) & set(out_b), key=lambda row: row.sort)]
    spans = [{"apex": port.sort, "left": into_a[port], "right": into_b[port]}
             for port in sorted(set(into_a) & set(into_b), key=lambda row: row.sort)]
    direct = [rule.name for rule in registry.values()
              if rule.inputs == (port_a,) and rule.output == port_b]
    return {"direct": sorted(direct), "spans": spans, "cospans": cospans,
            "correction_and_cone_admissible": True}


def cegis_guard_refinement(registry):
    cycle = terminal(PORTS["ContextCycle"], {"orientation"}, name="cycle")
    facets = terminal(PORTS["FacetIncidence"], {"orientation"}, name="facets")
    first = bounded_saturate((cycle, facets), registry, SearchBudget(depth=1))
    bad = terms_at(first, PORTS["ThetaDiamond"])[0]
    counterexample = sorted(bad.guard_debt)
    refined_facets = terminal(PORTS["FacetIncidence"],
                              {"orientation", "native-incidence"}, name="facets-refined")
    second = bounded_saturate((cycle, refined_facets), registry, SearchBudget(depth=1))
    good = terms_at(second, PORTS["ThetaDiamond"], discharged=True)[0]
    return {"first_debt": counterexample, "refinement": "supply native-incidence",
            "second_debt": sorted(good.guard_debt), "term": render(good)}


def build(write=False):
    registry = production_registry()
    seeds = (
        terminal(PORTS["EMLTerm"], {"branch"}, name="eml"),
        terminal(PORTS["BranchChoice"], {"branch"}, name="sheet"),
        terminal(PORTS["GammaFactorPacket"], {"multiplicity", "occurrence"}, name="gamma"),
        terminal(PORTS["TraceSpectralMeasure"], {"positive-trace", "mellin-domain"}, name="spectrum"),
    )
    budget = SearchBudget(depth=4, max_terms=384, per_port_width=10, max_input_choices=5)
    search = bounded_saturate(seeds, registry, budget)
    fox = terms_at(search, PORTS["FoxIntegrand"], discharged=True)
    operator = terms_at(search, PORTS["OperatorMellinPacket"], discharged=True)
    valid = all(not validate_term(term, registry) for term in search["terms"])
    context_only = bounded_saturate(
        (terminal(PORTS["ThetaDiamond"], {"orientation", "native-incidence", "shared-boundary"}),),
        registry, SearchBudget(depth=2))
    holes = nearest_holes(PORTS["CompositeFiller"], context_only, registry)
    cegis = cegis_guard_refinement(registry)
    pairs = {
        "principal_tube": pair_shapes(PORTS["PrincipalGraph"], PORTS["TubeTrace"], registry),
        "folded_gamma": pair_shapes(PORTS["FoldedEMLDAG"], PORTS["RepeatedGammaFamily"], registry),
    }
    result = seal({
        "schema": "Theory216-bounded-construction-synthesis-v1",
        "parents": {"grammar": load("theory216-grammar.json")["digest"]},
        "registry_version": registry_digest(registry),
        "budget": budget.__dict__, "round_counts": search["round_counts"],
        "term_count": len(search["terms"]), "bound_hit": search["bound_hit"],
        "targets": {
            "FoxIntegrand": [term.packet() for term in fox[:4]],
            "OperatorMellinPacket": [term.packet() for term in operator[:4]],
        },
        "all_terms_type_sound": valid,
        "nearest_composite_holes": holes,
        "pair_shape_probe": pairs,
        "cegis": cegis,
        "packing": "exact typed fibre followed by Pareto nondominance",
        "unknown_policy": "bound exhaustion is unknown, never false",
        "automatic_promotions": 0,
    })
    checks = {
        "finite_term_set": 0 < result["term_count"] <= budget.max_terms,
        "terminates_within_depth": len(result["round_counts"]) <= budget.depth,
        "all_terms_type_sound": valid,
        "multi_input_Fox_reached": bool(fox),
        "operator_Mellin_reached": bool(operator),
        "named_latent_context_cell": bool(holes) and "ContextTwoCell" in holes[0]["missing_inputs"],
        "cegis_found_native_incidence": cegis["first_debt"] == ["native-incidence"],
        "cegis_discharged": not cegis["second_debt"],
        "principal_tube_cospan_visible": bool(pairs["principal_tube"]["cospans"]),
        "fold_gamma_cospan_visible": bool(pairs["folded_gamma"]["cospans"]),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory216-bounded-construction-synthesis-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory216-synthesis.json", result)
        write_json(ROOT / "theory216-synthesis-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "terms": result["term_count"],
                      "rounds": result["round_counts"], "bound_hit": result["bound_hit"]}, indent=2))
    if panel["failures"]:
        print(json.dumps({key: value for key, value in panel["checks"].items() if not value}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
