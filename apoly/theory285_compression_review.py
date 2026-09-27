"""Manual role attestations and a bounded source-local coefficient probe.

The classifications below were authored after actual source reading. They are
not generated from retrieval scores. They cannot create native bindings.
"""
from __future__ import annotations

from copy import deepcopy
import json
from pathlib import Path
from types import SimpleNamespace

from atlas_search_driver_v2 import words
from theory284_search_v2 import source_role
from theory285_compression import ROOT, digest, file_sha, load_pool


DECISIONS = [
    ("native-defect-multiplication", "defect-receiver", "t272-unit-observer", "rejected-applicability",
     "theory272-solid-independent-review.md:148-185",
     "The example H is not E-local and LH=0. It is not Theory284 W or End(W).",
     ["same native object required", "E-local versus nonlocal is retained"]),
    ("native-defect-multiplication", "composition-law", "hodge-defect-harmonic-coproduct-research-recipe", "rejected-applicability",
     "../poly-assist/sources/arxiv/2609.21356/source/dsr_defect.tex:505-643,1090-1167",
     "Right transport and convolution act on Hodge-Tate vanishing cycles, not the solid E multiplication; no adapter is supplied.",
     ["actual Hodge-Tate gluing data", "right-action order", "no solid receiver identification"]),
    ("native-defect-multiplication", "defect-receiver", "t272-denominator", "rejected-applicability",
     "theory272-solid.md:177-250",
     "Polynomial localization comparison does not supply the composition law on the native endomorphism quotient.",
     ["actual polynomial localization source", "no End(W) multiplication producer"]),
    ("native-defect-multiplication", "composition-law", "t272-unit-observer", "rejected-producer",
     "theory272-solid-independent-review.md:148-185",
     "The cofiber map retains product projections, but is not an ordered multiplication law on j(J).",
     ["ordinary and solid products distinguished", "map is not multiplication"]),
    ("completed-law-finite-check", "completed-receiver", "t272-denominator", "rejected-applicability",
     "theory272-solid.md:177-250",
     "An all-index commutative denominator test does not construct the specified completed noncommutative transport representation.",
     ["all-index quantifier retained", "coefficient ring and noncommutative receiver mismatch"]),
    ("completed-law-finite-check", "detection-law", "hodge-defect-harmonic-coproduct-research-recipe", "reviewed-partial-producer",
     "../poly-assist/sources/arxiv/2609.21356/source/dsr_defect.tex:1250-1359",
     "All universal Kummer quotient pairs detect every coefficient in the source completed tensor algebra. A supplied arbitrary representation still needs the faithful separating family and compatible continuous action.",
     ["rational admissible Hodge-Tate source", "all m,n not one cutoff", "completed degree topology", "right-action reversal", "no native representation supplied"]),
]


def finite_completed_probe(cutoff=4):
    """One exact finite probe bundle, not proof of the source analytic theorem."""
    if type(cutoff) is not int or not 1 <= cutoff <= 8:
        raise ValueError("fixed small degree cutoff required")
    x, y = (1,), (0, 1)  # Both end in e1 and therefore lie in W.
    r_xy = tuple(reversed(x + y))
    r_y_r_x = tuple(reversed(y)) + tuple(reversed(x))
    r_x_r_y = tuple(reversed(x)) + tuple(reversed(y))
    assert r_xy == r_y_r_x and r_xy != r_x_r_y
    hidden_word = (0,) * cutoff + (1,)
    visible_low = () if len(hidden_word) > cutoff else hidden_word
    visible_next = hidden_word if len(hidden_word) <= cutoff + 1 else ()
    assert not visible_low and visible_next
    harmonic_y2 = {"1 tensor y2": 1, "y1 tensor y1": 1, "y2 tensor 1": 1}
    primitive_y2 = {"1 tensor y2": 1, "y2 tensor 1": 1}
    assert harmonic_y2.get("y1 tensor y1") == 1 and "y1 tensor y1" not in primitive_y2
    return {"cutoff": cutoff, "right_action": {"R(xy)": r_xy, "R(y)R(x)": r_y_r_x,
             "wrong_R(x)R(y)": r_x_r_y},
            "finite_cutoff_hostile": {"word": hidden_word, "vanishes_through_degree": cutoff,
                                     "detected_in_degree": cutoff + 1},
            "harmonic_y2": harmonic_y2, "wrong_primitive_y2": primitive_y2,
            "authority": "exact finite free-word arithmetic; not a KZ/Hodge theorem or native solid map"}


def run():
    freeze = json.loads((ROOT / "theory285-compression-freeze.json").read_text())
    cards = {c["id"]: c for c in load_pool(freeze)}
    questions = {q["id"]: q for q in freeze["questions"]}
    reviews = []
    for qid, role_name, cid, classification, anchor, reason, guards in DECISIONS:
        card, question = cards[cid], questions[qid]
        role = next(r for r in question["roles"] if r["name"] == role_name)
        pointer = {"source_digest": card["source"]["sha256"], "payload_digest": card["source_payload_sha256"]}
        if file_sha(ROOT / card["source"]["path"]) != pointer["source_digest"]:
            raise ValueError("source bytes changed")
        record = SimpleNamespace(id=cid, label_tokens=frozenset(), feature_tokens=words(card["text"]),
                                 route_tokens=frozenset(), guard_tokens=frozenset(),
                                 pointer=pointer, status="reviewed source recipe; target unresolved")
        review = {"record_id": cid, "role": role_name, "question": qid,
                  "receiver": question["receiver"], **pointer,
                  "reviewer": "Theory285 fresh blind sentinel, subsequently conditioned exact-source reader",
                  "source_anchor": anchor, "guards": guards, "classification": classification,
                  "reason": reason, "native_binding": False}
        gate = source_role(record, role, question, review)
        if gate["disposition"] != classification:
            raise ValueError("manual attestation gate rejected: " + str(gate))
        # A role-valid source attestation still has no target certificate.
        reviews.append({"attestation": review, "v2_gate": gate, "target_native_certificate": None})
    # Verify the concrete missing-digest hostile against the same real role.
    bad = deepcopy(record)
    bad.pointer = {"unrelated": True}
    hostile = source_role(bad, role, question, review)
    assert hostile["disposition"] == "rejected-missing-or-malformed-source-pin"
    return {"schema": "Theory285CompressionRoleAdjudication-v1",
            "question_freeze_sha256": file_sha(ROOT / "theory285-compression-freeze.json"),
            "selection_sha256": file_sha(ROOT / "theory285-compression-selection.json"),
            "code_sha256": file_sha(__file__), "reviews": reviews,
            "primary_source": {"path": "../poly-assist/sources/arxiv/2609.21356/source/dsr_defect.tex",
                "sha256": file_sha(ROOT / "../poly-assist/sources/arxiv/2609.21356/source/dsr_defect.tex"),
                "read_only": True, "anchors": ["163-247", "505-643", "947-1015", "1090-1167", "1250-1387"]},
            "unique_reviewed_source_families": 3, "unique_role_decisions": 6,
            "per_arm": {arm: {"manual_role_calls": 4, "native_defect_probe_calls": 0,
                        "completed_source_finite_probe_calls": 1, "useful_source_partial_roles": 1,
                        "native_producers": 0, "hard_gate_discharges": 0}
                        for arm in freeze["arms"]},
            "probe": finite_completed_probe(), "missing_digest_hostile": hostile,
            "novelty_origin": "manual questions and separately reserved known Markarian source; not autonomous retrieval discovery",
            "automatic_promotions": 0}


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
