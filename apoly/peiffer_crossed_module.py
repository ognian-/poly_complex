"""Work 517: exact free-pre-crossed-module certificate for the Peiffer cell."""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path

from nested_peiffer_carrier import build_archive as build_source_archive
from nested_relative_quotient import collapse_direct, collapse_f, collapse_g_after_f, push_path
from typed_coherence_complex_format import (
    expand_occurrence, free_reduce, inverse_path, occurrence_key,
    peiffer_tokens, reduce_face_tokens,
)


IDENTIFIER = "Coh_poly/work517-peiffer-crossed-module-certificate/v1"
EXPECTED_REPORT_DIGEST = "39d8d41a4797e47878545977f99ad4a6fff31f6c32bb8364d51bd7c0cabe442c"
ARCHIVE_PATH = "evidence/peiffer-crossed-module-certificate-v1.json"
EXPECTED_ARCHIVE_SHA256 = "5a84c2aaf8d7ffe7456a42fadb1f7842715c1a1597524babb81fbe5759d2a22b"
EXPECTED_ARCHIVE_SEMANTIC_DIGEST = "0da3ccfde1253dbc62f0c54e6e3ce1a5c7f0bd6a1ac5e4fd494e29450896bfe7"
SOURCE_PINS = (
    ("work-516.md", "f40708e7e5aeef1389acaf741b803c76fdc6d3defdd09c2a9c4825fa13d19683"),
    ("apoly/nested_relative_quotient.py", "31d0e6cd32adc3aa1d60e00844a669780d5f2b10bfc83e786426b3d868083f07"),
    ("evidence/nested-relative-quotient-v1.json", "7cd638087208010371ee2395a1fb4cad1011237116510157f2de370fe4f9ed04"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def _path_tuple(path):
    return tuple((row["edge"], row["orientation"])
                 if isinstance(row, dict) else tuple(row) for row in path)


def _token_tuple(token):
    return token["face"], token["orientation"], _path_tuple(token["whisker"])


def token_inverse(token):
    answer = deepcopy(token)
    answer["orientation"] *= -1
    return answer


def boundary(tokens, faces):
    result = []
    for token in tokens:
        result.extend(expand_occurrence(token, faces))
    return result


def acted_occurrence(path, token):
    result = deepcopy(token)
    result["whisker"] = [
        {"edge": edge, "orientation": orientation}
        for edge, orientation in free_reduce(list(path) + list(token["whisker"]))
    ]
    return result


def peiffer_word(left, right, faces):
    left_boundary = expand_occurrence(left, faces)
    return [
        deepcopy(left), deepcopy(right), token_inverse(left),
        token_inverse(acted_occurrence(left_boundary, right)),
    ]


def naive_commutator(left, right):
    return [deepcopy(left), deepcopy(right), token_inverse(left), token_inverse(right)]


def wrong_inverse_action_word(left, right, faces):
    left_boundary = expand_occurrence(left, faces)
    return [
        deepcopy(left), deepcopy(right), token_inverse(left),
        token_inverse(acted_occurrence(inverse_path(left_boundary), right)),
    ]


def linearization(tokens, face_ids):
    counts = {face_id: 0 for face_id in face_ids}
    for token in tokens:
        counts[token["face"]] += token["orientation"]
    return tuple((face_id, counts[face_id]) for face_id in sorted(counts))


def peiffer_quotient_reduce(tokens, faces):
    """Apply the defining Peiffer rewrite once, then free-reduce tokens."""
    if len(tokens) != 4:
        raise ValueError("canonical Peiffer length")
    left, right, left_inverse, acted_inverse = tokens
    if occurrence_key(left) != occurrence_key(left_inverse) or left_inverse["orientation"] != -1:
        raise ValueError("left conjugation pattern")
    expected_acted = acted_occurrence(expand_occurrence(left, faces), right)
    if occurrence_key(expected_acted) != occurrence_key(acted_inverse):
        raise ValueError("acted occurrence pattern")
    replacement = [expected_acted, deepcopy(acted_inverse)]
    return reduce_face_tokens(replacement)


def transport_token(token, collapsed):
    answer = deepcopy(token)
    answer["whisker"] = push_path(answer["whisker"], collapsed)
    return answer


def transport_tokens(tokens, collapsed):
    return [transport_token(token, collapsed) for token in tokens]


def _fixture(archive):
    faces = {row["id"]: row for row in archive["faces"]}
    cell = next(row for row in archive["three_cells"] if row["id"] == "peiffer-rs")
    certificate = cell["peiffer_certificate"]
    left, right = certificate["left"], certificate["right"]
    return faces, left, right


def _stage_row(name, archive):
    faces, left, right = _fixture(archive)
    canonical = peiffer_word(left, right, faces)
    stored = peiffer_tokens(next(row for row in archive["three_cells"]
                                  if row["id"] == "peiffer-rs"), faces)
    naive = naive_commutator(left, right)
    wrong = wrong_inverse_action_word(left, right, faces)
    return {
        "stage": name,
        "left": _token_tuple(left),
        "right": _token_tuple(right),
        "canonical_tokens": tuple(_token_tuple(row) for row in canonical),
        "stored_matches_canonical": tuple(_token_tuple(row) for row in stored)
                                    == tuple(_token_tuple(row) for row in canonical),
        "canonical_token_normal_length": len(reduce_face_tokens(canonical)),
        "canonical_boundary": _path_tuple(boundary(canonical, faces)),
        "canonical_boundary_normal": _path_tuple(free_reduce(boundary(canonical, faces))),
        "peiffer_quotient_normal_length": len(peiffer_quotient_reduce(canonical, faces)),
        "canonical_linearization": linearization(canonical, faces),
        "naive_boundary_normal": _path_tuple(free_reduce(boundary(naive, faces))),
        "naive_linearization": linearization(naive, faces),
        "wrong_inverse_action_boundary_normal": _path_tuple(
            free_reduce(boundary(wrong, faces))),
        "wrong_inverse_action_linearization": linearization(wrong, faces),
    }


def _naturality_row(source_name, target_name, source, target, collapsed):
    source_faces, source_left, source_right = _fixture(source)
    target_faces, target_left, target_right = _fixture(target)
    source_word = peiffer_word(source_left, source_right, source_faces)
    target_word = peiffer_word(target_left, target_right, target_faces)
    pushed_word = transport_tokens(source_word, collapsed)
    source_left_boundary = expand_occurrence(source_left, source_faces)
    target_left_boundary = expand_occurrence(target_left, target_faces)
    source_acted = acted_occurrence(source_left_boundary, source_right)
    target_acted = acted_occurrence(target_left_boundary, target_right)
    pushed_boundary = push_path(source_left_boundary, collapsed)
    return {
        "map": f"{source_name}->{target_name}",
        "boundary_natural": _path_tuple(pushed_boundary) == _path_tuple(target_left_boundary),
        "action_natural": _token_tuple(transport_token(source_acted, collapsed))
                          == _token_tuple(target_acted),
        "peiffer_word_natural": tuple(_token_tuple(row) for row in pushed_word)
                                == tuple(_token_tuple(row) for row in target_word),
    }


def _equivariance_row(source):
    faces, left, right = _fixture(source)
    h = [{"edge": "a", "orientation": 1}]
    original = peiffer_word(left, right, faces)
    globally_acted = [acted_occurrence(h, token) for token in original]
    acted_left = acted_occurrence(h, left)
    acted_right = acted_occurrence(h, right)
    rebuilt = peiffer_word(acted_left, acted_right, faces)
    return {
        "action_path": _path_tuple(h),
        "global_action_tokens": tuple(_token_tuple(row) for row in globally_acted),
        "rebuilt_tokens": tuple(_token_tuple(row) for row in rebuilt),
        "equivariant": tuple(_token_tuple(row) for row in globally_acted)
                       == tuple(_token_tuple(row) for row in rebuilt),
    }


def _evidence_payload():
    source = build_source_archive()
    middle = collapse_f(source)
    root = collapse_g_after_f(middle)
    direct = collapse_direct(source)
    stage_rows = (
        _stage_row("source", source),
        _stage_row("middle", middle),
        _stage_row("root", root),
    )
    naturality = (
        _naturality_row("source", "middle", source, middle, {"f"}),
        _naturality_row("middle", "root", middle, root, {"g"}),
        _naturality_row("source", "root", source, direct, {"f", "g"}),
    )
    return {
        "format_version": "Coh_poly/peiffer-crossed-module-evidence/v1",
        "identifier": "Coh_poly/work517-peiffer-crossed-module-evidence/v1",
        "convention": {
            "base_action": "left",
            "boundary_of_acted_generator": "boundary(^w F)=w boundary(F) w^-1",
            "peiffer_word": "P Q P^-1 (^{boundary(P)} Q)^-1",
            "semantic_quotient": "free-pre-crossed-module/mod-Peiffer",
        },
        "stage_rows": stage_rows,
        "naturality_rows": naturality,
        "base_action_equivariance": _equivariance_row(source),
        "boundary_map": "free-pre-crossed face word -> based free edge group",
        "ordinary_shadow": "face exponent sums only",
    }


def build_evidence_archive():
    payload = _evidence_payload()
    payload["archive_digest"] = _digest(payload)
    return payload


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    archive_semantic_digest: str
    stages: tuple[str, ...]
    canonical_token_lengths: tuple[int, ...]
    canonical_boundary_normal_lengths: tuple[int, ...]
    peiffer_quotient_normal_lengths: tuple[int, ...]
    canonical_linearizations_zero: tuple[bool, ...]
    naive_commutator_boundary_lengths: tuple[int, ...]
    naive_commutator_linearizations_zero: tuple[bool, ...]
    wrong_inverse_action_boundary_lengths: tuple[int, ...]
    naturality_checks: int
    naturality_failures: int
    base_action_equivariant: bool
    stored_certificate_matches: tuple[bool, ...]
    ordinary_shadow_distinguishes_validity: bool
    complete_crossed_resolution_claimed: bool
    nonzero_pi2_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    evidence = build_evidence_archive()
    rows = evidence["stage_rows"]
    naturality_values = [value for row in evidence["naturality_rows"]
                         for key, value in row.items() if key.endswith("_natural")]
    canonical_zero = tuple(all(value == 0 for _, value in row["canonical_linearization"])
                           for row in rows)
    naive_zero = tuple(all(value == 0 for _, value in row["naive_linearization"])
                       for row in rows)
    raw = (json.dumps(evidence, sort_keys=True, indent=2, ensure_ascii=True)
           + "\n").encode("ascii")
    sha = hashlib.sha256(raw).hexdigest()
    committed_ok = True
    if check_committed:
        path = _root() / ARCHIVE_PATH
        committed_ok = path.exists() and path.read_bytes() == raw
    checks = (
        all(row["stored_matches_canonical"] for row in rows),
        all(row["canonical_token_normal_length"] == 4 for row in rows),
        all(not row["canonical_boundary_normal"] for row in rows),
        all(row["peiffer_quotient_normal_length"] == 0 for row in rows),
        all(canonical_zero),
        all(row["naive_boundary_normal"] for row in rows),
        all(naive_zero),
        all(row["wrong_inverse_action_boundary_normal"] for row in rows),
        all(naturality_values), evidence["base_action_equivariance"]["equivariant"],
        committed_ok,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, sha, evidence["archive_digest"],
        tuple(row["stage"] for row in rows),
        tuple(row["canonical_token_normal_length"] for row in rows),
        tuple(len(row["canonical_boundary_normal"]) for row in rows),
        tuple(row["peiffer_quotient_normal_length"] for row in rows),
        canonical_zero,
        tuple(len(row["naive_boundary_normal"]) for row in rows), naive_zero,
        tuple(len(row["wrong_inverse_action_boundary_normal"]) for row in rows),
        len(naturality_values), sum(not value for value in naturality_values),
        evidence["base_action_equivariance"]["equivariant"],
        tuple(row["stored_matches_canonical"] for row in rows), False, False, False,
        sum(not check for check in checks),
        "the-recorded-four-token-word-is-irreducible-in-the-free-pre-crossed-module-has-trivial-edge-boundary-and-reduces-only-after-one-defining-Peiffer-rewrite-it-is-equivariant-under-base-group-action-and-natural-under-both-staged-and-direct-forest-quotients-whereas-the-naive-commutator-and-inverse-action-variants-have-the-same-zero-ordinary-linearization-but-nontrivial-free-edge-boundary",
        "",
    ))


def verify(report, freeze_digest=True, check_committed=True):
    expected_ok = (not freeze_digest or (
        report.digest == EXPECTED_REPORT_DIGEST
        and report.archive_sha256 == EXPECTED_ARCHIVE_SHA256
        and report.archive_semantic_digest == EXPECTED_ARCHIVE_SEMANTIC_DIGEST
    ))
    committed_ok = (not check_committed or
                    (_root() / report.archive_path).exists() and
                    hashlib.sha256((_root() / report.archive_path).read_bytes()).hexdigest()
                    == report.archive_sha256)
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.stages == ("source", "middle", "root")
        and report.canonical_token_lengths == (4, 4, 4)
        and report.canonical_boundary_normal_lengths == (0, 0, 0)
        and report.peiffer_quotient_normal_lengths == (0, 0, 0)
        and all(report.canonical_linearizations_zero)
        and all(length > 0 for length in report.naive_commutator_boundary_lengths)
        and all(report.naive_commutator_linearizations_zero)
        and all(length > 0 for length in report.wrong_inverse_action_boundary_lengths)
        and report.naturality_failures == 0 and report.base_action_equivariant
        and all(report.stored_certificate_matches)
        and not report.ordinary_shadow_distinguishes_validity
        and not report.complete_crossed_resolution_claimed
        and not report.nonzero_pi2_claimed
        and report.digest == _digest(replace(report, digest=""))
        and expected_ok and committed_ok
    )


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed=check_committed)
    if not verify(report, freeze_digest, check_committed):
        raise AssertionError("Work 517 Peiffer crossed-module certificate")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check(False, False)), indent=2, sort_keys=True))
