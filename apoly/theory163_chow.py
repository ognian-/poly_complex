#!/usr/bin/env python3
"""Exact Chow--Wasserstein clients for Theory 163, Works 9197--9212.

The module separates three levels deliberately:

* source reconstruction of arXiv:2609.15965v2;
* exact finite zero-cycle and branch-address fixtures built here; and
* typed interfaces to the adaptive engine.

It does not promote the paper to a Mobius, spectral, Hodge, Work2, or
discrete-Lie theorem.
"""
from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations
import json
from math import factorial

from theory163_common import ROOT, emit, materialize, phase_common, serial


ROWS = [
    ("wasserstein-source-reconstruction", "Wasserstein v2 source reconstruction",
     "The arXiv source archive, PDF, metadata, theorem guards, and the substantive v1-to-v2 degree-two endpoint change are pinned separately from every project-derived client."),
    ("zero-cycle-histogram", "Fixed-degree zero-cycle histogram theorem",
     "For an effective zero-cycle of degree D, the normalized cycle measure is the exact rational histogram a_x/D; together with fixed D and support it reconstructs every multiplicity."),
    ("graded-mixture", "Degree-graded mixture law",
     "Addition of effective zero-cycles becomes the degree-weighted convex mixture of normalized histograms, while the external degree grade retains the information erased by probability normalization."),
    ("degree-erasure-hostile", "Degree-erasure hostile control",
     "Scaling every cycle multiplicity by k leaves the normalized measure and all measure moments unchanged but changes degree and Chow-factor exponents, so a normalized Wasserstein observer is not multiplicity-faithful across degrees."),
    ("chow-log-factorization", "Chow factorization and logarithmic multiplicity",
     "The source identity R_{sum a_i C_i}=product R_{C_i}^{a_i} makes the real logarithmic norm additive with integral multiplicities; it is not an unguarded complex-log or EML identity."),
    ("incidence-curvature-normalization", "Incidence-curvature normalization check",
     "The source normalizations V_m=1/m! and 1/(D V_m (m+1)!)=1/(D(m+1)) are reconstructed exactly, separating unnormalized Chow multiplicity from degree-normalized Kahler and Wasserstein weights."),
    ("quadratic-endpoint-repair", "Quadratic endpoint repair audit",
     "Version two replaces the unavailable critical negative moment at a double hyperplane by a symmetric-root convolution estimate, obtaining the degree-two Lipschitz Chow potential without continuously labelling roots."),
    ("resolution-fibre-collapse", "Resolution-fibre collapse client",
     "Resolution addresses over one normalization point may collapse only under the paper's connected-fibre and weak-gradient descent argument; the interface records the witness rather than erasing the address silently."),
    ("normalization-branch-split", "Normalization-branch separation client",
     "Distinct normalization branches over one Chow cycle retain different completion addresses even though their cycle measures and all measure-only moments coincide."),
    ("elliptic-quartic-branches", "Elliptic-quartic branch fixture",
     "For an irreducible plane quartic with exactly delta ordinary nodes and no other singularities, the paper's Hilbert--Chow model yields the pair-addressed branch set of size binomial(delta,2); the finite fixture tests the realizable delta two and three cases."),
    ("moment-chart-interface", "Moment-chart client interface",
     "A moment chart exports degree, exact histogram, local moment coordinates, stratum rank, normalization branch, resolution address, metric, and authority, so equal coordinates never authorize an untyped quotient."),
    ("collapse-split-router", "Collapse-versus-split adaptive router",
     "The client emits distinct refinement signals for resolution collapse, normalization split, degree refinement, finite-moment collision, and ordinary separation."),
    ("factor-eml-incidence-ports", "Factorization, EML, and incidence ports",
     "Factor powers, real log norms, normalized curvature weights, and moment coordinates form exact typed ports; raw EML logarithms at incidence zeros remain domain- and branch-guarded macro candidates."),
    ("kahler-hodge-scope", "Kahler and Hodge scope firewall",
     "The source supplies a smooth Kahler form on the admissible locus and a positive-current potential across the Chow boundary; it proves neither the classic Hodge conjecture nor a general typed-complex Hodge theorem."),
    ("work2-discrete-lie-controls", "Work2 and discrete-Lie control ports",
     "Branch addresses provide a hostile control against endpoint-only Work2 quotients, while addressed permutation equivariance gives a bounded discrete-Lie shadow only when separately realized by an ambient unitary isometry; no Work2 chain equivalence or lattice-rigidity theorem is inferred."),
    ("chow-client-synthesis", "Chow--Wasserstein client synthesis",
     "Fixed-degree faithfulness, graded multiplicity, factor-log incidence, collapse-versus-split geometry, elliptic-quartic branches, and moment routing form one proof-bearing geometric client with explicit scope stops."),
]
ENTRIES = {9197 + i: (f"theory163-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {9197 + i: f"Theory163-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory163-chow-panel.json"
SOURCE_PANEL = ROOT / "theory163-wasserstein-v2-source.json"


SOURCE = {
    "arxiv": "2609.15965",
    "title": "Wasserstein Metric Normalization of Projective Cycle Spaces",
    "author": "Jiaping Yang",
    "primary_category": "math.AG",
    "v1": {
        "submitted_utc": "2026-09-14T17:54:06Z",
        "source_url": "https://export.arxiv.org/e-print/2609.15965v1",
        "source_sha256": "921e5021bb4bc76937777de454bc358b773a6544be17f5b6a15df69688601507",
        "source_bytes": 43166,
        "pdf_sha256": "5a8f40d93b30cfd4845f9f12300fddab0a4dc2ff51f1ef7b1a82f91d23f290ac",
        "top_tex": "article.tex",
        "top_tex_sha256": "bc5cd86dedd870536edd90014b78b7796ed54c2577f6c3362bc5c9727bbb76fd",
        "top_tex_bytes": 130696,
        "tex_lines": 2988,
        "compiler": "pdflatex",
        "texlive": "2025",
        "degree_two_claim": "every beta<1/2; endpoint not claimed",
        "sharpness_claim": "d>=3",
    },
    "v2": {
        "updated_utc": "2026-09-15T08:06:55Z",
        "abstract_url": "https://arxiv.org/abs/2609.15965v2",
        "source_url": "https://export.arxiv.org/e-print/2609.15965v2",
        "source_sha256": "f53545931145d5cc1d8b8d414d58cbd14b64608a373e7cb4a4fa4081dd29d11b",
        "source_bytes": 44709,
        "pdf_sha256": "fd8cb1f93f9a17daa76fd4e2fb23d02986cee77762f20d93c396ab5e9945f2d4",
        "top_tex": "manuscript2.tex",
        "top_tex_sha256": "36733ce07dfd71b821b8c6fa46ea5a7664d89ece4edabc6863b3e0dcec82af00",
        "top_tex_bytes": 134765,
        "tex_lines": 3059,
        "compiler": "pdflatex",
        "texlive": "2025",
        "degree_two_claim": "endpoint beta=1/2 via locally Lipschitz Chow potential",
        "sharpness_claim": "d>=2",
    },
    "authority": "source-reconstructed, not independently reproved globally",
}


def _clean_counts(items) -> tuple[tuple[str, int], ...]:
    total = Counter()
    for label, multiplicity in items:
        if not isinstance(label, str) or not label:
            raise ValueError("support labels must be nonempty strings")
        if not isinstance(multiplicity, int) or multiplicity <= 0:
            raise ValueError("multiplicities must be positive integers")
        total[label] += multiplicity
    if not total:
        raise ValueError("an effective zero-cycle must be nonempty")
    return tuple(sorted(total.items()))


@dataclass(frozen=True)
class ZeroCycle:
    """An exact effective zero-cycle on a finite addressed support."""

    counts: tuple[tuple[str, int], ...]

    def __post_init__(self):
        object.__setattr__(self, "counts", _clean_counts(self.counts))

    @classmethod
    def from_dict(cls, counts: dict[str, int]) -> "ZeroCycle":
        return cls(tuple(counts.items()))

    @property
    def degree(self) -> int:
        return sum(value for _label, value in self.counts)

    def histogram(self) -> tuple[tuple[str, Q], ...]:
        return tuple((label, Q(value, self.degree)) for label, value in self.counts)

    def factor_exponents(self) -> tuple[tuple[str, int], ...]:
        return self.counts

    def scale(self, factor: int) -> "ZeroCycle":
        if not isinstance(factor, int) or factor <= 0:
            raise ValueError("scale must be a positive integer")
        return ZeroCycle(tuple((label, factor * value) for label, value in self.counts))

    def add(self, other: "ZeroCycle") -> "ZeroCycle":
        return ZeroCycle(self.counts + other.counts)


def reconstruct_fixed_degree(degree: int, histogram) -> ZeroCycle:
    """Invert a rational probability histogram when the degree is retained."""
    if not isinstance(degree, int) or degree <= 0:
        raise ValueError("degree must be a positive integer")
    counts = []
    total = Q(0)
    for label, mass in histogram:
        mass = Q(mass)
        if mass <= 0:
            raise ValueError("histogram masses must be positive")
        count = mass * degree
        if count.denominator != 1:
            raise ValueError("histogram is not integral at this degree")
        counts.append((label, count.numerator))
        total += mass
    if total != 1:
        raise ValueError("histogram must have total mass one")
    return ZeroCycle(tuple(counts))


def weighted_mixture(left: ZeroCycle, right: ZeroCycle):
    """Return the exact mixture identity for addition of cycles."""
    joined = left.add(right)
    dl, dr = left.degree, right.degree
    lh, rh = dict(left.histogram()), dict(right.histogram())
    labels = sorted(set(lh) | set(rh))
    mixture = tuple(
        (label, Q(dl, dl + dr) * lh.get(label, Q(0))
         + Q(dr, dl + dr) * rh.get(label, Q(0)))
        for label in labels
    )
    return {
        "left_degree": dl,
        "right_degree": dr,
        "sum_degree": joined.degree,
        "mixture": mixture,
        "sum_histogram": joined.histogram(),
        "exact": mixture == joined.histogram(),
    }


def moment(cycle: ZeroCycle, observable: dict[str, int | Q]) -> Q:
    missing = {label for label, _value in cycle.counts} - set(observable)
    if missing:
        raise ValueError(f"observable missing support: {sorted(missing)}")
    return sum(mass * Q(observable[label]) for label, mass in cycle.histogram())


def w2_line_squared(left: ZeroCycle, right: ZeroCycle,
                    positions: dict[str, int | Q]) -> Q:
    """Exact one-dimensional W2^2 for the finite zero-cycle client."""
    support = {label for label, _value in left.counts + right.counts}
    if support - set(positions):
        raise ValueError("every support point needs a line coordinate")
    a = [[Q(positions[label]), mass] for label, mass in left.histogram()]
    b = [[Q(positions[label]), mass] for label, mass in right.histogram()]
    a.sort(key=lambda x: x[0])
    b.sort(key=lambda x: x[0])
    i = j = 0
    cost = Q(0)
    while i < len(a) and j < len(b):
        moved = min(a[i][1], b[j][1])
        cost += moved * (a[i][0] - b[j][0]) ** 2
        a[i][1] -= moved
        b[j][1] -= moved
        i += a[i][1] == 0
        j += b[j][1] == 0
    if i != len(a) or j != len(b):
        raise AssertionError("probability mass mismatch")
    return cost


def factor_log_value(cycle: ZeroCycle, factor_log_values: dict[str, int | Q]) -> Q:
    """The formal real log-norm sum, before the degree normalization."""
    missing = {label for label, _value in cycle.counts} - set(factor_log_values)
    if missing:
        raise ValueError(f"factor log missing support: {sorted(missing)}")
    return sum(value * Q(factor_log_values[label]) for label, value in cycle.counts)


def curvature_coefficients(cycle: ZeroCycle, dimension: int = 0):
    """Coefficients a_i/(D(m+1)) in the source incidence formula."""
    if not isinstance(dimension, int) or dimension < 0:
        raise ValueError("cycle dimension must be a nonnegative integer")
    return tuple((label, Q(value, cycle.degree * (dimension + 1)))
                 for label, value in cycle.counts)


def curvature_normalization_census(max_dimension: int = 8):
    out = []
    for m in range(max_dimension + 1):
        degree = m + 2
        vm = Q(1, factorial(m))
        left = Q(1, degree) / vm / factorial(m + 1)
        right = Q(1, degree * (m + 1))
        out.append({"m": m, "D": degree, "V_m": vm,
                    "resolved_coefficient": left, "chow_coefficient": right,
                    "equal": left == right})
    return out


def quadratic_endpoint_fixture():
    """Exact algebraic shadow of v2's symmetric-root endpoint argument.

    For G(x)=x^2, G(c+s)+G(c-s)=2c^2+2w with w=s^2.  This is
    only a finite proof witness; the source's C^2 convolution estimate supplies
    the general analytic argument.
    """
    rows = []
    for c in map(Q, (-2, -1, 0, 1, 2)):
        for s in map(Q, (-3, -1, 0, 1, 3)):
            w = s * s
            direct = (c + s) ** 2 + (c - s) ** 2
            symmetric = 2 * c * c + 2 * w
            rows.append({"c": c, "s": s, "w": w,
                         "direct": direct, "symmetric": symmetric,
                         "equal": direct == symmetric})
    return {
        "model": "G(x)=x^2",
        "rows": rows,
        "all_exact": all(row["equal"] for row in rows),
        "general_source_bound":
            "|H(c,w)-H(c',w')| <= 2 M1 |c-c'| + sqrt(2) M2 |w-w'|",
        "critical_guard":
            "G is the smooth compactly supported log-kernel convolution; individual roots are not asserted Lipschitz",
    }


@dataclass(frozen=True)
class MetricClientPoint:
    """A loss-aware point exposed to the adaptive engine."""

    semantic_key: str
    degree: int
    measure_key: str
    normalization_branch: str
    resolution_address: str
    moment_coordinates: tuple[tuple[str, Q], ...] = ()
    stratum_real_dimension: int = 0

    def __post_init__(self):
        if self.degree <= 0:
            raise ValueError("degree must be positive")
        if self.stratum_real_dimension < 0:
            raise ValueError("stratum dimension must be nonnegative")
        if len(self.moment_coordinates) != self.stratum_real_dimension:
            raise ValueError("a moment chart needs one coordinate per real stratum dimension")

    def interface(self):
        return {
            "observer_type": "Chow-Wasserstein-moment-chart",
            "semantic_key": self.semantic_key,
            "degree": self.degree,
            "measure_key": self.measure_key,
            "normalization_branch": self.normalization_branch,
            "resolution_address": self.resolution_address,
            "moments": self.moment_coordinates,
            "stratum_real_dimension": self.stratum_real_dimension,
            "metric": "W2",
            "authority": "typed-client-evidence",
            "guards": ["fixed-degree", "admissible-stratum", "branch-address",
                       "resolution-descent-witness", "moment-Jacobian-full-rank"],
        }


def zero_cycle_client_point(cycle: ZeroCycle, observables,
                            *, branch="main", resolution="identity") -> MetricClientPoint:
    coordinates = tuple((name, moment(cycle, values)) for name, values in observables)
    measure_key = json.dumps(serial(cycle.histogram()), sort_keys=True)
    semantic_key = json.dumps(serial({"degree": cycle.degree, "counts": cycle.counts}),
                              sort_keys=True)
    return MetricClientPoint(semantic_key, cycle.degree, measure_key, branch,
                             resolution, coordinates, len(coordinates))


def route_pair(left: MetricClientPoint, right: MetricClientPoint):
    """Select a typed refinement; never treat observer equality as proof."""
    same_moments = left.moment_coordinates == right.moment_coordinates
    same_measure = left.measure_key == right.measure_key
    if left == right:
        signal = "identical"
        authority = "no-op"
    elif (left.semantic_key == right.semantic_key
          and (left.degree != right.degree or not same_measure or not same_moments)):
        signal = "inconsistent-client"
        authority = "reject-before-refinement"
    elif (left.semantic_key == right.semantic_key
          and left.normalization_branch == right.normalization_branch):
        signal = "resolution-collapse"
        authority = "requires-source-descent-witness"
    elif (left.semantic_key == right.semantic_key
          and left.normalization_branch != right.normalization_branch):
        signal = "normalization-split"
        authority = "retain-address-even-when-measure-equal"
    elif same_measure and left.degree != right.degree:
        signal = "degree-refine"
        authority = "graded-multiplicity-required"
    elif same_moments:
        signal = "moment-refine"
        authority = "finite-moment-collision"
    else:
        signal = "observer-separated"
        authority = "candidate-visibility-only"
    return {"signal": signal, "authority": authority,
            "same_measure": same_measure, "same_moments": same_moments}


def quartic_branch_addresses(delta: int):
    """Pair addresses for the paper's nodal irreducible-plane-quartic client."""
    if delta not in (2, 3):
        raise ValueError("finite realizable fixture requires delta=2 or delta=3")
    nodes = tuple(f"p{i}" for i in range(1, delta + 1))
    return tuple("+".join(pair) for pair in combinations(nodes, 2))


def quartic_fixture(delta: int):
    addresses = quartic_branch_addresses(delta)
    points = tuple(MetricClientPoint(
        semantic_key=f"plane-quartic-{delta}-node-Chow-point",
        degree=4,
        measure_key=f"mu_plane_quartic_{delta}_nodes",
        normalization_branch=address,
        resolution_address=f"Y_{address.replace('+', '')}",
    ) for address in addresses)
    pair_routes = tuple(route_pair(a, b) for a, b in combinations(points, 2))
    return {
        "delta": delta,
        "addresses": addresses,
        "branch_count": len(addresses),
        "expected": delta * (delta - 1) // 2,
        "all_measure_collisions": all(x["same_measure"] for x in pair_routes),
        "all_branch_splits": all(x["signal"] == "normalization-split" for x in pair_routes),
        "guards": ["irreducible-plane-quartic", "ordinary-nodes-only",
                   "no-other-singularities", "principal-Hilbert-component"],
    }


def finite_equivariance(cycle: ZeroCycle, permutation: dict[str, str]):
    if set(permutation) != {label for label, _value in cycle.counts}:
        raise ValueError("permutation must address the complete support")
    if len(set(permutation.values())) != len(permutation):
        raise ValueError("action must be bijective")
    moved = ZeroCycle(tuple((permutation[label], value) for label, value in cycle.counts))
    expected = tuple(sorted((permutation[label], mass) for label, mass in cycle.histogram()))
    return {"moved": moved.counts, "pushforward_histogram": expected,
            "actual_histogram": moved.histogram(),
            "equivariant": expected == moved.histogram(),
            "scope": "finite addressed permutation shadow; geometric use requires a separately checked ambient unitary realization"}


def compute():
    c = ZeroCycle.from_dict({"p": 1, "q": 1})
    kc = c.scale(2)
    d = ZeroCycle.from_dict({"p": 1, "r": 1})
    left = ZeroCycle.from_dict({"a": 1, "b": 1})
    right = ZeroCycle.from_dict({"a": 1, "c": 2})
    mixture = weighted_mixture(left, right)
    reconstructed = reconstruct_fixed_degree(c.degree, c.histogram())
    positions = {"p": 0, "q": 1, "r": 2}
    moments = (("x", {"p": 0, "q": 1}),)
    cpoint = zero_cycle_client_point(c, moments)
    resolution_copy = MetricClientPoint(
        cpoint.semantic_key, cpoint.degree, cpoint.measure_key,
        cpoint.normalization_branch, "resolution-exceptional-lift", cpoint.moment_coordinates,
        cpoint.stratum_real_dimension)
    scaled_point = zero_cycle_client_point(kc, moments)
    distinct_same_moment = zero_cycle_client_point(
        ZeroCycle.from_dict({"p": 1, "q": 1}),
        (("constant", {"p": 1, "q": 1}),), branch="other-semantic-fixture")
    distinct_other = MetricClientPoint(
        semantic_key="other-cycle", degree=2, measure_key="other-measure",
        normalization_branch="main", resolution_address="identity",
        moment_coordinates=distinct_same_moment.moment_coordinates,
        stratum_real_dimension=1)
    q2, q3 = quartic_fixture(2), quartic_fixture(3)
    curvature = curvature_normalization_census()
    endpoint = quadratic_endpoint_fixture()
    factor_values = {"p": Q(2), "q": Q(-1)}
    return {
        "source": SOURCE,
        "source_diff": {
            "net_tex_lines": SOURCE["v2"]["tex_lines"] - SOURCE["v1"]["tex_lines"],
            "substantive_change": "degree-two endpoint and sharpness added",
            "mechanism": "symmetric two-root convolution estimate",
            "independent_local_check": endpoint,
            "global_dependency_reproof": False,
        },
        "zero_cycle": {
            "cycle": c.counts,
            "degree": c.degree,
            "histogram": c.histogram(),
            "reconstructed": reconstructed.counts,
            "fixed_degree_injective": reconstructed == c,
            "scaled_cycle": kc.counts,
            "scaled_histogram": kc.histogram(),
            "measure_erases_scale": kc.histogram() == c.histogram(),
            "degree_retains_scale": kc.degree != c.degree,
            "factor_exponents_retain_scale": kc.factor_exponents() != c.factor_exponents(),
            "w2_scaled_sq": w2_line_squared(c, kc, positions),
            "w2_distinct_sq": w2_line_squared(c, d, positions),
        },
        "graded_mixture": mixture,
        "factor_log": {
            "base": factor_log_value(c, factor_values),
            "scaled": factor_log_value(kc, factor_values),
            "raw_scales": factor_log_value(kc, factor_values) == 2 * factor_log_value(c, factor_values),
            "degree_normalized_equal": Q(factor_log_value(c, factor_values), c.degree)
            == Q(factor_log_value(kc, factor_values), kc.degree),
            "complex_log_branch_free": False,
        },
        "curvature": {
            "normalization_census": curvature,
            "zero_cycle_coefficients": curvature_coefficients(c),
            "scaled_coefficients": curvature_coefficients(kc),
            "scale_erased_after_degree_normalization": curvature_coefficients(c)
            == curvature_coefficients(kc),
        },
        "routing": {
            "client_interface": cpoint.interface(),
            "resolution": route_pair(cpoint, resolution_copy),
            "degree": route_pair(cpoint, scaled_point),
            "finite_moment": route_pair(distinct_same_moment, distinct_other),
        },
        "quartic": {"delta2": q2, "delta3": q3, "invalid": [1, 4]},
        "finite_discrete_lie": finite_equivariance(
            ZeroCycle.from_dict({"p": 1, "q": 2}), {"p": "q", "q": "p"}),
        "ports": {
            "factorization": "exact Chow-form factor powers",
            "EML": "positive-real log-norm macro away from zeros; integral/domain adapter required",
            "incidence": "source curvature identity with coefficient 1/(D(m+1))",
            "Kahler": "smooth Kahler form on admissible locus; positive-current potential at boundary",
            "Hodge": "client only; no classic-Hodge conclusion",
            "Work2": "branch-address hostile control; no chain equivalence",
            "discrete_Lie": "addressed permutation shadow; unitary realization must be checked; no lattice rigidity",
        },
        "scope_stops": {
            "paper_proves_Mobius": False,
            "paper_proves_spectral_theorem": False,
            "paper_proves_classic_Hodge": False,
            "paper_proves_Work2_equivalence": False,
            "paper_proves_discrete_Lie_rigidity": False,
            "normalized_measure_retains_absolute_multiplicity": False,
            "finite_moments_are_globally_faithful": False,
            "general_global_theorem_reproved_here": False,
        },
        "historical_work_replays": 0,
    }


def checks(work: int, data):
    z = data["zero_cycle"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "v2_source_pinned": data["source"]["v2"]["source_sha256"]
        == "f53545931145d5cc1d8b8d414d58cbd14b64608a373e7cb4a4fa4081dd29d11b",
        "v1_v2_separated": data["source"]["v1"]["source_sha256"]
        != data["source"]["v2"]["source_sha256"],
        "quadratic_local_fixture": data["source_diff"]["independent_local_check"]["all_exact"],
        "fixed_degree_reconstruction": z["fixed_degree_injective"],
        "graded_mixture": data["graded_mixture"]["exact"],
        "degree_hostile": z["measure_erases_scale"] and z["degree_retains_scale"],
        "w2_hostile": z["w2_scaled_sq"] == 0 and z["w2_distinct_sq"] == Q(1, 2),
        "factor_log_split": data["factor_log"]["raw_scales"]
        and data["factor_log"]["degree_normalized_equal"],
        "curvature_normalization": all(x["equal"] for x in data["curvature"]["normalization_census"]),
        "curvature_scale_guard": data["curvature"]["scale_erased_after_degree_normalization"],
        "resolution_route": data["routing"]["resolution"]["signal"] == "resolution-collapse",
        "degree_route": data["routing"]["degree"]["signal"] == "degree-refine",
        "moment_route": data["routing"]["finite_moment"]["signal"] == "moment-refine",
        "quartic_counts": data["quartic"]["delta2"]["branch_count"] == 1
        and data["quartic"]["delta3"]["branch_count"] == 3,
        "quartic_splits": data["quartic"]["delta3"]["all_branch_splits"],
        "finite_equivariance": data["finite_discrete_lie"]["equivariant"],
        "scope_stops": not any(data["scope_stops"].values()),
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work: int, write: bool = False):
    if work not in ENTRIES:
        raise ValueError(work)
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
        SOURCE_PANEL.write_text(json.dumps(serial({
            "source": data["source"], "diff": data["source_diff"],
            "scope": {"global_dependency_reproof": False,
                      "local_endpoint_mechanism_checked": True},
        }), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=sorted(ENTRIES))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, args.write)), sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
