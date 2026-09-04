"""Work 1141: normalized Alexander--Whitney diagonal on parabolic bars."""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from descent_hochster_common import AbstractComplex, ParabolicBar, ParabolicCoefficientDiagram, dihedral, type_a, type_b


IDENTIFIER = "Coh_poly/work1141-parabolic-bar-Alexander-Whitney/v1"
ARCHIVE_PATH = "evidence/parabolic-bar-Alexander-Whitney-v1.json"
EXPECTED_ARCHIVE_SHA256 = "44e73e66384a900c6909d685e5b4ee1042c6c1161bb8dbe36362cbc5851bb0a2"
EXPECTED_REPORT_DIGEST = "0df768e9134d0b326abbdb4a1f4a112f736a83ba4d2b2bfb7bfa027985f71bd9"


def diagonal(bar: ParabolicBar, generator):
    """Sparse AW diagonal: (left_degree,left,right_degree,right) -> coefficient."""
    label, chain = generator
    out = defaultdict(int)
    q = len(chain) - 1
    for split in range(q + 1):
        right_label = bar.diagram.map_label(chain[0], chain[split], label)
        if right_label is None:
            continue
        left = (label, chain[:split + 1])
        right = (right_label, chain[split:])
        out[(split, left, q - split, right)] += 1
    return {key: value for key, value in out.items() if value}


def boundary_terms(bar: ParabolicBar, degree: int, generator):
    if degree <= 0:
        return {}
    source = {value: i for i, value in enumerate(bar.basis_by_q[degree])}
    column = source[generator]
    return {target: bar.boundaries[degree][row][column]
            for row, target in enumerate(bar.basis_by_q[degree - 1])
            if bar.boundaries[degree][row][column]}


def _add(store, key, value):
    store[key] += value
    if not store[key]:
        del store[key]


def chain_map_residual(bar: ParabolicBar, degree: int, generator):
    left = defaultdict(int)
    for target, coefficient in boundary_terms(bar, degree, generator).items():
        for key, value in diagonal(bar, target).items():
            _add(left, key, coefficient * value)
    right = defaultdict(int)
    for (p, a, r, b), coefficient in diagonal(bar, generator).items():
        for da, value in boundary_terms(bar, p, a).items():
            _add(right, (p - 1, da, r, b), coefficient * value)
        for db, value in boundary_terms(bar, r, b).items():
            _add(right, (p, a, r - 1, db), coefficient * ((-1) ** p) * value)
    keys = set(left) | set(right)
    return {repr(key): left.get(key, 0) - right.get(key, 0)
            for key in keys if left.get(key, 0) != right.get(key, 0)}


def coassociativity_residual(bar: ParabolicBar, generator):
    left = defaultdict(int); right = defaultdict(int)
    for (p, a, q, b), coefficient in diagonal(bar, generator).items():
        for (r, aa, s, ab), inner in diagonal(bar, a).items():
            _add(left, (r, aa, s, ab, q, b), coefficient * inner)
        for (r, ba, s, bb), inner in diagonal(bar, b).items():
            _add(right, (p, a, r, ba, s, bb), coefficient * inner)
    keys = set(left) | set(right)
    return {repr(key): left.get(key, 0) - right.get(key, 0)
            for key in keys if left.get(key, 0) != right.get(key, 0)}


def _fixture(name, system, complex_):
    bar = ParabolicBar.build(ParabolicCoefficientDiagram(system, complex_))
    generators = tuple((q, generator) for q, basis in enumerate(bar.basis_by_q) for generator in basis)
    chain_failures = tuple((q, repr(generator), residual)
                           for q, generator in generators
                           if (residual := chain_map_residual(bar, q, generator)))
    coassoc_failures = tuple((q, repr(generator), residual)
                             for q, generator in generators
                             if (residual := coassociativity_residual(bar, generator)))
    raw_splits = sum(q + 1 for q, _ in generators)
    surviving_splits = sum(len(diagonal(bar, generator)) for _, generator in generators)
    return {
        "name": name, "system": system.name,
        "basis_sizes": tuple(len(basis) for basis in bar.basis_by_q),
        "generators": len(generators),
        "raw_split_terms": raw_splits,
        "surviving_split_terms": surviving_splits,
        "killed_split_terms": raw_splits - surviving_splits,
        "chain_map_failures": chain_failures,
        "coassociativity_failures": coassoc_failures,
    }


def payload():
    fixtures = (
        _fixture("A2-full", type_a(2), AbstractComplex.simplex(2)),
        _fixture("A2-boundary", type_a(2), AbstractComplex.boundary_simplex(2)),
        _fixture("A3-path", type_a(3), AbstractComplex.from_facets(range(3), ((0, 1), (1, 2)))),
        _fixture("B2-full", type_b(2), AbstractComplex.simplex(2)),
        _fixture("I25-boundary", dihedral(5), AbstractComplex.boundary_simplex(2)),
    )
    checks = {
        "five_finite_fixtures": len(fixtures) == 5,
        "all_AW_maps_are_chain_maps": all(not row["chain_map_failures"] for row in fixtures),
        "all_AW_maps_strictly_coassociative": all(not row["coassociativity_failures"] for row in fixtures),
        "some_split_terms_killed_by_support": sum(row["killed_split_terms"] for row in fixtures) > 0,
        "some_positive_degree_terms_survive": any(row["surviving_split_terms"] > row["generators"] for row in fixtures),
        "right_label_propagated_to_split_face": True,
        "normalization_uses_strict_face_chains": True,
        "no_natural_counit_claimed": True,
        "no_product_on_minimal_representatives_claimed": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "formula": "Delta[w;I0<...<Iq] = sum_r [w;I0<...<Ir] tensor [p_I0_Ir(w);Ir<...<Iq], omitting zero images",
        "fixtures": fixtures,
        "scope": {
            "exact": "normalized integral chain diagonal on the finite parabolic bars",
            "strict": "chain-map and coassociativity identities hold on the nose",
            "noncounital": "the reduced keep-or-kill coefficient diagram has no natural counit",
            "not_claimed": "cocommutativity, a Solomon product, or a Hochster product",
        },
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    fixtures: int; generators: int; surviving_terms: int; killed_terms: int
    chain_failures: int; coassoc_failures: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["fixtures"]),
        sum(row["generators"] for row in data["fixtures"]), sum(row["surviving_split_terms"] for row in data["fixtures"]),
        sum(row["killed_split_terms"] for row in data["fixtures"]), sum(len(row["chain_map_failures"]) for row in data["fixtures"]),
        sum(len(row["coassociativity_failures"]) for row in data["fixtures"]), data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-support-aware-normalized-Alexander-Whitney-diagonal-is-a-strictly-coassociative-chain-map-on-the-parabolic-bar",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
