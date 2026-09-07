"""Work 1823: charter the cyclotomic transfer-residual campaign."""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1823-cyclotomic-transfer-residual-charter/v1"
ARCHIVE = "evidence/cyclotomic-transfer-residual-charter-v1.json"
ROOT = Path(__file__).resolve().parents[1]

PINS = (
    ("theory-91.md", "b2e9ca8216403acd89b41709a5934b681bb7970337ea79aee344448c992f5aeb"),
    ("Krasner-residual-global-integration.md", "6637815c655cf07631daaf0b160c2906f6dbf6623727f3cc00ae0f03ed3ccd27"),
    ("global-relation-complex-roadmap.md", "4ced6ba48f75380600c7800178e360a078bca8acbbcdc22d52488745d8d2b00c"),
    ("work-1822.md", "d45f0dbffd57b710fcc8c7c278674f5445369a03799d6a17ae88c27299fda06d"),
    ("evidence/Krasner-residual-promoted-grammar-v1.json", "13e6ca97be3676656989a057b7886e641b0ee1cbc7222b28571d76b252fb2115"),
    ("evidence/Krasner-residual-promoted-atlas-v1.json", "07964ef21045aff0726285649870b9a1aa0990e6c642ef217eb42ddfda3128ae"),
)

GATES = (
    ("cyclotomic-source-and-fold", 1823, 1830),
    ("finite-trace-algebra", 1831, 1838),
    ("stacky-coherence", 1839, 1846),
    ("p-adic-coefficient-comparison", 1847, 1856),
    ("full-recursive-reflection", 1857, 1866),
    ("guarded-publication", 1867, 1870),
)

LABS = (
    "tau-Laurent-fold", "finite-tau-lift-tree", "orbit-product-dlog",
    "free-loop-winding-transfer", "finite-free-quadratic-trace",
    "trace-degree-projection-base-change-composition",
    "norm-functional-trace-relational-quotient", "action-groupoid-coherence",
    "Frobenius-defect-shift-repair", "Coleman-ComparisonNerve",
    "finite-syntomic-fibre", "full-recursive-packed-chart",
)

FORBIDDEN = (
    "finite-tau-panel=>THH-limit", "transfer-limit=>arbitrary-hyperfield-effectivity",
    "norm=trace", "norm-shadow=>representative-reconstruction",
    "relational-trace=>single-valued-operation", "value-base-change=>witness-coherence",
    "noncanonical-homotopy=>chosen-associator", "underlying-square=>cyclotomic-square",
    "shift=>universal-covariance-repair", "free-loop-transfer=>plain-pushforward",
    "Ainf-port=>finite-perfectoid", "perfectoid-port=>condensed-descent",
    "finite-kernel=>syntomic-cohomology", "complex-log=p-adic-formal-log",
    "dlog=>invertible", "Nygaard-rank=>absolute-cell-dimension",
    "recursive-reachability=>semantic-equality", "grammar-cycle=>mathematical-cell",
    "homological-score=>filler", "search-output=>promotion",
)


def digest(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def build(write: bool = False):
    pins = tuple({"path": path, "expected": expected, "actual": digest(path),
                  "exact": digest(path) == expected} for path, expected in PINS)
    text = (ROOT / "cyclotomic-transfer-residual-campaign.md").read_text()
    works = tuple(n for _, lo, hi in GATES for n in range(lo, hi + 1))
    checks = {
        "six_predecessor_pins_exact": len(pins) == 6 and all(row["exact"] for row in pins),
        "forty_eight_consecutive_works": works == tuple(range(1823, 1871)),
        "six_contiguous_gates": len(GATES) == 6 and all(GATES[i][2] + 1 == GATES[i + 1][1] for i in range(5)),
        "twelve_required_laboratories": len(LABS) == 12,
        "twenty_forbidden_promotions": len(FORBIDDEN) == 20,
        "paper_identifier_present": "2609.05252" in text,
        "conditionality_boundary_present": "conditionality warning" in text,
        "full_recursive_search_required": "full recursive" in text,
        "historical_replays_zero": "Historical Works are not replayed" in text,
        "freeze_evidence": "Freeze evidence, not ontology" in text,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "pins": pins, "works": works, "gates": GATES,
        "laboratories": LABS, "forbidden_promotions": FORBIDDEN,
        "source": {"title": "Coleman Isomorphisms in Syntomic Cohomology and THH",
                   "author": "Kush Singhal", "arxiv": "2609.05252"},
        "governing_question": "when a cyclotomic transfer tower admits an effective proof-relevant residual fold",
        "search_authority": "candidate visibility only",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

