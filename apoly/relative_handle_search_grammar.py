#!/usr/bin/env python3
"""Work 2450: typed operations for relative-handle reflective search."""
from __future__ import annotations

import argparse

from relative_handle_campaign_common import emit


OPERATIONS = (
    ("choose_core", "ComplexPair", "CoreCandidate", "retain every candidate and fixed boundary"),
    ("isolate_attachment", "CoreCandidate", "AttachmentPatch", "interface must be explicit"),
    ("compute_link", "AttachmentPatch", "TypedLink", "root/attaching species fixed"),
    ("form_relative_quotient", "AttachmentPatch", "Cofiber", "all cone intersections certified"),
    ("attach_local_system", "Cofiber x Representation", "CoefficientedCofiber", "coefficient ring and holonomy typed"),
    ("classify_H_minus_I", "CoefficientedCircle", "SmithFittingCone", "finite free presentation"),
    ("compute_infinitesimal_action", "GroupFamily", "CotangentPresentation", "action and family equivariance certified"),
    ("extract_Fitting_support", "FinitePresentation", "SupportStratum", "presentation finite"),
    ("restrict_minimal_isotropy", "SupportStratum", "GuardedOpen", "reduced-point and local-freeness tests separated"),
    ("localize_slice", "GuardedOpen", "RelativeQuotient", "slice equation checked"),
    ("stabilize_add_one", "FilteredChainFunctor", "StableDefect", "translation/locality/boundedness fields explicit"),
    ("raise_visibility", "StableDefect x Calibration", "QueuedCandidate", "no exact-status mutation"),
    ("choose_typed_receiver", "Defect", "ReceiverAttempt", "adapter domain and authority checked"),
    ("reconstruct_native", "QueuedCandidate", "CheckedRelation", "scores unavailable to checker"),
)


def build(write=False):
    checks = {
        "fourteen_operations": len(OPERATIONS) == 14,
        "names_unique": len({row[0] for row in OPERATIONS}) == len(OPERATIONS),
        "every_operation_typed": all(row[1] and row[2] for row in OPERATIONS),
        "every_operation_guarded": all(row[3] for row in OPERATIONS),
        "core_link_cofiber_present": {"choose_core", "compute_link", "form_relative_quotient"} <= {row[0] for row in OPERATIONS},
        "coefficient_and_GIT_operations_present": {"classify_H_minus_I", "compute_infinitesimal_action", "extract_Fitting_support"} <= {row[0] for row in OPERATIONS},
        "statistical_visibility_cannot_mutate_status": "no exact-status mutation" in next(row[3] for row in OPERATIONS if row[0] == "raise_visibility"),
        "score_free_reconstruction_terminal": OPERATIONS[-1][0] == "reconstruct_native",
        "alternate_cores_retained": "retain every candidate" in OPERATIONS[0][3],
    }
    return emit(2450, "Relative-handle-reflective-grammar", {
        "operations": OPERATIONS,
        "grammar_spine": "core -> attachment -> link/cofiber -> coefficient or family presentation -> guarded receiver -> native reconstruction",
        "authority": "typed search-operation registry, not semantic equality",
    }, checks, write=write)


if __name__ == "__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

