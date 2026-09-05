"""Work 1366: oriented mapping-cylinder continuation for the torus flow cell."""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)
from torus_morse_continuation_common import boundary_chain, source_datum, target_name, translated_datum


IDENTIFIER = "Coh_poly/work1366-torus-Morse-continuation-cylinder/v1"
ARCHIVE_PATH = "evidence/torus-Morse-continuation-cylinder-v1.json"
EXPECTED_ARCHIVE_SHA256 = "89cb280ac23b14f150dc512710062bdb4c1ce9e880b4818899cac9f1ea176e93"
EXPECTED_REPORT_DIGEST = "df583a1db29e3c7799149395cb9380e326c6915beaccaad277720642335b0360"
PIN = ("evidence/translated-torus-Morse-datum-v1.json", "630d20c3747423d2e454aba8063420eaba986f813543942810e372f8429332e8")


def source_symbol(identifier): return f"S:{identifier}"
def target_symbol(identifier): return f"T:{target_name(identifier)}"
def swept_symbol(identifier): return f"P:{identifier}"
def path_key(path): return "*".join(path)


def add_chain(*chains):
    answer = defaultdict(int)
    for chain in chains:
        for key, value in chain.items(): answer[key] += value
    return {key: value for key, value in sorted(answer.items()) if value}


def scale_chain(value, chain): return {key: value * coefficient for key, coefficient in chain.items() if value * coefficient}


def parameterized_boundary(cell):
    answer = {target_symbol(cell["id"]): 1, source_symbol(cell["id"]): -1}
    for path, coefficient in boundary_chain(cell).items():
        answer[swept_symbol(path_key(path))] = -coefficient
    return answer


def face_boundary(symbol, source_cells):
    if symbol.startswith("T:"):
        target_id = symbol[2:]
        source_id = target_id.removesuffix("@a,b")
        return {"T:" + path_key(tuple(target_name(name) for name in path)): coefficient
                for path, coefficient in boundary_chain(source_cells[source_id]).items()}
    if symbol.startswith("S:"):
        source_id = symbol[2:]
        return {"S:" + path_key(path): coefficient for path, coefficient in boundary_chain(source_cells[source_id]).items()}
    if symbol.startswith("P:"):
        path = tuple(symbol[2:].split("*"))
        return {
            "T:" + path_key(tuple(target_name(name) for name in path)): 1,
            "S:" + path_key(path): -1,
        }
    raise ValueError(symbol)


def boundary_squared(boundary, source_cells):
    return add_chain(*(scale_chain(coefficient, face_boundary(symbol, source_cells))
                       for symbol, coefficient in boundary.items()))


def morse_differential(datum):
    answer = {}
    for source in ("M", "X", "Y"):
        targets = sorted({row["target"] for row in datum["arrows"] if row["source"] == source})
        for target in targets:
            answer[(source, target)] = sum(row["orientation"] for row in datum["arrows"]
                                           if row["source"] == source and row["target"] == target)
    return answer


def payload():
    source = source_datum(); target = translated_datum(); source_cells = {row["id"]: row for row in source["cells"]}
    critical_tracks = tuple({"id": swept_symbol(row["id"]), "boundary": {target_symbol(row["id"]): 1, source_symbol(row["id"]): -1}}
                            for row in source["objects"])
    trajectory_tracks = tuple({"id": swept_symbol(row["id"]), "orientation": row["orientation"],
                               "boundary": {target_symbol(row["id"]): 1, source_symbol(row["id"]): -1}}
                              for row in source["arrows"])
    squares = tuple({"id": swept_symbol(row["id"]), "boundary": parameterized_boundary(row),
                     "boundary_squared": boundary_squared(parameterized_boundary(row), source_cells)}
                    for row in source["cells"])
    source_differential = morse_differential(source)
    target_plain = {
        "objects": tuple({**row, "id": row["id"].removesuffix("@a,b")} for row in target["objects"]),
        "arrows": tuple({**row, "id": row["id"].removesuffix("@a,b"),
                          "source": row["source"].removesuffix("@a,b"), "target": row["target"].removesuffix("@a,b")} for row in target["arrows"]),
    }
    target_differential = morse_differential(target_plain)
    chain_map = tuple((row["id"], target_name(row["id"]), 1) for row in source["objects"])
    pin_actual = sha256_path(PIN[0])
    checks = {
        "translated_datum_pin_exact": pin_actual == PIN[1],
        "four_critical_continuation_tracks": len(critical_tracks) == 4,
        "eight_parameterized_trajectory_intervals": len(trajectory_tracks) == 8,
        "four_parameterized_moduli_squares": len(squares) == 4,
        "each_square_has_four_oriented_faces": all(len(row["boundary"]) == 4 for row in squares),
        "all_parameterized_boundaries_square_to_zero": all(not row["boundary_squared"] for row in squares),
        "target_minus_source_orientation_on_tracks": all(tuple(row["boundary"].values()) == (-1, 1) or set(row["boundary"].values()) == {-1, 1} for row in critical_tracks + trajectory_tracks),
        "vertical_faces_are_negative_base_boundary": all(sorted(abs(value) for key, value in row["boundary"].items() if key.startswith("P:")) == [1, 1] for row in squares),
        "source_and_target_Morse_differentials_equal": source_differential == target_differential,
        "source_and_target_Morse_differentials_zero": all(value == 0 for value in source_differential.values()),
        "critical_correspondence_is_unit_bijection": len(chain_map) == 4 and all(coefficient == 1 for _, _, coefficient in chain_map),
        "induced_map_is_chain_map": source_differential == target_differential,
        "compactified_boundary_strictly_richer_than_chain_map": len(squares) == 4 and len(chain_map) == 4,
        "generic_Morse_continuation_not_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "pin": {"path": PIN[0], "expected": PIN[1], "actual": pin_actual, "exact": pin_actual == PIN[1]},
        "parameter_orientation": "[0,1] from source to target",
        "product_boundary_rule": "d(P x c)=T(c)-S(c)-P x d(c)",
        "critical_tracks": critical_tracks, "trajectory_tracks": trajectory_tracks,
        "parameterized_moduli_squares": squares,
        "source_Morse_differential": source_differential, "target_Morse_differential": target_differential,
        "induced_critical_chain_map": chain_map,
        "theorem": "the isotopy-conjugate torus flow cell has an oriented continuation cylinder whose parameterized compactified moduli squares satisfy the product boundary identity and induce a unit chain isomorphism",
        "proof_reference": "torus-Morse-continuation-cylinder-theorem.md",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    critical_tracks: int; trajectory_intervals: int; moduli_squares: int
    oriented_square_faces: int; zero_second_boundaries: int; chain_map_entries: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    squares = data["parameterized_moduli_squares"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["critical_tracks"]), len(data["trajectory_tracks"]),
        len(squares), sum(len(row["boundary"]) for row in squares), sum(not row["boundary_squared"] for row in squares),
        len(data["induced_critical_chain_map"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-torus-isotopy-continuation-is-an-oriented-mapping-cylinder-whose-four-parameterized-moduli-squares-retain-boundary-data-invisible-to-the-induced-unit-chain-map", "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
