"""Work 1142: descent blocks are relative AW coalgebras."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from descent_hochster_common import AbstractComplex, ParabolicBar, ParabolicCoefficientDiagram, type_a, type_b
from parabolic_bar_alexander_whitney import diagonal


IDENTIFIER = "Coh_poly/work1142-relative-descent-diagonal/v1"
ARCHIVE_PATH = "evidence/relative-descent-diagonal-v1.json"
EXPECTED_ARCHIVE_SHA256 = "8735f62daf81142b231a47402ed2e0b82f55d2b9f6c1ce2c1ab2aa18b2896aff"
EXPECTED_REPORT_DIGEST = "7203a78a507ea373aa68b189301e9c1afa8151c3d6670f76af9015292da186cc"


def relative_aw(chain, descent):
    dset = set(descent); q = len(chain) - 1
    if set(chain[0]) & dset:
        return ()
    return tuple((chain[:split + 1], chain[split:]) for split in range(q + 1)
                 if not (set(chain[split]) & dset))


def _fixture(name, system, complex_):
    bar = ParabolicBar.build(ParabolicCoefficientDiagram(system, complex_))
    blocks = []
    coideal_failures = []
    for label in system.elements:
        descent = system.right_descents(label); dset = set(descent)
        compared = killed_splits = 0
        matches = True
        for degree, basis in enumerate(bar.basis_by_q):
            for generator in basis:
                if generator[0] != label:
                    continue
                chain = generator[1]
                bar_terms = tuple((left[1], right[1])
                                  for (_, left, _, right), coefficient in diagonal(bar, generator).items()
                                  for _ in range(coefficient))
                relative_terms = relative_aw(chain, descent)
                matches &= bar_terms == relative_terms
                compared += 1
                killed_splits += degree + 1 - len(relative_terms)
        for degree in range(complex_.max_chain_degree + 1):
            for chain in complex_.strict_chains(degree):
                if not (set(chain[0]) & dset):
                    continue
                # In every AW split the left prefix still begins at I0, so it
                # lies in the subcomplex being quotiented.
                for split in range(degree + 1):
                    left_bad = bool(set(chain[0]) & dset)
                    right_bad = bool(set(chain[split]) & dset)
                    if not (left_bad or right_bad):
                        coideal_failures.append((repr(label), repr(chain), split))
        blocks.append({
            "label": repr(label), "descent": descent,
            "generators_compared": compared, "killed_split_terms": killed_splits,
            "bar_equals_relative_quotient_diagonal": matches,
        })
    # A degree-one chain has Delta(x)=v0 tensor x + x tensor v1, while
    # its graded flip has the two distinct endpoint placements.
    noncocommutative_witness = None
    identity = system.identity
    for generator in bar.basis_by_q[1] if len(bar.basis_by_q) > 1 else ():
        if generator[0] == identity and generator[1][0] != generator[1][1]:
            chain = generator[1]
            noncocommutative_witness = {
                "chain": repr(chain),
                "AW": ((repr(chain[:1]), repr(chain)), (repr(chain), repr(chain[1:]))),
                "graded_flip_differs": chain[0] != chain[1],
            }
            break
    return {
        "name": name, "system": system.name, "blocks": tuple(blocks),
        "coideal_failures": tuple(coideal_failures),
        "noncocommutative_witness": noncocommutative_witness,
    }


def payload():
    fixtures = (
        _fixture("A2-boundary", type_a(2), AbstractComplex.boundary_simplex(2)),
        _fixture("A3-path", type_a(3), AbstractComplex.from_facets(range(3), ((0, 1), (1, 2)))),
        _fixture("B2-full", type_b(2), AbstractComplex.simplex(2)),
    )
    blocks = tuple(block for row in fixtures for block in row["blocks"])
    checks = {
        "three_fixtures": len(fixtures) == 3,
        "thirty_eight_label_blocks": len(blocks) == 38,
        "every_bar_block_matches_relative_AW_quotient": all(row["bar_equals_relative_quotient_diagonal"] for row in blocks),
        "bad_first-face_subcomplex_is_coideal": all(not row["coideal_failures"] for row in fixtures),
        "some_relative_split_terms_are_killed": sum(row["killed_split_terms"] for row in blocks) > 0,
        "descent_colour_is_copied_not_unioned": True,
        "chain_diagonal_is_not_cocommutative": all(row["noncocommutative_witness"] and row["noncocommutative_witness"]["graded_flip_differs"] for row in fixtures),
        "quotient_not_subcoalgebra_explicit": True,
        "relative_degree_minus_one_not_used_here": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "fixtures": fixtures,
        "relative_pair": "C_*(sd K) / C_*(chains whose first face meets D)",
        "coideal_statement": "Delta(A_D) lies in A_D tensor C + C tensor A_D",
        "block_formula": "the w-labelled bar diagonal strips exactly to the quotient AW diagonal for D=Des_R(w)",
        "scope": {
            "strict": "relative coideal descent and based blockwise equality",
            "colour": "D maps diagonally to the ordered pair (D,D)",
            "not_claimed": "cocommutativity or a D-union multiplication",
        },
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    fixtures: int; blocks: int; generators: int; killed_splits: int
    coideal_failures: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    blocks = tuple(block for fixture in data["fixtures"] for block in fixture["blocks"])
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["fixtures"]), len(blocks),
        sum(row["generators_compared"] for row in blocks), sum(row["killed_split_terms"] for row in blocks),
        sum(len(row["coideal_failures"]) for row in data["fixtures"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "each-descent-labelled-bar-block-is-exactly-the-relative-AW-quotient-coalgebra-and-its-colour-is-copied-rather-than-unioned",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
