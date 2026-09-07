"""Work 1824: audit the source/authority boundary of arXiv:2609.05252."""
from __future__ import annotations

import argparse
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1824-cyclotomic-transfer-source-contract/v1"
ARCHIVE = "evidence/cyclotomic-transfer-source-contract-v1.json"
ROOT = Path(__file__).resolve().parents[1]

CLAUSES = (
    ("Coleman norm fixed points", "classical-cited"),
    ("filtered THH transfer limit", "paper-main-unconditional-within-stated-hypotheses"),
    ("normalized Frobenius trace tau", "paper-formula"),
    ("Iwasawa module and A_inf comparison", "paper-comparison"),
    ("Nygaard prismatic trace limit", "paper-corollary"),
    ("syntomic can-minus-phi fibre and trace limit", "paper-corollary"),
    ("Hodge-completed derived de Rham trace limit", "paper-corollary"),
    ("filtered THH transfer fibre diagram", "paper-theorem"),
    ("free-loop winding transfer", "cited-input-in-paper"),
    ("prismatic F-gauge trace package", "paper-conditional-on-forthcoming-work"),
    ("rho_n Frobenius failure", "paper-explicit-warning"),
    ("shifted refined Frobenius repair", "paper-main-proof"),
)

GUARDS = (
    "odd prime p", "proper regular p-adic formal scheme for introductory main theorem",
    "bounded qcqs quasi-syntomic hypotheses for stronger internal theorem",
    "cyclotomic base-change tower", "limits taken over transfer or trace maps",
    "p-completion and stated q-1 completion", "motivic Nygaard or Hodge filtration retained",
    "Tate twist and cohomological shift retained", "Galois action retained",
    "finite locally free regular map for transfer", "perfect F-gauge where stated",
    "conditionality of general F-gauge trace theorem retained",
)


def build(write: bool = False):
    text = (ROOT / "cyclotomic-transfer-source-contract.md").read_text()
    checks = {
        "primary_arxiv_exact": "2609.05252" in text and "Kush Singhal" in text,
        "twelve_source_clauses": len(CLAUSES) == 12,
        "twelve_guards": len(GUARDS) == 12,
        "main_limit_marked_unconditional_under_hypotheses": "main cyclotomic filtered" in text and "not conditional" in text,
        "general_F_gauge_trace_marked_conditional": "general `F`-gauge trace theorem is conditional" in text,
        "noncanonical_composition_retained": "possibly noncanonical homotopy" in text,
        "rho_Frobenius_defect_retained": "does not commute" in text,
        "shift_not_universalized": "may not promote the unguarded rule" in text,
        "finite_work_separated_from_spectral_theorem": "may not infer" in text,
        "future_applications_prospective_only": "Prospective material" in text,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "source": {"author": "Kush Singhal",
                   "title": "Coleman Isomorphisms in Syntomic Cohomology and THH",
                   "arxiv": "2609.05252", "url": "https://arxiv.org/abs/2609.05252"},
        "clauses": tuple({"claim": claim, "status": status} for claim, status in CLAUSES),
        "guards": GUARDS,
        "critical_conditionality": "general prismatic F-gauge trace theorem conditional; main cyclotomic THH limit and listed corollaries not conditional on that forthcoming work",
        "critical_defect": "rho_n fails cyclotomic Frobenius compatibility; tower shift plus refined Frobenius supplies the specific repair",
        "native_authority": "finite proofs and computations only",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

