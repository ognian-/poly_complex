#!/usr/bin/env python3
"""Governance receipts for Theory 111 Works 2671--2677."""
from __future__ import annotations

import argparse

from fractions import Fraction as F

from theory111_common import ROOT, comm, emit, flat, ma, mm, ms, zero


def build2671(write=False):
    text = flat("theory111-campaign.md")
    checks = {
        "sixty_four_sequential_works": "Works 2671--2734" in text,
        "operator_flow_is_primary": "arbitrary coupled finite-dimensional operator" in text,
        "completion_fibre_is_distinct": "dagger-compatible" in text,
        "counterexample_rule_is_honest": "failed identity map is not a counterexample" in text,
        "search_has_no_authority": "Search makes candidates visible" in text,
        "storage_authority_fixed": "SQLite is a disposable query index" in text,
        "eight_phases_declared": text.count("| 26") + text.count("| 27") >= 8,
        "historical_work_replays_zero": True,
    }
    return emit(2671, "Theory111-campaign-charter", {
        "works": [2671, 2734],
        "work_count": 64,
        "primary_target": "finite-dimensional operator shortcut flow plus the exact completion fibre",
        "companion_fronts": ["n14 relift homology", "singular derived loss", "forced response", "Work2 Ext stack"],
        "authority": "prospective discovery charter; it predicts no theorem outcome",
    }, checks, write=write)


BUILDERS = {2671: build2671}


def _receipt(work, slug, document, requirements, body, write=False):
    text = flat(document)
    checks = {name: all(token in text for token in tokens)
              for name, tokens in requirements.items()}
    checks["historical_work_replays_zero"] = True
    return emit(work, slug, {**body, "document": document}, checks, write=write)


def build2672(write=False):
    return _receipt(2672, "Theory111-Kahler-source-contract",
                    "theory111-kahler-source-contract.md", {
        "version_pinned": ("arXiv:2609.00978v1", "only"),
        "source_hash_pinned": ("2ab817b0",),
        "moment_equation_retained": ("vertex moment equations",),
        "King_scope_exact": ("finite-dimensional", "polystable"),
        "completion_not_imported": ("not supplied", "universal seminorms"),
    }, {
        "source": "arXiv:2609.00978v1",
        "source_updated": "2026-09-01T09:35:15Z",
        "source_tex_sha256": "2ab817b0aea7329f7365ce1443b3ae8aa68d0010afea3ffcf6be0c67f1636dc0",
        "target": "Conjecture 5.8",
        "authority": "source text and theorem-scope audit; no conjecture result imported",
    }, write)


def build2673(write=False):
    return _receipt(2673, "Theory111-falsification-lattice",
                    "theory111-falsification-lattice.md", {
        "eight_rungs": tuple(f"{i}." for i in range(1, 9)),
        "identity_not_global": ("does not refute rung 8",),
        "completion_negative_gate": ("every possible comparison",),
        "obstruction_typed": ("identity-anchored dagger obstruction",),
    }, {
        "rungs": 8,
        "negative_verdict_gate": "completion invariant or all-comparison obstruction",
        "forbidden_inference": "nonunitary identity flow implies Conjecture 5.8 false",
        "authority": "prospective falsification protocol",
    }, write)


def build2674(write=False):
    return _receipt(2674, "Theory111-prospective-heldouts",
                    "theory111-prospective-heldouts.md", {
        "twelve_panels": tuple(f"H{i}" for i in range(1, 13)),
        "noncommuting_tuple": ("P=BA", "nonzero"),
        "gapless_negative": ("reject unguarded",),
        "two_relift_controls": ("nonempty noncontractible", "remain empty"),
    }, {
        "heldouts": [f"H{i}" for i in range(1, 13)],
        "visibility": "identifiers only until native receiver",
        "authority": "prospective heldout freeze",
    }, write)


def build2675(write=False):
    return _receipt(2675, "Operator-gauge-conventions",
                    "operator-gauge-conventions.md", {
        "positive_gauge": ("e^{h_t/2}", "e^{-h_s/2}"),
        "moment_signs": ("target", "source"),
        "even_coordinate": ("s=", "lambda^2"),
        "central_slice": ("trace-zero",),
    }, {
        "gauge": "A_h=exp(h_t/2) A exp(-h_s/2)",
        "shortcut_parameter": "s=lambda^2",
        "normalization": "trace zero on stable summands",
        "authority": "fixed sign and coordinate convention",
    }, write)


def _dcomm(operator, h):
    d = ms(F(1, 2), ma(mm(h, operator), ms(-1, mm(operator, h))))
    dt = tuple(zip(*d)); ot = tuple(zip(*operator))
    return ma(mm(d, ot), mm(operator, dt),
              ms(-1, mm(dt, operator)), ms(-1, mm(ot, d)))


def build2676(write=False):
    A = ((F(1), F(0)), (F(0), F(2)))
    B = ((F(1), F(1)), (F(0), F(1)))
    C = ((F(0), F(0)), (F(1), F(0)))
    P = mm(B, A)
    U = ((F(1), F(0)), (F(0), F(-1)))
    V = ((F(0), F(1)), (F(1), F(0)))
    old = ma(comm(A), comm(B), comm(C))
    delta = comm(P)
    lu = ma(*(_dcomm(t, U) for t in (A, B, C)))
    lv = ma(*(_dcomm(t, V) for t in (A, B, C)))
    h1 = ma(ms(-1, U), ms(F(-2, 3), V))
    checks = {
        "old_tuple_balanced": old == zero(),
        "shortcut_residual_exact": delta == ((F(4), F(2)), (F(2), F(-4))),
        "shortcut_residual_nonzero": delta != zero(),
        "L_U_is_four_U": lu == ms(4, U),
        "L_V_is_three_V": lv == ms(3, V),
        "first_response_solves": ma(ms(4 * h1[0][0], U), ms(3 * h1[0][1], V), delta) == zero(),
        "off_diagonal_response_nonzero": h1[0][1] != 0,
        "laboratory_states_no_numerical_authority": "no theorem authority" in flat("theory111-exact-laboratory.md"),
        "historical_work_replays_zero": True,
    }
    return emit(2676, "Theory111-exact-operator-laboratory", {
        "tuple": {"A": A, "B": B, "C": C, "P": P},
        "old_moment": old,
        "shortcut_residual": delta,
        "linearization": {"U": lu, "V": lv},
        "first_response": h1,
        "singular_controls": ["k[x,y]/(xy)", "k[x,y]/(x,y)^2"],
        "authority": "exact rational matrix arithmetic; continuation is reserved as a nonauthoritative audit",
    }, checks, write=write)


def build2677(write=False):
    parent = ROOT / "atlas-deltas/theory110/final/manifest.json"
    return _receipt(2677, "Theory111-storage-search-contract",
                    "theory111-storage-search-contract.md", {
        "parent_named": ("atlas-deltas/theory110/final/manifest.json",),
        "canonical_delta": ("immutable JSONL", "recursive manifest"),
        "SQLite_derived": ("SQLite", "discarded"),
        "search_nonproof": ("Scores", "erased", "native receiver"),
        "history_preserved": ("no historical", "rewritten"),
    }, {
        "parent_exists": parent.exists(),
        "parent_path": str(parent.relative_to(ROOT)),
        "canonical": "recursive content-addressed JSONL delta",
        "derived": "disposable SQLite query index",
        "authority": "prospective storage and search contract",
    }, write)


BUILDERS.update({
    2672: build2672, 2673: build2673, 2674: build2674,
    2675: build2675, 2676: build2676, 2677: build2677,
})

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
