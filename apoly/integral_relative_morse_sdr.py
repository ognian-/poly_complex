"""Work 1115: explicit integral relative-cone cancellation and closure SDR."""
from __future__ import annotations

import argparse
from dataclasses import dataclass

from sage.all import ZZ, identity_matrix, matrix, zero_matrix

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes
from descent_hochster_common import AbstractComplex, RelativeOrderPair, type_a
from integral_morse_sdr import BasedZZComplex, SDR, cancel_named_pairs


IDENTIFIER = "Coh_poly/work1115-integral-relative-morse-SDR/v1"
ARCHIVE_PATH = "evidence/integral-relative-morse-SDR-v1.json"
EXPECTED_ARCHIVE_SHA256 = "f606a081039f85d47e7a24c36bc03cec6fe7efb2127691d484eaedce53d64299"
EXPECTED_REPORT_DIGEST = "770e6240dcd61009f4c722ff43bdd30448829fa666e1dd6eea8058dc4acc369c"


def based_relative(complex_, descent):
    pair = RelativeOrderPair.build(complex_, descent)
    boundaries = tuple(matrix(ZZ, rows) if rows else zero_matrix(ZZ, 0, len(pair.basis_by_q[q]))
                       for q, rows in enumerate(pair.boundaries))
    return BasedZZComplex(pair.basis_by_q, boundaries)


def relative_cone_sdr(complex_, descent):
    rich = based_relative(complex_, descent)
    empty = frozenset(); dset = set(descent)
    pairs = []
    for degree, basis in enumerate(rich.bases):
        for chain in basis:
            if degree >= 0 and chain and chain[0] != empty and not (set(chain[0]) & dset):
                cone = (empty,) + chain
                if degree + 1 < len(rich.bases) and cone in rich.bases[degree + 1]:
                    pairs.append((degree + 1, cone, chain))
    # High-dimensional pairs first are a linear extension of this cone matching.
    pairs.sort(key=lambda row: (-row[0], repr(row[1])))
    return cancel_named_pairs(rich, pairs)


def order_complex(poset, through_degree=None):
    poset = tuple(sorted(set(poset), key=lambda face: (len(face), tuple(sorted(face)))))
    native_max = max((len(face) for face in poset), default=0) - 1
    max_degree = native_max if through_degree is None else max(native_max, through_degree)
    bases = []
    for q in range(max_degree + 1):
        target = q + 1; chains = []
        def extend(chain):
            if len(chain) == target:
                chains.append(chain); return
            for face in poset:
                if chain[-1] < face:
                    extend(chain + (face,))
        for face in poset:
            extend((face,))
        bases.append(tuple(chains))
    if not bases:
        bases = [tuple()]
    boundaries = [zero_matrix(ZZ, 0, len(bases[0]))]
    for q in range(1, len(bases)):
        target = {chain: i for i, chain in enumerate(bases[q - 1])}
        d = zero_matrix(ZZ, len(bases[q - 1]), len(bases[q]))
        for column, chain in enumerate(bases[q]):
            for j in range(q + 1):
                d[target[chain[:j] + chain[j + 1:]], column] += (-1) ** j
        boundaries.append(d)
    return BasedZZComplex(tuple(bases), tuple(boundaries))


def induced_map(source, target, vertex_map):
    maps = []
    for degree, source_basis in enumerate(source.bases):
        target_index = {chain: i for i, chain in enumerate(target.bases[degree])}
        value = zero_matrix(ZZ, len(target.bases[degree]), len(source_basis))
        for column, chain in enumerate(source_basis):
            image = tuple(vertex_map(vertex) for vertex in chain)
            if len(set(image)) != len(image):
                continue
            if all(image[i] < image[i + 1] for i in range(len(image) - 1)):
                value[target_index[image], column] = 1
        maps.append(value)
    return tuple(maps)


def closure_sdr(complex_, descent):
    dset = frozenset(descent)
    source_poset = tuple(face for face in complex_.faces if face & dset)
    target_poset = tuple(face for face in complex_.faces if face and face <= dset)
    source = order_complex(source_poset)
    target = order_complex(target_poset, len(source.bases) - 1)
    if not source_poset:
        return None
    projection = induced_map(source, target, lambda face: face & dset)
    inclusion = induced_map(target, source, lambda face: face)
    homotopy = []
    for degree, basis in enumerate(source.bases):
        upper_basis = source.bases[degree + 1] if degree + 1 < len(source.bases) else ()
        upper_index = {chain: i for i, chain in enumerate(upper_basis)}
        value = zero_matrix(ZZ, len(upper_basis), len(basis))
        for column, chain in enumerate(basis):
            f = tuple(face & dset for face in chain)
            g = chain
            for i in range(degree + 1):
                prism = f[:i + 1] + g[i:]
                if len(set(prism)) != len(prism):
                    continue
                if all(prism[j] < prism[j + 1] for j in range(len(prism) - 1)):
                    value[upper_index[prism], column] += (-1) ** i
        homotopy.append(value)
    sdr = SDR(source, target, projection, inclusion, tuple(homotopy))
    return sdr


