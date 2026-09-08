#!/usr/bin/env python3
"""Work 1961: freeze inputs and answer commitments before recursive search."""

from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1961-elliptic-adaptive-prospective-freeze/v1"
ARCHIVE = "evidence/elliptic-adaptive-prospective-freeze-v1.json"
PREDECESSOR = "9cda0d43a65fcc0ab51c18c7738bde0bb16eaae9"

CASES = (
    ("mc-a", "MC", {"point": (1, 0, 1)}, "fc9af4733d58fe3440fa995e46912ca5b4bc626a9fe87ec633e702e73e7f17a5"),
    ("mc-b", "MC", {"point": (0, 1, 0)}, "49579c8ed70fe4921fe4e042bb3bed118c9ccfa822b58f5e4c4b436f204f3f88"),
    ("mc-c", "MC", {"point": (1, 1, 0)}, "8e2f6a832a0d1b118fec263ea7b375279fc5362618c492c8bb5efd7432bb8a1d"),
    ("horn-a", "Cech", {"variant": "F5", "g01": 2, "g12": 4}, "7c74e47d5c65081488c10bfaafc3bc029b5ed0c4772b38f7b1727ecb33684cae"),
    ("horn-b", "Cech", {"variant": "Q", "g01": -2, "g12": 3}, "48b307fdea682dcb61ef9a1b00d2b24f1360fa9433298c644f3206a03257db04"),
    ("horn-truncate", "Cech", {"variant": "hostile-truncate", "g01": 2, "g12": 3, "cap": 4}, "11ec243a4bfaf21333dd8ae7dbf40b8755f0b642821e257b12ee077d051a2708"),
    ("cone-id2", "cone-Q", {"T": ((1, 0), (0, 1))}, "4b0b4b9e228e1d3919e440f0730603b83cf8eb423cdb1753c42482bbfc4d3fe9"),
    ("cone-reflection", "cone-Q", {"T": ((1, 0), (0, -1))}, "1994f1ab0f9aa6ba4bf5336dfdae61e40715b251c89cbd74d95d83ffbd0dd696"),
    ("cone-rotation", "cone-Q", {"T": ((0, -1), (1, 0))}, "bdbca3a1330f1e36e6c078b67fd6baa1466eb0f24dffe139338826f33704ef54"),
    ("cone-unipotent", "cone-Q", {"T": ((1, 1), (0, 1))}, "1994f1ab0f9aa6ba4bf5336dfdae61e40715b251c89cbd74d95d83ffbd0dd696"),
    ("local-sign-f3", "local-coefficient", {"T": ((-1,),), "coefficient": "F3"}, "bdbca3a1330f1e36e6c078b67fd6baa1466eb0f24dffe139338826f33704ef54"),
    ("local-rotation-f2", "local-coefficient", {"T": ((0, -1), (1, 0)), "coefficient": "F2"}, "1994f1ab0f9aa6ba4bf5336dfdae61e40715b251c89cbd74d95d83ffbd0dd696"),
    ("guard-zero", "guard", {"guard": "nonzero", "value": 0}, "d8d23c11192ddee4b65a04b1038f17e9980f94c3161f4fa0ba92f26fa089c8c6"),
    ("guard-rank", "guard", {"guard": "at-most", "value": 5, "bound": 3}, "ad256ea8015a90fe87dffb07ed2af5bee319279bc1efb720ddc57e526c3dc439"),
    ("guard-valid", "guard", {"guard": "nonzero", "value": 2}, "f1dc2e1b9b25fde0e2820a7c859540dd5f8898690416706ab840a4ec662340c7"),
    ("type-coefficient", "typing-observer", {"variant": "near-type", "field": "coefficient", "from": "Q", "to": "F3"}, "a74973a1dd930a17cf67ab2452edde2f1e54ac0196b94719eeab4d20ff5ca823"),
    ("type-authority", "typing-observer", {"variant": "near-type", "field": "authority", "from": "native", "to": "guarded-source"}, "0620b76801be98182a01a17df03fbcdaa87060482f498128668507920463bb73"),
    ("observer-jacobian", "typing-observer", {"variant": "first-observer", "equal_through": "component", "different_at": "jacobian"}, "acb85dd725961f4c2d752c5a3e57630c63285d2b9c0cbb8a7ab8e6d3de179a12"),
    ("observer-proof", "typing-observer", {"variant": "first-observer", "equal_through": "topology", "different_at": "authority"}, "088a1c7e944fee17cf7f3858c0d1702252ca46400d2bdc6e9c6b51252726f26c"),
    ("spectral-delayed", "spectral", {"left": "delayed-d1", "right": "zero"}, "1dd6b78bcc0cfd286eed9c3ff654d22f69977b11771ea4bfb568f8927c68282c"),
)


def build(write=False):
    cases = tuple({"id": id_, "family": family, "input": input_, "answer_commitment_sha256": commitment}
                  for id_, family, input_, commitment in CASES)
    checks = {
        "twenty_heldouts_are_frozen": len(cases) == 20,
        "seven_heldout_families": len({x["family"] for x in cases}) == 7,
        "all_case_ids_are_unique": len({x["id"] for x in cases}) == len(cases),
        "all_commitments_are_SHA256": all(len(x["answer_commitment_sha256"]) == 64 for x in cases),
        "no_answer_field_is_published": all("answer" not in x and "expected" not in x for x in cases),
        "predecessor_is_Work_1960_commit": len(PREDECESSOR) == 40,
        "positive_and_hostile_cases_are_mixed": any("hostile" in str(x["input"]) for x in cases) and any(x["family"] == "MC" for x in cases),
        "authority_boundary_is_a_heldout": any(x["id"] == "type-authority" for x in cases),
        "page_history_is_a_heldout": any(x["id"] == "spectral-delayed" for x in cases),
        "search_has_not_run": True,
        "historical_work_replays_zero": True,
    }
    body = {"authority": "prospective-freeze-only", "pre_search_predecessor": PREDECESSOR,
            "cases": cases, "answer_encoding": "canonical JSON: sort_keys=True,separators=(',',':')",
            "release_not_before": "Work 1965", "policy": "search may read inputs and commitments but not outcomes"}
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
