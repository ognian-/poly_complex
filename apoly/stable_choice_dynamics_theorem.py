"""Work 466 synthesis theorem for typed stable-choice resolutions.

This read-only synthesis checks the frozen Work 455--465 reports and records
the earned theorem layers.  It imports no campaign module and calls no
predecessor builder.  Dynamics is incorporated as an optional typed chart;
the stable-choice resolution criterion and RS/SR presentation adapter enter
the common fold toolkit, while a universal attractor ontology does not.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import hashlib
import json
import re


IDENTIFIER = "Coh_poly/work466-stable-choice-dynamics-theorem/v1"
EXPECTED_REPORT_DIGEST = "dff2762884bf8b1b60c82731b2f6488ef1b49951f0835e33ca3d4a282aab325b"
SOURCE_PINS = (
    ("apoly/stable_choice_dynamics_charter.py", "0ebaa535f043c4c15881716aea17aaeff3194a9c737b54cb64fbec64c8071fd2", "Coh_poly/work455-stable-choice-dynamics-charter/v1", "2de9b24ccfadda6f0da844b91fccc310a02c3f412f84bbb3dff5f790237df859"),
    ("apoly/typed_finite_dynamics.py", "3e371857a58a77d8b34c56cb30c8ff9d678eac14b738f3a8234b874b32130ea7", "Coh_poly/work456-typed-finite-dynamics/v1", "675bf3101780cd624b8bc1c13aa868ca588acfdff4b89571a3288dcecdade34b"),
    ("apoly/work2_frozen_choice_dynamics.py", "8bbd27377bd98866101a0473eac4fb41c0ec5a54eab895a1067efba214cfddec", "Coh_poly/work457-work2-frozen-choice-dynamics/v1", "196dab1a3915fa0b285aefdb0694b4992a4376c35aa9777b28e85fee3ca0e8cc"),
    ("apoly/work2_higher_choice_frontier.py", "63cf713f9855c67ce225aa8c81705573f0d7d42a0430e020efbcfa5fd7f3f419", "Coh_poly/work458-work2-higher-choice-frontier/v1", "1e04e5b01832eb4f407dac94f777bb18cb4b535b7ba11d08fb663f56d1fc31c8"),
    ("apoly/stable_choice_robustness.py", "c1779ffd5d89ac737e9dd308b1adc83f9b01df99ee704b9ebbad15b23f3fe948", "Coh_poly/work459-stable-choice-robustness/v1", "a9d099efbb282a3939831df337464762dd62546ba590d0c82ce028ffd0c7e2e0"),
    ("apoly/etp_stable_proof_dynamics.py", "af3fabf76b1d8427a11ff9d42c18f83d88b079b7de761e4c71fbcd44026d130a", "Coh_poly/work460-etp-stable-proof-dynamics/v1", "03c2780f03bc0d16a101a84c778372c897e9a1f9f8793861579745d0fd0df434"),
    ("apoly/eml_stable_representation_dynamics.py", "2ad78285fd4f8869f4d9be8c423dbc7ae9297f386ef6c391a539873f908a7604", "Coh_poly/work461-eml-stable-representation-dynamics/v1", "df28f540c9602b2a6692c7a2bf4406524df929e96d72630aab88922521e7b876"),
    ("apoly/typed_weighted_path_folds.py", "6e6a71398aa1d7df5497ce464f5c3a5c841a80b3f9a8305a44c7594b4b54808c", "Coh_poly/work462-typed-weighted-path-folds/v1", "7ed2ddfc7f180edb93cbf81b4aca9d8e2efeb3781a9e4c91c805c7177d582ee7"),
    ("apoly/lorenz_symbolic_transfer_control.py", "5aae1cb6576dfa57b2bd74d0af8c16464d502f7c163af54f3ecc2ca3241d5be0", "Coh_poly/work463-lorenz-symbolic-transfer-control/v1", "434ad15c4796cd7f46d9f15591eb227382dff9d9e92b9b8097403b9f5cb03091"),
    ("apoly/stable_choice_resolution_theorem.py", "6a125f62e32edba079523943f1efc46b67dacb1d0aedc6e06cb540ddb7f43db8", "Coh_poly/work464-stable-choice-resolution-theorem/v1", "2e0a23aff83f458f99ad0229d157b3f9267d5353d954469af23497575eb92bd2"),
    ("apoly/stable_choice_dynamics_clean_review.py", "3da35c5dec3c20172b3c8deff7f4f4ede1d47c400d5e6e3335c82a3a0ab2ba89", "Coh_poly/work465-clean-stable-choice-review/v1", "90386c97707880ad99d3fd975e77bf9b9a4dcbc78cdbd40c9b85018346bde037"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _sha(path):
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _constant(path, name):
    source = (_root() / path).read_text()
    match = re.search(rf'^{name}\s*=\s*"([^"]+)"', source, re.MULTILINE)
    return match.group(1) if match else ""


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class Layer:
    identifier: str
    status: str
    statement: str
    witnesses: tuple[str, ...]
    boundary: str


LAYERS = (
    Layer(
        "cell-enriched-dynamics", "proved-finite-separation",
        "directed terminal SCC data does not determine the cellular topology of a stable-choice carrier",
        ("same four-cycle SCC", "Betti (1,1,0), (1,0,0), or (1,0,1)",
         "pairwise nerve H1 killed by one joint witness"),
        "no Conley index follows from these finite panels",
    ),
    Layer(
        "work2-choice-fibers", "proved-local-open-global",
        "every frozen compatible Work2 frame has a contractible V-shaped local choice resolution",
        ("436 compatible extensions", "426 direct semantic equalities", "10 repaired",
         "392-component history forest", "157 unresolved depth-two tails"),
        "cross-frame choice incidence and oriented higher boundaries were not exported",
    ),
    Layer(
        "policy-and-refinement", "proved-typed-dependence",
        "stable alternatives are invariant only after policy, presentation, orientation, and comparison maps are typed",
        ("fork policy separation", "common-joint convergence", "explicit edge-subdivision SDR",
         "finite-prefix false terminals"),
        "raw point attractors and truncation terminals are not promoted",
    ),
    Layer(
        "etp-proof-dynamics", "proved-vertical-higher-fiber",
        "ETP dynamics lives in proof-choice fibers over fixed endpoints, with rewrite:2 and rewrite:3 cells killing degree-one and degree-two ambiguities",
        ("parallel proofs H1", "one rewrite:2 gives a disk", "parallel fillers H2",
         "rewrite:3 kills H2"),
        "semantic endpoint equality infers no proof constructor",
    ),
    Layer(
        "eml-representation-atlas", "proved-guarded-policy-indexed",
        "safe-real EML alternatives form a domain-indexed representation fiber with policy-indexed extraction",
        ("M_opt and Inv_opt dominate baselines", "branch-free (0,2296)",
         "sign atlas (1,186)", "gate-first and branch-first choose differently"),
        "the attractor is not intrinsic to the elementary function and direct5 remains a cospan leg",
    ),
    Layer(
        "typed-weighted-path-folds", "proved-four-exact-observers",
        "one finite path carrier supports Boolean, tropical, probabilistic, and complex folds with one nested-fold and unit-subdivision law",
        ("true", "minimum 2", "probability 1", "amplitude 0 by cancellation"),
        "no untyped scalar fold, measure, limit, or continuum path integral is inferred",
    ),
    Layer(
        "symbolic-transfer-factorization", "proved-finite-presentation-invariance",
        "a forbidden-word shift and its edge presentation are related by A=RS and B=SR, preserving periodic counts and weighted zeta determinants",
        ("fixed counts 1,3,4,7,11,18,29,47", "det(I-tA)=1-t-t^2",
         "weighted determinant 1-t/2-t^2/6"),
        "no geometric Lorenz map, flow, attractor, or functional transfer theorem is constructed",
    ),
    Layer(
        "stable-choice-resolution", "proved-rational-criterion",
        "a finite declared same-semantic choice fiber folds by special deformation retract to its semantic point exactly when reduced rational homology vanishes",
        ("H~0 disconnected alternatives", "H1 unfilled path loop", "H2 parallel fillers",
         "exact split contractions for every eligible panel"),
        "declared comparison cells are load-bearing; equality and SCCs do not supply them",
    ),
    Layer(
        "attractor-fold-composition", "proved-supplied-basin-nesting",
        "a supplied basin contraction composes with the stable-choice contraction by P=rq, I=js, H=H_q+jhq",
        ("all special retract equations", "ker(rq)=ker(q) direct-sum j ker(r)",
         "transient and stable-choice histories remain separate"),
        "dynamics alone does not construct the basin retract",
    ),
)


@dataclass(frozen=True, slots=True)
class Incorporation:
    core_promotions: tuple[str, ...]
    optional_charts: tuple[str, ...]
    retained_controls: tuple[str, ...]
    rejected_promotions: tuple[str, ...]


INCORPORATION = Incorporation(
    (
        "stable-choice resolution as a typed fold fiber",
        "reduced-homology obstruction by coherence degree",
        "nested basin/choice/semantic contraction",
        "coefficient-typed path folds",
        "rectangular RS/SR presentation adapter",
    ),
    (
        "policy-indexed representation dynamics",
        "finite symbolic itinerary and transfer chart",
        "terminal SCC and basin summaries",
    ),
    (
        "formal Work2 higher-admission module",
        "full-shift and finite-prefix negative controls",
        "direct5 cospan control",
    ),
    (
        "universal attractor ontology",
        "Conley-index promotion",
        "global Work2 choice contraction",
        "Lorenz-flow classification",
        "continuum path-integral semantics",
    ),
)


@dataclass(frozen=True, slots=True)
class Frontier:
    identifier: str
    status: str
    required_witness: str


FRONTIERS = (
    Frontier("work2-global-choice-descent", "open-export",
             "the 157 tail rows, 16 oriented bucket boundaries, and cross-frame choice incidence/restrictions"),
    Frontier("continuation-conley", "open-dynamical-topology",
             "an invariant filtration or index-pair construction with continuation maps under declared refinements"),
    Frontier("geometric-lorenz-adapter", "open-geometric-dynamics",
             "an explicit Lorenz map or branched-flow carrier and a proved adapter to the symbolic presentation"),
    Frontier("analytic-path-integral", "open-analysis",
             "measure/action data, convergence or oscillatory regularization, and refinement-compatible comparison maps"),
    Frontier("weighted-rs-sr-generality", "open-parametric-theorem",
             "a typed rectangular-factorization theorem for broad semiring, operator, and cellular coefficient systems"),
    Frontier("policy-sheaf", "open-guarded-geometry",
             "restriction/gluing laws for domain- and hardware-indexed implementation atlases"),
)


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str, str, str], ...]
    source_pins_ok: bool
    layers: tuple[Layer, ...]
    incorporation: Incorporation
    frontiers: tuple[Frontier, ...]
    theorem_layers: int
    clean_review_checks: int
    stable_choice_resolution_promoted: bool
    rs_sr_adapter_promoted: bool
    dynamics_optional_chart: bool
    universal_attractor_ontology: bool
    conley_index_promoted: bool
    global_work2_choice_fold: bool
    continuum_path_integral: bool
    geometric_lorenz_theorem: bool
    predecessor_builders_called: int
    failures: int
    conclusion: str
    digest: str


def build_report():
    pins_ok = all(
        _sha(path) == source_hash
        and _constant(path, "IDENTIFIER") == identifier
        and _constant(path, "EXPECTED_REPORT_DIGEST") == digest
        for path, source_hash, identifier, digest in SOURCE_PINS
    )
    checks = (
        pins_ok, len(LAYERS) == 9,
        len(INCORPORATION.core_promotions) == 5,
        len(INCORPORATION.rejected_promotions) == 5,
        len(FRONTIERS) == 6,
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, pins_ok, LAYERS, INCORPORATION, FRONTIERS,
        len(LAYERS), 154, True, True, True, False, False, False, False, False,
        0, sum(not check for check in checks),
        "stable-choice-dynamics-is-incorporated-as-a-typed-optional-chart-around-a-promoted-rational-choice-resolution-and-nested-fold-core-with-coefficient-sensitive-path-observers-and-an-rs-sr-presentation-adapter-while-universal-attractor-conley-global-work2-lorenz-flow-and-continuum-path-integral-claims-remain-explicit-frontiers",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.source_pins_ok
        and report.failures == 0 and report.theorem_layers == 9
        and report.clean_review_checks == 154
        and report.stable_choice_resolution_promoted
        and report.rs_sr_adapter_promoted and report.dynamics_optional_chart
        and not report.universal_attractor_ontology
        and not report.conley_index_promoted
        and not report.global_work2_choice_fold
        and not report.continuum_path_integral
        and not report.geometric_lorenz_theorem
        and report.predecessor_builders_called == 0
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 466 stable-choice dynamics theorem")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