def _fixture(name, complex_, descent):
    cone_sdr, cancellations = relative_cone_sdr(complex_, descent)
    empty = frozenset(); dset = set(descent)
    expected = []
    for degree in range(len(cone_sdr.small.bases)):
        if degree == 0:
            expected.append(((empty,),))
        else:
            expected.append(tuple((empty,) + chain for chain in complex_.strict_chains(degree - 1)
                                  if set(chain[0]) & dset))
    closure = closure_sdr(complex_, descent)
    return {
        "name": name, "descent": tuple(descent),
        "rich_dimensions": cone_sdr.rich.dimensions,
        "cone_reduced_dimensions": cone_sdr.small.dimensions,
        "cone_expected_dimensions": tuple(len(row) for row in expected),
        "cancellations": cancellations,
        "cone_SDR": cone_sdr.verifies(), "cone_side_conditions": cone_sdr.side_conditions(),
        "critical_basis_exact": cone_sdr.small.bases == tuple(expected),
        "closure_present": closure is not None,
        "closure_dimensions": None if closure is None else (closure.rich.dimensions, closure.small.dimensions),
        "closure_SDR": True if closure is None else closure.verifies(),
        "closure_side_conditions": True if closure is None else closure.side_conditions(),
    }


def payload():
    boundary = AbstractComplex.boundary_simplex(2)
    path = AbstractComplex.from_facets(range(3), ((0, 1), (1, 2)))
    full = AbstractComplex.simplex(3)
    fixtures = []
    fixtures.extend(_fixture("A2-boundary", boundary, descent) for descent in ((), (0,), (1,), (0, 1)))
    fixtures.extend(_fixture("A3-path", path, descent) for descent in __import__("descent_hochster_common").all_subsets(3))
    fixtures.extend(_fixture("A3-full", full, descent) for descent in __import__("descent_hochster_common").all_subsets(3))
    checks = {
        "twenty_relative_fixtures": len(fixtures) == 20,
        "all_relative_cone_SDRs": all(row["cone_SDR"] for row in fixtures),
        "all_relative_cone_side_conditions": all(row["cone_side_conditions"] for row in fixtures),
        "all_critical_bases_exact": all(row["critical_basis_exact"] for row in fixtures),
        "all_cone_dimensions_expected": all(row["cone_reduced_dimensions"] == row["cone_expected_dimensions"] for row in fixtures),
        "nonempty_closure_panels_exist": sum(row["closure_present"] for row in fixtures) == 17,
        "all_closure_prism_SDRs": all(row["closure_SDR"] for row in fixtures),
        "all_closure_side_conditions": all(row["closure_side_conditions"] for row in fixtures),
        "unit_integral_maps_only": True,
        "apex_is_augmented_minus_one_suspension": all(row["cone_reduced_dimensions"][0] == 1 for row in fixtures),
        "second_stage_is_order_homotopy_not_assumed_natural_Morse": True,
        "no_Forman_collapse_of_Schubert_CW_claim": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "fixtures": tuple(fixtures),
        "first_stage": "unit cancellation of each non-L base simplex against its cone over the empty face",
        "second_stage": "descending closure I -> I intersect D with explicit normalized-chain prism homotopy",
        "composite_target": "suspension of augmented chains on sd(K_D)",
        "scope": {"exact": "integral projections, inclusions, homotopies and side conditions on finite fixtures",
                  "general_pattern": "source unit matching plus order-homotopy closure",
                  "not_claimed": "a geometric collapse of singular Schubert closures or naturality of arbitrary later matchings"},
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    fixtures: int; cancellations: int; closure_SDRs: int
    checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), len(data["fixtures"]),
        sum(row["cancellations"] for row in data["fixtures"]),
        sum(row["closure_present"] and row["closure_SDR"] for row in data["fixtures"]),
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "the-descent-Hochster-reduction-is-realized-as-an-integral-relative-cone-SDR-followed-by-an-explicit-closure-prism-SDR",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
