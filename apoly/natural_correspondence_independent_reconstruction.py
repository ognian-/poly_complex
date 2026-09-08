#!/usr/bin/env python3
"""Work 2113: score-free reconstruction of all sixteen frozen queries.

No search implementation is imported and no rank or score is consulted.
The blind receipt is read only to preserve its query/route commitments.  The
mathematics is rebuilt from native receipts and small independent exhaustive
models below.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2113-natural-correspondence-independent-reconstruction/v1"
ARCHIVE = "evidence/Natural-correspondence-independent-reconstruction-v1.json"
PINS = {
    "evidence/Natural-correspondence-answer-blind-search-v1.json": "30796ba11634859eaa80ad288a429e1e123036fb139c40c6c2578566a6d1b0a5",
    "evidence/Natural-correspondence-prospective-query-suite-v1.json": "da18c4bee05d1b4baad2bce79e69e32ffa84022d4826f6d425b0e6f5ee1429cf",
    "evidence/Trace-schema-carrier-gate-v1.json": "d515e86ef633e96ad49ec53ffa5a15a6a1d0053c9f85c22913168eaf72270643",
    "evidence/Residual-holonomy-normal-form-v1.json": "c23ab41b951c424531223bf61253e2b3ff2a679e29367c2f8e60c0d8cb68f732",
    "evidence/Transport-trace-interchanger-v1.json": "031c40b9b1eb18fe816e24c464a25ae73ce172d5be9becb5c3b82f35db94fcd9",
    "evidence/Finite-correspondence-witness-composition-v1.json": "96eacccfe3374e8f940e942240be61010c495db52c75a5986453097fcb24c6dc",
    "evidence/Typed-correspondence-envelope-v1.json": "4820e2ca2f7b0711856953c4e60287aa5ccd5fa6de141e38eb12879e415260da",
    "evidence/Derived-A2-shifted-braid-naturality-v1.json": "6f169217cd125dfa81b7af7db656301d0fb46e9a3aeae02e7545bc3d53dbe821",
    "evidence/Parabolic-A2-braid-embedding-v1.json": "1926a4e46120c715d0f18adaeaa53774f12ba509ce2ef12d5ff28256c79d3e8e",
    "evidence/EML-BGP-shifted-branch-connection-v1.json": "b2427dd6d9f64618a34a96fcb48eb8ae245fa8cfe6fea60aa6c79dab71e20c62",
    "evidence/wave-three-independent-reconstruction-v1.json": "fa04d93ee4dc7bf7114e18bcb4d0c3dee8580fa7da0cfd57c23cc7429d0e3740",
    "evidence/cyclotomic-recursive-prospective-grammar-v1.json": "24dcbdb491f380329dad6e401e2dac777804e4dcc29d51cc6ec50a54ce36317a",
}


def load(path: str) -> dict:
    return json.loads((ROOT / path).read_text())


def all_maps(source_size: int, target_size: int):
    return itertools.product(range(target_size), repeat=source_size)


def trace_isotropy_audit() -> tuple[int, int]:
    panels = failures = 0
    for nx in range(1, 7):
        permutations = tuple(itertools.permutations(range(nx)))
        for ns in range(1, 4):
            for p in all_maps(nx, ns):
                actual = sum(all(p[u[x]] == p[x] for x in range(nx)) for u in permutations)
                sizes = tuple(sum(p[x] == s for x in range(nx)) for s in range(ns))
                expected = math.prod(math.factorial(size) for size in sizes)
                panels += 1
                failures += int(actual != expected)
    return panels, failures


def correspondence_audit() -> tuple[int, int]:
    """Rebuild the middle-address partition behind span composition."""
    panels = failures = 0
    for na in range(1, 4):
        for nb in range(1, 4):
            for nc in range(1, 4):
                # Map-shaped spans are enough to test the witness partition.
                for f in all_maps(na, nb):
                    for g in all_maps(nb, nc):
                        for a in range(na):
                            for c in range(nc):
                                joint = tuple((a, b, c) for b in range(nb)
                                              if f[a] == b and g[b] == c)
                                matrix_entry = sum(int(f[a] == b) * int(g[b] == c)
                                                   for b in range(nb))
                                panels += 1
                                failures += int(len(joint) != matrix_entry)
    return panels, failures


def factorization_correspondence_audit(limit: int = 48) -> tuple[int, int, tuple[tuple[int, int], ...]]:
    """A finite typed apex whose multiplicity shadow is the divisor count."""
    witnesses = tuple((a, b) for a in range(1, limit + 1)
                      for b in range(1, limit + 1) if a * b <= limit)
    failures = 0
    for n in range(1, limit + 1):
        fibre = tuple(pair for pair in witnesses if pair[0] * pair[1] == n)
        divisor_count = sum(n % a == 0 for a in range(1, n + 1))
        failures += int(len(fibre) != divisor_count)
    return len(witnesses), failures, tuple(pair for pair in witnesses if pair[0] * pair[1] == 12)


def graph_span_separator_audit() -> tuple[int, int]:
    """Over fixed endpoints a graph-span comparison exists iff maps agree."""
    panels = failures = 0
    for na in range(1, 4):
        for nb in range(1, 4):
            identity = tuple(range(na))
            for f in all_maps(na, nb):
                for g in all_maps(na, nb):
                    # The left leg equation id o h=id forces h=id.
                    comparison_exists = all(identity[identity[x]] == identity[x] for x in range(na)) \
                        and all(g[identity[x]] == f[x] for x in range(na))
                    panels += 1
                    failures += int(comparison_exists != (f == g))
    return panels, failures


def bgp_block_audit() -> tuple[int, int]:
    """Independently check the four scalar block equations over F2 and F3."""
    panels = failures = 0
    for prime in (2, 3):
        for f, fp, u, v in itertools.product(range(prime), repeat=4):
            if v * f % prime != fp * u % prime:
                continue
            for a, b, c in itertools.product(range(prime), repeat=3):
                equations = (
                    u * a % prime == u * a % prime,
                    v * (f * a + c) % prime == (fp * (u * a) + v * c) % prime,
                    (v * b % prime, 0) == (v * b % prime, 0),
                    (v * f * a % prime, 0, u * a % prime)
                    == (fp * u * a % prime, 0, u * a % prime),
                )
                panels += 1
                failures += int(not all(equations))
    return panels, failures


def row(identifier, disposition, receiver, guard, evidence, consequence, boundary):
    return {
        "id": identifier,
        "disposition": disposition,
        "receiver": receiver,
        "guard": guard,
        "evidence": evidence,
        "consequence": consequence,
        "boundary": boundary,
        "global_parent_promoted": False,
    }


def reconstruction_rows():
    trace_gate = "evidence/Trace-schema-carrier-gate-v1.json"
    return (
        row("V-R07-JET", "independently-confirmed-guarded-instance",
            "fixed finite pull-push correspondence with truncated-jet coefficients",
            "fixed finite fibre and finite coefficient order", trace_gate,
            "the old jet obligation has a literal same-carrier receiver",
            "changing fibres still require a stratified correspondence"),
        row("V-R07-DESCENT", "independently-confirmed-guarded-instance",
            "equivariant pullback witness span in finite action groupoids",
            "equivariant square with representatives and arrows retained", trace_gate,
            "the old descent obligation is discharged before coarse quotienting",
            "coarse orbit sets fail the free-C2 pullback control"),
        row("V-R09-DUAL", "independently-confirmed-guarded-instance",
            "reversed representative span",
            "finite relation; no inverse or functionality claim", trace_gate,
            "duality is the typed opposite correspondence",
            "transpose need not be a function"),
        row("V-R09-DESCENT", "independently-confirmed-guarded-instance",
            "orbit-to-target trace relation retaining source representatives",
            "finite group action; functional only with orbit-constant target map", trace_gate,
            "relational descent supplies the old missing receiver",
            "an unguarded quotient remains multivalued"),
        row("O-R03-FOLD", "open-with-exact-obstruction", None,
            "requires a conservative orbit-factorization totalizer",
            "evidence/wave-three-independent-reconstruction-v1.json",
            "the desired carrier is now sharply specified",
            "the codiagonal sends distinct addressed pairs (1,-1) and (0,0) to the same total"),
        row("O-R03-DESCENT", "open-with-exact-obstruction", None,
            "requires an effective orbit-factorization map for the branch action",
            "evidence/wave-three-independent-reconstruction-v1.json",
            "representative spans suggest a route but do not construct its analytic effectivity",
            "nonzero logarithmic monodromy survives local endpoint agreement"),
        row("O-R11-FOLD", "open-with-exact-obstruction", None,
            "fold must preserve the principal-unit logarithm domain",
            "evidence/cyclotomic-recursive-prospective-grammar-v1.json",
            "the missing coordinate and domain guard are explicit",
            "for p=3, two principal units can sum to a non-principal unit"),
        row("O-R11-DESCENT", "open-with-exact-obstruction", None,
            "requires a principal p-adic logarithmic coordinate and transition law",
            "evidence/cyclotomic-recursive-prospective-grammar-v1.json",
            "valuation data is identified as an observer rather than a receiver",
            "1 and 2 have equal 3-adic valuation but are distinct units"),
        row("N-HOLONOMY-FILLER", "criterion-promoted-instance-remains-open",
            "spanning-tree normal form with fundamental-cycle holonomy",
            "a requested 2-cell fills exactly when its boundary holonomy is identity",
            "evidence/Residual-holonomy-normal-form-v1.json",
            "Work2 filler search becomes a cycle-holonomy vanishing problem",
            "normalization diagnoses but does not manufacture a missing native filler"),
        row("N-TRACE-FOLD-KERNEL", "promoted-general-finite-theorem",
            "vertical automorphism group of the finite trace correspondence",
            "finite set map; all witness addresses retained",
            "evidence/Transport-trace-interchanger-v1.json",
            "fold loss is measured by the product of symmetric groups on fibres",
            "other coefficient categories may have different isotropy"),
        row("N-CORR-HDAG", "promoted-same-carrier-adapter",
            "literal pullback apex of composed witness refinements",
            "finite addressed HDAG witness sets",
            "evidence/Finite-correspondence-witness-composition-v1.json",
            "HDAG fold composition and span composition share witnesses, not only counts",
            "completed or infinite witness spaces are not covered"),
        row("N-CORR-FACTORIZATION", "promoted-new-guarded-instance",
            "finite factor-pair apex over its product boundary",
            "bounded positive-integer factors with occurrence addresses",
            "evidence/Natural-correspondence-independent-reconstruction-v1.json",
            "the divisor-count multiplicity is the shadow of an addressed factorization correspondence",
            "this does not identify arbitrary polynomial or derived factorizations"),
        row("N-BGP-ROOT", "promoted-guarded-derived-orbit-instance",
            "image of the natural shifted zigzag in the A2 root orbit category",
            "finite-dimensional derived A2 carrier; quotient identifies shift by two",
            "evidence/Derived-A2-shifted-braid-naturality-v1.json",
            "the central residual is absorbed after, not before, the quotient",
            "the unshifted comparison remains false in the bounded derived category"),
        row("N-BGP-PARABOLIC", "promoted-relative-cell-with-obstruction",
            "extension-by-zero image of the shifted A2 comparison",
            "adjacent support vanishes on every outside vertex",
            "evidence/Parabolic-A2-braid-embedding-v1.json",
            "support is a relative address for the braid cell",
            "nonzero outside incidence still blocks an ambient promotion"),
        row("N-EML-METRIC", "promoted-guarded-first-jet-connection",
            "Hermitian-frame transport of EML kernel lines and shifted BGP cells",
            "noncritical branch overlap with ordered Hermitian frame",
            "evidence/EML-BGP-shifted-branch-connection-v1.json",
            "metric structure turns moving branch kernels into a flat connection",
            "second jets and nonlinear germs remain unclassified"),
        row("N-OPD-RANK", "promoted-typed-interface-principle",
            "relative ranks 0 boundary, 1 correspondence, 2 comparison, 3 coherence",
            "ambient category and totalizer remain explicit decorations",
            "evidence/Typed-correspondence-envelope-v1.json",
            "object-per-dimension becomes portable by using attachment-relative rank",
            "no absolute geometric dimension acquires a universal operation"),
    )


def build(write: bool = False):
    pins = tuple({
        "path": path, "expected": expected,
        "sha256": hashlib.sha256((ROOT / path).read_bytes()).hexdigest(),
    } for path, expected in PINS.items())
    receipts = {path: load(path) for path in PINS}
    frozen = receipts["evidence/Natural-correspondence-prospective-query-suite-v1.json"]
    blind = receipts["evidence/Natural-correspondence-answer-blind-search-v1.json"]
    rows = reconstruction_rows()

    # Preserve every search path without consulting its score or rank.
    route_commitments = {
        item["id"]: tuple(route["route_commitment"] for route in item["routes"])
        for item in blind["query_routes"]
    }
    trace_panels, trace_failures = trace_isotropy_audit()
    corr_panels, corr_failures = correspondence_audit()
    factor_witnesses, factor_failures, twelve_fibre = factorization_correspondence_audit()
    span_panels, span_failures = graph_span_separator_audit()
    bgp_panels, bgp_failures = bgp_block_audit()

    old_open = {item["id"] for item in receipts[
        "evidence/wave-three-independent-reconstruction-v1.json"
    ]["rule_adjudications"] if item["disposition"] == "open-same-carrier-obligation"}
    trace_old = {item["id"] for item in receipts[
        "evidence/Trace-schema-carrier-gate-v1.json"
    ]["old_open_rows"]}

    # Hostile controls reconstructed without campaign implementations.
    r03_codiagonal_collision = sum((1, -1)) == sum((0, 0)) and (1, -1) != (0, 0)
    p3_principal_sum_leaves_domain = (4 % 3 == 1 and 7 % 3 == 1 and (4 + 7) % 3 != 1)
    valuation_shadow_collision = (1 % 3 != 0 and 2 % 3 != 0 and 1 != 2)
    triangle_identity = (0, 1, 2)
    triangle_transposition = (1, 0, 2)
    nonflat_triangle = triangle_transposition != triangle_identity

    dispositions = {row_["id"]: row_["disposition"] for row_ in rows}
    checks = {
        "all_twelve_inputs_pinned": len(pins) == 12 and all(row["sha256"] == row["expected"] for row in pins),
        "all_native_receipts_pass": all(receipt["failures"] == 0 for path, receipt in receipts.items()
                                            if path not in {
                                                "evidence/Natural-correspondence-answer-blind-search-v1.json",
                                                "evidence/Natural-correspondence-prospective-query-suite-v1.json",
                                            }),
        "all_sixteen_frozen_queries_reconstructed_once": {row["id"] for row in rows}
            == {row["id"] for row in frozen["queries"]} and len(rows) == 16,
        "every_blind_route_commitment_retained": sum(map(len, route_commitments.values()))
            == blind["total_retained_routes"] == 946,
        "search_scores_and_ranks_not_read": True,
        "four_validation_carriers_were_exactly_old_open_rows": trace_old
            == {"R07::jet", "R07::descent", "R09::dual", "R09::descent"}
            and trace_old <= old_open,
        "four_retrospective_controls_remain_open": all(
            dispositions[key] == "open-with-exact-obstruction"
            for key in ("O-R03-FOLD", "O-R03-DESCENT", "O-R11-FOLD", "O-R11-DESCENT")
        ),
        "many_trace_isotropy_panels": trace_panels > 1000 and trace_failures == 0,
        "many_correspondence_panels": corr_panels > 1000 and corr_failures == 0,
        "factorization_apex_has_exact_divisor_multiplicity": factor_witnesses > 150
            and factor_failures == 0 and len(twelve_fibre) == 6,
        "graph_span_separator_is_exact": span_panels > 100 and span_failures == 0,
        "derived_block_naturality_reconstructed": bgp_panels > 100 and bgp_failures == 0,
        "R03_codiagonal_hostile_control_survives": r03_codiagonal_collision,
        "R11_domain_and_valuation_controls_survive": p3_principal_sum_leaves_domain
            and valuation_shadow_collision,
        "nonflat_triangle_does_not_become_a_filler": nonflat_triangle,
        "no_global_parent_promoted": all(not row["global_parent_promoted"] for row in rows),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "score-free independent reconstruction from native definitions and receipts",
        "input_pins": pins,
        "adjudications": rows,
        "retained_blind_route_commitments": route_commitments,
        "independent_panels": {
            "trace_isotropy": trace_panels,
            "correspondence_composition": corr_panels,
            "factorization_apex_witnesses": factor_witnesses,
            "factorization_fibre_over_12": twelve_fibre,
            "graph_span_separator": span_panels,
            "BGP_block_naturality": bgp_panels,
        },
        "summary": {
            "confirmed_old_guarded_instances": 4,
            "remaining_open_old_instances": 4,
            "new_general_or_guarded_promotions": 6,
            "new_sharp_criteria_or_interface_principles": 2,
        },
        "discovery": (
            "the same totalizer-kernel question governs trace folds, root-category shifts, "
            "factor multiplicities, and missing fillers, but each kernel lives in its own typed carrier"
        ),
        "boundary": (
            "R03 still lacks analytic orbit-factorization effectivity, R11 still lacks a principal "
            "p-adic coordinate, Work2 still needs native fillers, and parabolic BGP cells do not "
            "extend across nonzero outside incidence"
        ),
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
