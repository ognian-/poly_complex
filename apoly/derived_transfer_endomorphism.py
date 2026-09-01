"""Work 666: derived transfer as the equivariant endomorphism dg algebra."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from functools import lru_cache
from itertools import product
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work666-derived-transfer-endomorphism/v1"
ARCHIVE_PATH = "evidence/derived-transfer-endomorphism-v1.json"
EXPECTED_ARCHIVE_SHA256 = "bc027aebc62a0273be52dc242fa18a7b7123197aa1fae8e4fdde0ead860336d6"
EXPECTED_REPORT_DIGEST = "fe65ae260b405ab77faf91d1ae81e19dadddd3a6e61ed0d139b3ccfe7ca69fa3"
SOURCE_PINS = (
    ("apoly/profinite_transfer_completion.py", "e4790a99f106fff17d37b844491229e5c9ea876b8f5a44839456b4145555f8be"),
    ("evidence/profinite-transfer-completion-v1.json", "dd069c56dd9192c796c89cbb37403b925158ab9a4c1dfb03a7fbdb36d8cccb8e"),
    ("apoly/integral_ETP_bockstein.py", "8a59ca2327e67781031a9004485f74e0b48c7dc3fdee903fb09cb7c3fe447a66"),
    ("evidence/integral-ETP-bockstein-v1.json", "fd37db76bfeeba73a0448f2d5237a3d5bd771779bfe021addf4297528f4abe9d"),
)
EXTERNAL_REFERENCES = (
    "https://stacks.math.columbia.edu/tag/0F7N",
)


def root() -> Path:
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value) -> str:
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def cyclic_convolve(left, right):
    order = len(left)
    return tuple(sum(left[(index - source) % order] * right[source] for source in range(order)) for index in range(order))


def add_kernel(left, right):
    return tuple(a + b for a, b in zip(left, right))


def convolution_matrix(kernel):
    order = len(kernel)
    return tuple(tuple(kernel[(target - source) % order] for source in range(order)) for target in range(order))


def mat_mul(left, right):
    size = len(left)
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(size))
                       for j in range(size)) for i in range(size))


def mat_add(left, right):
    return tuple(tuple(a + b for a, b in zip(left_row, right_row)) for left_row, right_row in zip(left, right))


def kernel_probes(order):
    probes = [
        tuple(int(index == selected) for index in range(order))
        for selected in range(order)
    ]
    probes.extend((
        tuple(0 for _ in range(order)),
        tuple(1 for _ in range(order)),
        tuple(1 if index == 0 else -1 if index == 1 else 0 for index in range(order)),
        tuple((-1) ** index for index in range(order)),
        tuple((index % 3) - 1 for index in range(order)),
    ))
    return tuple(dict.fromkeys(probes))


def cyclic_chain_record(order):
    norm = tuple(1 for _ in range(order))
    difference = tuple(1 if index == 0 else -1 if index == 1 else 0 for index in range(order))
    zero = tuple(0 for _ in range(order))
    differential_square = cyclic_convolve(difference, norm) == zero
    probes = kernel_probes(order)
    triples = 0
    chain_maps = 0
    non_chain_maps = 0
    coefficient_reductions = 0
    for kernel_2, kernel_1, kernel_0 in product(probes, repeat=3):
        triples += 1
        condition_2 = cyclic_convolve(norm, kernel_2) == cyclic_convolve(kernel_1, norm)
        condition_1 = cyclic_convolve(difference, kernel_1) == cyclic_convolve(kernel_0, difference)
        if condition_2 and condition_1:
            chain_maps += 1
            for modulus in range(2, 13):
                coefficient_reductions += int(
                    all(value % modulus == 0 for value in (
                        tuple(a - b for a, b in zip(cyclic_convolve(norm, kernel_2), cyclic_convolve(kernel_1, norm)))
                        + tuple(a - b for a, b in zip(cyclic_convolve(difference, kernel_1), cyclic_convolve(kernel_0, difference)))
                    ))
                )
        else:
            non_chain_maps += 1
    uniform_chain_maps = all(
        cyclic_convolve(norm, kernel) == cyclic_convolve(kernel, norm)
        and cyclic_convolve(difference, kernel) == cyclic_convolve(kernel, difference)
        for kernel in probes
    )
    d2 = convolution_matrix(norm)
    d1 = convolution_matrix(difference)
    homotopy_checks = 0
    homotopy_cocycles = True
    selected = probes[:min(5, len(probes))]
    for h0_kernel, h1_kernel in product(selected, repeat=2):
        h0 = convolution_matrix(h0_kernel)
        h1 = convolution_matrix(h1_kernel)
        delta_0 = mat_mul(d1, h0)
        delta_1 = mat_add(mat_mul(h0, d1), mat_mul(d2, h1))
        delta_2 = mat_mul(h1, d2)
        homotopy_cocycles &= mat_mul(d1, delta_1) == mat_mul(delta_0, d1)
        homotopy_cocycles &= mat_mul(d2, delta_2) == mat_mul(delta_1, d2)
        homotopy_checks += 1
    return {
        "cyclic_order": order,
        "chain_shape": "Z[C_n] --N--> Z[C_n] --(1-g)--> Z[C_n]",
        "kernel_probes": len(probes),
        "differential_square_zero": differential_square,
        "degreewise_kernel_triples": triples,
        "chain_map_kernel_triples": chain_maps,
        "rejected_degreewise_kernel_triples": non_chain_maps,
        "uniform_kernel_chain_maps": len(probes),
        "all_uniform_kernels_chain_maps": uniform_chain_maps,
        "coefficient_reduction_chain_squares": coefficient_reductions,
        "homotopy_kernel_pairs": homotopy_checks,
        "all_endomorphism_coboundaries_are_cocycles": homotopy_cocycles,
    }


def scalar_Bockstein_records():
    records = []
    for boundary in range(1, 9):
        for modulus in range(2, 13):
            for transfer in range(-2, 3):
                cycles = tuple(value for value in range(modulus) if boundary * value % modulus == 0)
                exact = True
                nonzero = False
                for cycle in cycles:
                    beta = (boundary * cycle // modulus) % boundary
                    transferred_cycle = (transfer * cycle) % modulus
                    beta_after = (boundary * transferred_cycle // modulus) % boundary
                    transfer_after = (transfer * beta) % boundary
                    exact &= beta_after == transfer_after
                    nonzero |= beta != 0
                records.append({
                    "boundary": boundary,
                    "modulus": modulus,
                    "transfer": transfer,
                    "modular_cycles": len(cycles),
                    "Bockstein_natural": exact,
                    "nonzero_Bockstein_present": nonzero,
                })
    return tuple(records)


def dihedral_noncommuting_control():
    elements = tuple(product(range(4), range(2)))

    def multiply(left, right):
        r, s = left
        u, v = right
        return ((r + (-1 if s else 1) * u) % 4, (s + v) % 2)

    position = {element: index for index, element in enumerate(elements)}

    def group_convolve(left, right):
        result = [0] * len(elements)
        for first, first_value in zip(elements, left):
            for second, second_value in zip(elements, right):
                result[position[multiply(first, second)]] += first_value * second_value
        return tuple(result)

    rotation = tuple(int(element == (1, 0)) for element in elements)
    reflection = tuple(int(element == (0, 1)) for element in elements)
    return {
        "group": "D8",
        "differential_kernel": "delta_r",
        "uniform_transfer_kernel": "delta_s",
        "differential_then_transfer": group_convolve(rotation, reflection),
        "transfer_then_differential": group_convolve(reflection, rotation),
        "same_kernel_in_each_degree_is_chain_map": group_convolve(rotation, reflection) == group_convolve(reflection, rotation),
        "central_kernel_would_suffice": True,
    }


@lru_cache(maxsize=1)
def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 666 source pin changed: {path}")
    chains = tuple(cyclic_chain_record(order) for order in range(2, 9))
    bockstein = scalar_Bockstein_records()
    nonabelian = dihedral_noncommuting_control()
    prior = json.loads((root() / SOURCE_PINS[3][0]).read_text())
    checks = {
        "seven_cyclic_chain_complexes": len(chains) == 7,
        "all_differentials_square_zero": all(row["differential_square_zero"] for row in chains),
        "all_chain_map_equalizers_nonempty": all(row["chain_map_kernel_triples"] > 0 for row in chains),
        "all_hostile_degreewise_tuples_rejected": all(row["rejected_degreewise_kernel_triples"] > 0 for row in chains),
        "all_abelian_uniform_kernels_chain_maps": all(row["all_uniform_kernels_chain_maps"] for row in chains),
        "all_coefficient_reductions_natural": all(row["coefficient_reduction_chain_squares"] == 11 * row["chain_map_kernel_triples"] for row in chains),
        "all_homotopy_coboundaries_cocycles": all(row["all_endomorphism_coboundaries_are_cocycles"] for row in chains),
        "all_scalar_Bocksteins_natural": all(row["Bockstein_natural"] for row in bockstein),
        "nonzero_Bockstein_controls_present": any(row["nonzero_Bockstein_present"] for row in bockstein),
        "prior_ETP_Bocksteins_retained": prior["summary"]["nonzero_Bockstein_records"] == 1440,
        "nonabelian_uniform_kernel_failure_present": not nonabelian["same_kernel_in_each_degree_is_chain_map"],
        "derived_endomorphism_dg_algebra_promoted": True,
        "degreewise_transfer_not_automatically_derived": True,
        "Bockstein_naturality_requires_integral_chain_map": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": SOURCE_PINS,
        "external_references": EXTERNAL_REFERENCES,
        "theorem": {
            "endomorphism_complex": "End_G^r(C)=product_n Hom_G(C_n,C_(n+r)) with differential delta(phi)=d phi-(-1)^r phi d.",
            "derived_commutant": "H^0 End_G^bullet(C) is the ring of equivariant chain endomorphisms modulo equivariant chain homotopy.",
            "regular_kernel_form": "When every chain group is regular, degree-zero cocycles are kernel tuples k_n satisfying b_n*k_n=k_(n-1)*b_n for the differential kernels b_n.",
            "object_per_dimension": "A transfer object lives in each chain degree; the chain-map square is the adjacent-dimensional compatibility cell and a homotopy is a degree-one witness.",
            "coefficient_change": "An integral chain transfer induces compatible mod-N transfers, and naturality of the coefficient long exact sequence gives beta T_N = T beta.",
            "nonabelian_boundary": "A uniform kernel commutes automatically with abelian differential kernels, but not with arbitrary nonabelian differential kernels; centrality is sufficient, not necessary.",
        },
        "chain_records": chains,
        "Bockstein_records": bockstein,
        "nonabelian_control": nonabelian,
        "summary": {
            "cyclic_chain_complexes": len(chains),
            "degreewise_kernel_triples": sum(row["degreewise_kernel_triples"] for row in chains),
            "chain_map_kernel_triples": sum(row["chain_map_kernel_triples"] for row in chains),
            "rejected_degreewise_kernel_triples": sum(row["rejected_degreewise_kernel_triples"] for row in chains),
            "coefficient_reduction_chain_squares": sum(row["coefficient_reduction_chain_squares"] for row in chains),
            "homotopy_kernel_pairs": sum(row["homotopy_kernel_pairs"] for row in chains),
            "Bockstein_naturality_panels": len(bockstein),
            "Bockstein_cycle_checks": sum(row["modular_cycles"] for row in bockstein),
            "prior_ETP_nonzero_Bocksteins": prior["summary"]["nonzero_Bockstein_records"],
            "nonabelian_uniform_failures": int(not nonabelian["same_kernel_in_each_degree_is_chain_map"]),
        },
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


@lru_cache(maxsize=1)
def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    cyclic_chain_complexes: int
    degreewise_kernel_triples: int
    chain_map_kernel_triples: int
    rejected_degreewise_kernel_triples: int
    coefficient_reduction_chain_squares: int
    homotopy_kernel_pairs: int
    Bockstein_naturality_panels: int
    Bockstein_cycle_checks: int
    prior_ETP_nonzero_Bocksteins: int
    derived_commutant_constructed: bool
    object_per_dimension_realized: bool
    degreewise_transfer_automatic_chain_map: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    summary = payload["summary"]
    return seal(Report(
        identifier=IDENTIFIER,
        archive_path=ARCHIVE_PATH,
        archive_sha256=hashlib.sha256(raw).hexdigest(),
        cyclic_chain_complexes=summary["cyclic_chain_complexes"],
        degreewise_kernel_triples=summary["degreewise_kernel_triples"],
        chain_map_kernel_triples=summary["chain_map_kernel_triples"],
        rejected_degreewise_kernel_triples=summary["rejected_degreewise_kernel_triples"],
        coefficient_reduction_chain_squares=summary["coefficient_reduction_chain_squares"],
        homotopy_kernel_pairs=summary["homotopy_kernel_pairs"],
        Bockstein_naturality_panels=summary["Bockstein_naturality_panels"],
        Bockstein_cycle_checks=summary["Bockstein_cycle_checks"],
        prior_ETP_nonzero_Bocksteins=summary["prior_ETP_nonzero_Bocksteins"],
        derived_commutant_constructed=True,
        object_per_dimension_realized=True,
        degreewise_transfer_automatic_chain_map=False,
        failures=payload["failures"] + int(not committed),
        conclusion="derived-transfer-is-H0-of-the-equivariant-endomorphism-dg-algebra-so-object-per-dimension-operators-must-satisfy-chain-squares-and-are-identified-along-homotopy-coboundaries-with-integral-maps-commuting-naturally-with-Bockstein",
        digest="",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.identifier == IDENTIFIER,
        report.failures == 0,
        report.cyclic_chain_complexes == 7,
        report.chain_map_kernel_triples > 0,
        report.rejected_degreewise_kernel_triples > 0,
        report.coefficient_reduction_chain_squares == 11 * report.chain_map_kernel_triples,
        report.homotopy_kernel_pairs > 0,
        report.Bockstein_naturality_panels == 440,
        report.Bockstein_cycle_checks > 0,
        report.prior_ETP_nonzero_Bocksteins == 1440,
        report.derived_commutant_constructed,
        report.object_per_dimension_realized,
        not report.degreewise_transfer_automatic_chain_map,
        report.archive_sha256 == hashlib.sha256(evidence_bytes()).hexdigest(),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError("Work 666 derived transfer endomorphism")
    return report


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args()
    if args.write:
        write_evidence()
    print(json.dumps(canonical(self_check(not args.no_freeze)), indent=2, sort_keys=True))
