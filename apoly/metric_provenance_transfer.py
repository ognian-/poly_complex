"""Work 674: witness-retaining metric path transfer.

Shortest-path scalarization is lifted to labelled path terms.  A loose
quotient path glues at a quotient block and prices representative changes at
zero.  A charged path retains the vertical connector inside the shared fibre.
This identifies phantom shortening with a forgotten vertical cost and makes
nested metric contraction compositional before provenance is discarded.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
from itertools import permutations, product
import json
from pathlib import Path

from . import finite_metric_correspondence_fold as w673


IDENTIFIER = "Coh_poly/work674-metric-provenance-transfer/v1"
ARCHIVE_PATH = "evidence/metric-provenance-transfer-v1.json"
EXPECTED_REPORT_DIGEST = "704023a0333c699c27f1fd69db83aa1f2bbbfc1e022d1d66dc077cfc10521639"
SOURCE_PINS = (
    ("work-673.md", "48b80726284cdf2eb52a78d6c9dcdda6b0388e5fdea2c26efee2a07cd94987ed"),
    ("apoly/finite_metric_correspondence_fold.py", "0424a128c4c47c71dd51a817a697608a405f664410682e7d2d5718b8f777c511"),
    ("evidence/finite-metric-correspondence-fold-v1.json", "fa048431915b7fc018d3aeaf04701b065f220457fa072efd632fcfd976117a77"),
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


@dataclass(frozen=True, slots=True)
class ProvenanceTerm:
    edge_tokens: tuple[str, ...]
    switch_tokens: tuple[str, ...]
    edge_cost: int
    switch_cost: int

    @property
    def loose_cost(self):
        return self.edge_cost

    @property
    def charged_cost(self):
        return self.edge_cost + self.switch_cost


@dataclass(frozen=True, slots=True)
class ProvenancePolynomial:
    terms: frozenset[ProvenanceTerm]

    def __add__(self, other):
        return ProvenancePolynomial(self.terms | other.terms)

    def __mul__(self, other):
        return ProvenancePolynomial(frozenset(
            ProvenanceTerm(
                left.edge_tokens + right.edge_tokens,
                left.switch_tokens + right.switch_tokens,
                left.edge_cost + right.edge_cost,
                left.switch_cost + right.switch_cost,
            )
            for left in self.terms for right in other.terms
        ))

    def valuation(self, charged: bool):
        if not self.terms:
            return None
        return min(term.charged_cost if charged else term.loose_cost for term in self.terms)


def simple_paths(block_count, source, target):
    if source == target:
        return ((source,),)
    middle = tuple(i for i in range(block_count) if i not in (source, target))
    result = [(source, target)]
    for length in range(1, len(middle) + 1):
        result.extend((source, *chosen, target) for chosen in permutations(middle, length))
    return tuple(result)


def path_statistics(metric, fibres, path):
    if len(path) == 1:
        return 0, 0, 1, 1
    edge_choices = tuple(
        tuple((i, j, metric[i][j]) for i in fibres[a] for j in fibres[b])
        for a, b in zip(path, path[1:])
    )
    loose_min = sum(min(choice[2] for choice in choices) for choices in edge_choices)
    loose_count = 1
    for choices in edge_choices:
        best = min(choice[2] for choice in choices)
        loose_count *= sum(choice[2] == best for choice in choices)
    states = {}
    for i, j, cost in edge_choices[0]:
        key = (i, j)
        if key not in states or cost < states[key][0]:
            states[key] = (cost, 1)
        elif cost == states[key][0]:
            states[key] = (cost, states[key][1] + 1)
    for choices in edge_choices[1:]:
        next_states = {}
        for (_, previous_end), (previous_cost, previous_count) in states.items():
            for i, j, edge_cost in choices:
                cost = previous_cost + metric[previous_end][i] + edge_cost
                key = (i, j)
                if key not in next_states or cost < next_states[key][0]:
                    next_states[key] = (cost, previous_count)
                elif cost == next_states[key][0]:
                    next_states[key] = (cost, next_states[key][1] + previous_count)
        states = next_states
    charged_min = min(value[0] for value in states.values())
    charged_count = sum(value[1] for value in states.values() if value[0] == charged_min)
    return loose_min, charged_min, loose_count, charged_count


def explicit_polynomial(metric, fibres, path):
    edge_choices = tuple(
        tuple((i, j, metric[i][j]) for i in fibres[a] for j in fibres[b])
        for a, b in zip(path, path[1:])
    )
    terms = []
    for choices in product(*edge_choices):
        edge_tokens = tuple(f"e:{i}>{j}" for i, j, _ in choices)
        switch_tokens = tuple(
            f"v:{left[1]}>{right[0]}"
            for left, right in zip(choices, choices[1:])
        )
        terms.append(ProvenanceTerm(
            edge_tokens=edge_tokens,
            switch_tokens=switch_tokens,
            edge_cost=sum(choice[2] for choice in choices),
            switch_cost=sum(metric[left[1]][right[0]] for left, right in zip(choices, choices[1:])),
        ))
    return ProvenancePolynomial(frozenset(terms))


def compose_partition(first, second):
    return tuple(second[value] for value in first)


def regroup_kernel(matrix, first, second):
    composite = compose_partition(first, second)
    count = max(composite) + 1
    return tuple(
        tuple(tuple(
            (i, j, matrix[i][j])
            for i in range(len(matrix)) for j in range(len(matrix))
            if composite[i] == a and composite[j] == b
        ) for b in range(count))
        for a in range(count)
    )


@dataclass(frozen=True, slots=True)
class PhantomProvenance:
    fixture: str
    quotient_path: tuple[int, ...]
    terms: int
    loose_minimum: int
    charged_minimum: int
    forgotten_vertical_cost: int
    loose_minimizers: int
    charged_minimizers: int
    loose_minimizer_switch_profiles: tuple[int, ...]
    charged_minimizer_switch_profiles: tuple[int, ...]
    direct_fibre_minimum: int
    provenance_digest: str
    digest: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    metric_fixtures: int
    quotient_paths: int
    path_assignment_terms: int
    loose_valuation_checks: int
    loose_valuation_failures: int
    charged_lower_bound_checks: int
    charged_lower_bound_failures: int
    charged_closure_checks: int
    charged_closure_failures: int
    loose_closure_checks: int
    loose_closure_failures: int
    paths_with_positive_switch_defect: int
    total_forgotten_vertical_cost_at_path_minima: int
    provenance_semiring_law_checks: int
    provenance_semiring_law_failures: int
    nested_fold_cases: int
    nested_scalar_checks: int
    nested_scalar_failures: int
    nested_kernel_regroup_checks: int
    nested_kernel_regroup_failures: int
    selected_phantom: PhantomProvenance
    corpus_digest: str
    loose_quotient_identified_with_zero_cost_switches: bool
    charged_paths_called_source_geodesics: bool
    zero_cycle_completion_claimed: bool
    failures: int
    conclusion: str
    digest: str


def semiring_checks():
    atoms = tuple(ProvenancePolynomial(frozenset((ProvenanceTerm(
        (f"e:{i}",), (f"v:{i}",) if i % 2 else tuple(), i % 4 + 1, i % 3,
    ),))) for i in range(6))
    checks = failures = 0
    zero = ProvenancePolynomial(frozenset())
    for a, b, c in product(atoms[:4], repeat=3):
        claims = (
            (a + b) + c == a + (b + c),
            (a * b) * c == a * (b * c),
            a * (b + c) == a * b + a * c,
            (a + b) * c == a * c + b * c,
            a + zero == a,
            zero + a == a,
            (a + b).valuation(False) == min(a.valuation(False), b.valuation(False)),
            (a * b).valuation(False) == a.valuation(False) + b.valuation(False),
            (a + b).valuation(True) == min(a.valuation(True), b.valuation(True)),
            (a * b).valuation(True) == a.valuation(True) + b.valuation(True),
        )
        checks += len(claims)
        failures += sum(not claim for claim in claims)
    return checks, failures


def build_report():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 674 source pin changed: {path}")
    fixtures = w673.fixture_corpus()
    path_count = assignment_terms = loose_checks = loose_failures = 0
    charged_checks = charged_failures = charged_closure_checks = charged_closure_failures = 0
    loose_closure_checks = loose_closure_failures = positive_defects = total_defect = 0
    nested_cases = nested_scalar_checks = nested_scalar_failures = 0
    nested_kernel_checks = nested_kernel_failures = 0
    for fixture in fixtures:
        data = w673.quotient_data(fixture.metric, fixture.partition)
        block_count = len(data["fibres"])
        for source in range(block_count):
            for target in range(block_count):
                if source == target:
                    continue
                loose_values = []
                charged_values = []
                for path in simple_paths(block_count, source, target):
                    loose, charged, loose_count, charged_count = path_statistics(
                        fixture.metric, data["fibres"], path,
                    )
                    path_count += 1
                    assignment_terms += product_count(
                        len(data["fibres"][a]) * len(data["fibres"][b])
                        for a, b in zip(path, path[1:])
                    )
                    loose_checks += 1
                    loose_failures += loose != sum(data["raw"][a][b] for a, b in zip(path, path[1:]))
                    charged_checks += 1
                    charged_failures += charged < data["raw"][source][target]
                    positive_defects += charged > loose
                    total_defect += charged - loose
                    loose_values.append(loose)
                    charged_values.append(charged)
                loose_closure_checks += 1
                loose_closure_failures += min(loose_values) != data["closure"][source][target]
                charged_closure_checks += 1
                charged_closure_failures += min(charged_values) != data["raw"][source][target]
        if block_count >= 3:
            for second in w673.restricted_growth_strings(block_count):
                second_blocks = max(second) + 1
                if not (2 <= second_blocks < block_count):
                    continue
                nested_cases += 1
                composite = compose_partition(fixture.partition, second)
                direct = w673.quotient_data(fixture.metric, composite)
                staged = w673.quotient_data(data["closure"], second)
                nested_scalar_checks += 1
                nested_scalar_failures += direct["closure"] != staged["closure"]
                nested_kernel_checks += 1
                nested_kernel_failures += direct["kernel"] != regroup_kernel(fixture.metric, fixture.partition, second)
    semiring_law_checks, semiring_law_failures = semiring_checks()
    selected = next(row for row in fixtures if row.identifier == "line-0,1,7,8-q-0112")
    selected_data = w673.quotient_data(selected.metric, selected.partition)
    selected_path = (2, 1, 0)
    polynomial = explicit_polynomial(selected.metric, selected_data["fibres"], selected_path)
    loose_minimum = polynomial.valuation(False)
    charged_minimum = polynomial.valuation(True)
    loose_terms = tuple(term for term in polynomial.terms if term.loose_cost == loose_minimum)
    charged_terms = tuple(term for term in polynomial.terms if term.charged_cost == charged_minimum)
    phantom = seal(PhantomProvenance(
        fixture=selected.identifier,
        quotient_path=selected_path,
        terms=len(polynomial.terms),
        loose_minimum=loose_minimum,
        charged_minimum=charged_minimum,
        forgotten_vertical_cost=charged_minimum - loose_minimum,
        loose_minimizers=len(loose_terms),
        charged_minimizers=len(charged_terms),
        loose_minimizer_switch_profiles=tuple(sorted(term.switch_cost for term in loose_terms)),
        charged_minimizer_switch_profiles=tuple(sorted(term.switch_cost for term in charged_terms)),
        direct_fibre_minimum=selected_data["raw"][2][0],
        provenance_digest=digest(tuple(sorted(
            (term.edge_tokens, term.switch_tokens, term.edge_cost, term.switch_cost)
            for term in polynomial.terms
        ))),
        digest="",
    ))
    corpus_digest = digest(tuple(row.digest for row in fixtures))
    checks = (
        loose_failures == 0,
        charged_failures == 0,
        loose_closure_failures == 0,
        charged_closure_failures == 0,
        positive_defects > 0,
        semiring_law_failures == 0,
        nested_cases > 0,
        nested_scalar_failures == 0,
        nested_kernel_failures == 0,
        phantom.loose_minimum == 2,
        phantom.charged_minimum == phantom.direct_fibre_minimum == 8,
        phantom.forgotten_vertical_cost == 6,
    )
    return seal(Report(
        identifier=IDENTIFIER,
        source_pins=SOURCE_PINS,
        metric_fixtures=len(fixtures),
        quotient_paths=path_count,
        path_assignment_terms=assignment_terms,
        loose_valuation_checks=loose_checks,
        loose_valuation_failures=loose_failures,
        charged_lower_bound_checks=charged_checks,
        charged_lower_bound_failures=charged_failures,
        charged_closure_checks=charged_closure_checks,
        charged_closure_failures=charged_closure_failures,
        loose_closure_checks=loose_closure_checks,
        loose_closure_failures=loose_closure_failures,
        paths_with_positive_switch_defect=positive_defects,
        total_forgotten_vertical_cost_at_path_minima=total_defect,
        provenance_semiring_law_checks=semiring_law_checks,
        provenance_semiring_law_failures=semiring_law_failures,
        nested_fold_cases=nested_cases,
        nested_scalar_checks=nested_scalar_checks,
        nested_scalar_failures=nested_scalar_failures,
        nested_kernel_regroup_checks=nested_kernel_checks,
        nested_kernel_regroup_failures=nested_kernel_failures,
        selected_phantom=phantom,
        corpus_digest=corpus_digest,
        loose_quotient_identified_with_zero_cost_switches=True,
        charged_paths_called_source_geodesics=False,
        zero_cycle_completion_claimed=False,
        failures=sum(not check for check in checks),
        conclusion=(
            "ordinary-quotient-shortening-is-the-min-plus-valuation-obtained-"
            "by-pricing-representative-switches-at-zero-while-charged-"
            "provenance-retains-the-vertical-residual-and-nested-folds"
        ),
        digest="",
    ))


def product_count(values):
    result = 1
    for value in values:
        result *= value
    return result


def evidence_payload():
    report = build_report()
    checks = {
        "loose_path_valuation_exact": report.loose_valuation_failures == 0,
        "charged_paths_bound_direct_minimum": report.charged_lower_bound_failures == 0,
        "charged_closure_recovers_raw_minimum": report.charged_closure_failures == 0,
        "loose_closure_recovers_effective_metric": report.loose_closure_failures == 0,
        "positive_vertical_defects_exist": report.paths_with_positive_switch_defect > 0,
        "provenance_semiring_laws_exact": report.provenance_semiring_law_failures == 0,
        "nested_scalar_fold_exact": report.nested_scalar_failures == 0,
        "nested_full_kernel_regroup_exact": report.nested_kernel_regroup_failures == 0,
        "selected_phantom_explained": report.selected_phantom.forgotten_vertical_cost == 6,
        "loose_is_zero_switch_observer": report.loose_quotient_identified_with_zero_cost_switches,
        "charged_not_overnamed_geodesic": not report.charged_paths_called_source_geodesics,
        "no_unproved_zero_cycle_completion": not report.zero_cycle_completion_claimed,
        "internal_checks": report.failures == 0,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "report": canonical(report),
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), indent=2, sort_keys=True) + "\n").encode()


def write_evidence():
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


def self_check(freeze_digest=True, check_committed=True):
    report = build_report()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == evidence_bytes()
    )
    checks = (
        report.failures == 0,
        report.paths_with_positive_switch_defect > 0,
        report.nested_scalar_failures == 0,
        report.nested_kernel_regroup_failures == 0,
        report.provenance_semiring_law_failures == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
        committed,
    )
    if not all(checks):
        raise AssertionError("Work 674 metric provenance transfer")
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
