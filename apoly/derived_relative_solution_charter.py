"""Work 285 preregistration for Derived Relative Solution Complexes.

This file freezes comparison types, charged fixtures, nearby falsifiers,
promotion criteria, and stopping rules before any Work-286 construction
exists.  It deliberately freezes evidence rather than a common ontology.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


WORK285_IDENTIFIER = "Coh_poly/work285-derived-relative-solution-charter/v1"
EXPECTED_REPORT_DIGEST = "ebdf176a79bf24e67e35a66e74ef1382680ade41d42b907b3e2ce112e0df7a9b"
ROOT_COMMIT = "422920aba0513ef5a8540e894e33190949e3dfa7"

SOURCE_PINS = (
    ("typed-complex.md", "cb36f8fcc46dacd21ad2dd0bd576c2063cd222428a5db19a94ec652925b46816"),
    ("apoly/constraint_jacobian_conormal.py", "63e4ba24f0c3aefc88b1c99defb93d51624a8606b143e817e2f2dc3ea1482d65"),
    ("apoly/constraint_singularity_controls.py", "6532b1472c92f2c1c696eea53947e0792c59b0db15c2dfe3a7723b31c703aa71"),
    ("apoly/constraint_koszul_complex.py", "8b7e58714f5c46e954ae5f787451b6e4ff76f111c74d231aecce6bf688968270"),
    ("apoly/root_solution_topology_atlas.py", "af53988f4f73b44795e6276800647550b52e9419c447e300864e9a9c67a26482"),
    ("apoly/eml_fold_forward_reverse_ad.py", "2d30d39a5c23731b4a0fee40fb6a0d9d91736b171572f62d2af9866dc0343b69"),
    ("apoly/indexed_differential_constraint_family.py", "95d77819acba34a80295b04ea1012102cd2df1d4fafa26424937eb1fb8f97120"),
    ("apoly/differential_constraint_tournament_theorem.py", "01b43f63a5a2654856f6075b4653d9ac7fd431693655b9aece518faf80a09b4f"),
)
IMMUTABLE_PINS = (
    ("theory-17.md", "d43843e071b06442bc18861fc96654decd6ac0d5262857e9fd0f5636dc7ccd0f"),
    ("theorem-ledger-17.json", "87d35f23e6f336224eb69cbb367da2f722c18c11097665ec0df3518a58d4cc21"),
    ("differential-constraint-atlas.md", "ec78a74af89477ee92182ec0378cb52497835c8c2b50a8d6f2105f8774c0b04c"),
)


def _root() -> Path:
    return Path(__file__).resolve().parents[1]


def _sha(path: str) -> str:
    return hashlib.sha256((_root() / path).read_bytes()).hexdigest()


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    payload = json.dumps(_canonical(value), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


@dataclass(frozen=True, slots=True)
class TypedInterface:
    identifier: str
    signature: str
    exact_law: str
    nonidentification: str


INTERFACES = (
    TypedInterface("relative-cotangent", "L_(B/A):D(B-Mod)",
                   "for B=A[t]/(f), [I/I^2 -> B dt] sends [f] to (df)_relative",
                   "not the absolute Jacobian or a numerical condition number"),
    TypedInterface("koszul", "K(f_1,...,f_r):Ch(R-Mod)",
                   "d_K^2=0 with homology tested before resolution language",
                   "not the cotangent complex merely because both have degrees"),
    TypedInterface("cellular-chain", "partial:C_k(K)->C_(k-1)(K)",
                   "partial^2=0 and a cover map must be a chain map",
                   "not de Rham differentiation"),
    TypedInterface("constructible-root-data", "(V_near,V_branch,M,eta,epsilon)",
                   "M eta=eta and epsilon M=epsilon",
                   "not a theorem about all constructible sheaves"),
    TypedInterface("algebraic-de-rham", "d_dR:B->Omega^1_(B/k)",
                   "d_dR(t^n)=n t^(n-1)dt and d_dR^2=0",
                   "not relative conormal differential"),
    TypedInterface("period-pairing", "<-,->:H^1_dR x H_1^cell->k",
                   "<dlog(t),positive-loop>=1 by normalized residue/winding",
                   "not analytic integration without a comparison map"),
    TypedInterface("eml-continuation", "Cont_gamma:germs(E)->germs(E)",
                   "log gains 2*pi*i times winding and roots acquire sheet monodromy",
                   "not principal-branch point evaluation"),
    TypedInterface("twisted-cycle", "delta_M:C^0(S^1;V)->C^1(S^1;V)",
                   "delta_M is the cyclic cross-index difference with holonomy seam",
                   "not an uncoupled pointwise family"),
)


@dataclass(frozen=True, slots=True)
class Fixture:
    identifier: str
    datum: str
    expected_signal: str
    nearby_falsifier: str


FIXTURES = (
    Fixture("relative-square", "A=k[x] -> B=k[t], x|->t^2; f=t^2-x",
            "relative differential is multiplication by 2t; degree and swap monodromy are two",
            "at t=0 the fiber differential vanishes although the total curve is smooth"),
    Fixture("inverse-etale", "A=k[x] -> k[x,x^-1] or xy-1=0",
            "localized relative cotangent is acyclic",
            "dropping x!=0 changes the domain"),
    Fixture("cusp-singular", "y^2-x^3=0 at the origin",
            "absolute Jacobian rank loss detects a singular total space",
            "must not be identified with smooth-total-space ramification"),
    Fixture("nonregular", "(x^2,x*y) in k[x,y]",
            "the syzygy (-y,x) and positive Koszul homology survive",
            "a naive two-term conormal display is not a higher resolution"),
    Fixture("trivial-double-cover", "M=I_2 on a circle",
            "two components give H0=H1=k^2",
            "same fiber cardinality does not recover connected swap monodromy"),
    Fixture("sign-local-system", "M=(-1) on a rank-one fiber",
            "M-I=-2 is acyclic when 2 is invertible",
            "characteristic two turns the sign control into the trivial one"),
    Fixture("characteristic-two", "k=F_2",
            "2t=0 and q^*(dlog x)=0",
            "integer degree two is not faithfully reflected in coefficients"),
)


@dataclass(frozen=True, slots=True)
class Probe:
    work: int
    identifier: str
    construction: str
    stop_if: str


PROBES = (
    Probe(285, "charter", "freeze types, fixtures, tournament, and stops", "a theorem is preclaimed"),
    Probe(286, "relative-cotangent", "root/inverse/cusp fibers and characteristic controls", "ramification is called total-space singularity"),
    Probe(287, "nonregular-resolution-gap", "separate conormal, Koszul, and missing higher datum", "square-zero is called a resolution"),
    Probe(288, "stratified-root-cell", "fill the boundary double cover through the branch point", "the attachment killing H1 is absent"),
    Probe(289, "constructible-root-data", "nearby/branch stalk, monodromy, invariants, coinvariants", "bounded data is promoted to general sheaf theory"),
    Probe(290, "de-rham-degree", "G_m normal forms and cellular degree comparison", "characteristic dependence is erased"),
    Probe(291, "dlog-eml-factor-square", "typed period, continuation, and factorization squares", "principal branches are treated as global"),
    Probe(292, "branch-ad-fold", "forward/reverse sensitivity and occurrence provenance", "conditioning is inferred from cotangent homology alone"),
    Probe(293, "etp-factor-adapter", "admit only a native conormal/Koszul trace", "proof meaning must be manufactured"),
    Probe(294, "coupled-symbolic-cycle", "N=10^12 cross-index differential with one seam", "the family factorizes pointwise"),
    Probe(295, "symbolic-transformations", "restriction, tiling, reindexing, seam transport, extraction", "ambient instances are materialized"),
    Probe(296, "typed-tournament", "compare surviving carriers after evidence", "score defeats a fatal falsifier"),
    Probe(297, "promotion", "largest exact theorem surviving controls", "a forgetful adapter is claimed reflective"),
    Probe(298, "independent-publication", "fresh reconstruction, Theory 18, ledger, atlas", "review imports campaign builders"),
)


@dataclass(frozen=True, slots=True)
class Criterion:
    identifier: str
    weight: int
    question: str


CRITERIA = (
    Criterion("typed-exactness", 6, "are source, target, coefficients, and degree explicit?"),
    Criterion("relative-cotangent", 6, "are relative homology and base change computed exactly?"),
    Criterion("branch-stratification", 5, "does the carrier include and distinguish the branch stratum?"),
    Criterion("nonregular-honesty", 5, "are conormal, Koszul, and resolution claims separated?"),
    Criterion("dlog-degree", 6, "do algebraic de Rham and cellular degrees agree through a typed pairing?"),
    Criterion("constructible-monodromy", 5, "are nearby, branch, invariants, and specialization retained?"),
    Criterion("cross-carrier-commutation", 5, "do explicit adapters commute on the charged fixture?"),
    Criterion("coupled-symbolic-scale", 5, "is the trillion-index family coupled and still symbolic?"),
    Criterion("semantic-admission", 4, "do ETP/factor/fold claims carry native witnesses?"),
    Criterion("reopening-value", 3, "are failures recorded with a precise missing constructor?"),
)


@dataclass(frozen=True, slots=True)
class StopRule:
    identifier: str
    trigger: str
    retained_output: str


STOP_RULES = (
    StopRule("no-derived-by-analogy", "higher cotangent data lacks a free/simplicial resolution", "publish the missing resolution datum"),
    StopRule("no-sheaf-by-stalk-table", "only the bounded two-stratum fixture is checked", "publish constructible root data only"),
    StopRule("no-period-without-normalization", "cycle orientation or dlog normalization is missing", "retain an unpaired degree statement"),
    StopRule("no-etp-without-trace", "no native proof constructor records coefficients and boundary", "publish the missing ETP constructor"),
    StopRule("no-materialization", "a symbolic law requires iterating N instances", "retain the schema and falsifier"),
    StopRule("no-ontology-by-score", "a candidate fails any fatal control", "veto promotion regardless of score"),
)


@dataclass(frozen=True, slots=True)
class Controls:
    predecessor_experiment_replayed: bool
    theorem_preclaimed: bool
    ramification_called_singularity: bool
    cotangent_called_koszul: bool
    stalk_table_called_sheaf_theorem: bool
    characteristic_erased: bool
    principal_branch_globalized: bool
    conditioning_topologized: bool
    proof_meaning_manufactured: bool
    family_materialized: bool
    failed_path_frozen_permanently: bool
    tournament_after_evidence: bool
    digest: str


@dataclass(frozen=True, slots=True)
class Work285Report:
    identifier: str
    root_commit: str
    source_pins: tuple[tuple[str, str], ...]
    source_pins_ok: bool
    immutable_pins: tuple[tuple[str, str], ...]
    immutable_pins_ok: bool
    interfaces: tuple[TypedInterface, ...]
    fixtures: tuple[Fixture, ...]
    probes: tuple[Probe, ...]
    criteria: tuple[Criterion, ...]
    criterion_weight: int
    stop_rules: tuple[StopRule, ...]
    controls: Controls
    governing_rule: str
    conclusion: str
    digest: str


def build_work285_report() -> Work285Report:
    return _seal(Work285Report(
        WORK285_IDENTIFIER, ROOT_COMMIT, SOURCE_PINS,
        all(_sha(path) == digest for path, digest in SOURCE_PINS),
        IMMUTABLE_PINS,
        all(_sha(path) == digest for path, digest in IMMUTABLE_PINS),
        INTERFACES, FIXTURES, PROBES, CRITERIA,
        sum(row.weight for row in CRITERIA), STOP_RULES,
        _seal(Controls(False, False, False, False, False, False, False,
                       False, False, False, False, True, "")),
        "freeze evidence, not ontology",
        "seek an exact typed relative-cotangent--degree--monodromy bridge; keep every failed adapter as reopening data",
        "",
    ))


def verify_work285_report(report: Work285Report, *, freeze_digest: bool = True) -> bool:
    c = report.controls
    fatal = (c.predecessor_experiment_replayed, c.theorem_preclaimed,
             c.ramification_called_singularity, c.cotangent_called_koszul,
             c.stalk_table_called_sheaf_theorem, c.characteristic_erased,
             c.principal_branch_globalized, c.conditioning_topologized,
             c.proof_meaning_manufactured, c.family_materialized,
             c.failed_path_frozen_permanently)
    return (
        report.identifier == WORK285_IDENTIFIER and report.root_commit == ROOT_COMMIT
        and report.source_pins_ok and report.immutable_pins_ok
        and len(report.interfaces) == 8
        and len({row.signature for row in report.interfaces}) == 8
        and {row.identifier for row in report.fixtures} == {
            "relative-square", "inverse-etale", "cusp-singular", "nonregular",
            "trivial-double-cover", "sign-local-system", "characteristic-two"}
        and tuple(row.work for row in report.probes) == tuple(range(285, 299))
        and len(report.criteria) == 10 and report.criterion_weight == 50
        and len(report.stop_rules) == 6 and not any(fatal)
        and c.tournament_after_evidence
        and report.governing_rule == "freeze evidence, not ontology"
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(*, freeze_digest: bool = True) -> Work285Report:
    report = build_work285_report()
    if not verify_work285_report(report, freeze_digest=freeze_digest):
        raise AssertionError("Work-285 derived-relative-solution charter failed")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
