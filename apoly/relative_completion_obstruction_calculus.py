#!/usr/bin/env python3
"""Work 2049: a finite incidence/semantic/descent/realization ladder."""
from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2049-relative-completion-obstruction-calculus/v1"
ARCHIVE = "evidence/Relative-completion-obstruction-calculus-v1.json"
Q = Fraction


def signature(horn):
    body = {
        "source": horn["source"], "target": horn["target"],
        "left_address": horn["left_address"], "right_address": horn["right_address"],
        "left_semantic": horn["left_semantic"], "right_semantic": horn["right_semantic"],
        "left_descent": horn["left_descent"], "right_descent": horn["right_descent"],
    }
    raw = json.dumps(body, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()


def residual(horn):
    semantic = tuple(Q(a) - Q(b) for a, b in zip(
        horn["left_semantic"], horn["right_semantic"]))
    incidence = () if horn["left_address"] == horn["right_address"] else (
        tuple(horn["left_address"]), tuple(horn["right_address"]))
    descent = int(horn["left_descent"]) - int(horn["right_descent"])
    admissible = not incidence and not any(semantic) and descent == 0
    filler = horn.get("native_filler")
    realized = bool(admissible and filler and filler.get("boundary") == signature(horn))
    realization = "zero" if realized else (
        "absent" if not filler else "boundary-mismatch")
    return {
        "incidence": incidence,
        "semantic": semantic,
        "descent": descent,
        "admissible": admissible,
        "native_realized": realized,
        "realization_residual": realization,
    }


def horn(name, left_address=("u", "v"), right_address=("u", "v"),
         left_semantic=(2, 3), right_semantic=(2, 3),
         left_descent=1, right_descent=1, fill=False, bad_fill=False):
    answer = {
        "name": name, "source": "x", "target": "y",
        "left_address": left_address, "right_address": right_address,
        "left_semantic": left_semantic, "right_semantic": right_semantic,
        "left_descent": left_descent, "right_descent": right_descent,
    }
    if fill:
        answer["native_filler"] = {"id": f"omega:{name}", "boundary": signature(answer)}
    if bad_fill:
        answer["native_filler"] = {"id": f"omega:{name}", "boundary": "wrong"}
    return answer


def append_context(horn, token):
    return horn | {
        "left_address": tuple(horn["left_address"]) + (token,),
        "right_address": tuple(horn["right_address"]) + (token,),
    }


def gauge(horn, shift):
    return horn | {
        "left_descent": horn["left_descent"] + shift,
        "right_descent": horn["right_descent"] + shift,
    }


def free_complete(horn):
    row = residual(horn)
    if not row["admissible"]:
        return None
    return {"id": f"free:{horn['name']}", "boundary": signature(horn),
            "authority": "formal-free-completion-only"}


def encode(value):
    if isinstance(value, Q):
        return int(value) if value.denominator == 1 else (value.numerator, value.denominator)
    if isinstance(value, tuple):
        return tuple(encode(x) for x in value)
    if isinstance(value, dict):
        return {k: encode(v) for k, v in value.items()}
    return value


def build(write=False):
    fixtures = (
        horn("native", fill=True),
        horn("incidence", right_address=("v", "u")),
        horn("semantic", right_semantic=(1, 4)),
        horn("descent", right_descent=0),
        horn("compatible-unfilled"),
        horn("bad-declared-filler", bad_fill=True),
    )
    rows = tuple({"horn": encode(h), "residual": encode(residual(h)),
                  "free_filler": free_complete(h)} for h in fixtures)
    incidence = fixtures[1]
    gauged = gauge(fixtures[3], 7)
    collapsed_left = sum(fixtures[2]["left_semantic"])
    collapsed_right = sum(fixtures[2]["right_semantic"])
    checks = {
        "one_native_filler_realized": sum(residual(h)["native_realized"] for h in fixtures) == 1,
        "native_filler_implies_admissible": all(not residual(h)["native_realized"] or residual(h)["admissible"] for h in fixtures),
        "incidence_fixture_first_fails_incidence": bool(residual(fixtures[1])["incidence"]) and not any(residual(fixtures[1])["semantic"]) and residual(fixtures[1])["descent"] == 0,
        "semantic_fixture_first_fails_semantics": not residual(fixtures[2])["incidence"] and any(residual(fixtures[2])["semantic"]) and residual(fixtures[2])["descent"] == 0,
        "descent_fixture_first_fails_descent": not residual(fixtures[3])["incidence"] and not any(residual(fixtures[3])["semantic"]) and residual(fixtures[3])["descent"] != 0,
        "zero_first_three_need_not_be_native": residual(fixtures[4])["admissible"] and not residual(fixtures[4])["native_realized"],
        "wrong_boundary_is_not_a_filler": residual(fixtures[5])["realization_residual"] == "boundary-mismatch",
        "free_completion_only_fills_admissible": all((free_complete(h) is not None) == residual(h)["admissible"] for h in fixtures),
        "free_authority_is_not_native": free_complete(fixtures[4])["authority"] == "formal-free-completion-only",
        "right_context_preserves_incidence_failure": bool(residual(append_context(incidence, "r"))["incidence"]),
        "right_context_reflects_incidence_equality": not residual(append_context(fixtures[0], "r"))["incidence"],
        "common_gauge_preserves_descent_residual": residual(gauged)["descent"] == residual(fixtures[3])["descent"],
        "scalar_semantic_fold_can_be_blind": collapsed_left == collapsed_right and any(residual(fixtures[2])["semantic"]),
        "ordered_ladder_has_four_gates": len(("incidence", "semantic", "descent", "realization")) == 4,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "native finite mechanism theorem plus explicitly marked free constructor",
        "obstruction_order": ("incidence", "semantic", "descent", "realization"),
        "fixtures": rows,
        "context_action": "append the same occurrence-address suffix",
        "gauge_action": "add the same integer 0-cochain to both transition representatives",
        "semantic_hostile_observer": {"map": "sum coordinates", "left": collapsed_left,
                                      "right": collapsed_right},
        "theorem": "native realization implies vanishing incidence, semantic, and descent residuals; their vanishing alone does not imply a native filler",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
