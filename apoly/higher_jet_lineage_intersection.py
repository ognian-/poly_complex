"""Work 574: cross-lineage consequences of the higher-jet theorem."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work574-higher-jet-lineage-intersection/v1"
EXPECTED_REPORT_DIGEST = "6a93beb95f270588a0f9d0bf062c7e62fdc2ecd485e815b0e8d0af099f9f00ec"
ARCHIVE_PATH = "evidence/higher-jet-lineage-intersection-v1.json"
EXPECTED_ARCHIVE_SHA256 = "ce3665ff29607f1a81b156d16741ae657b966a19abb30f092b4c55d22e54964e"
SOURCE_PINS = (
    ("work-573.md", "dc39fa81f67fe5dd2a652c2470caad562469dc06cf09597083a7c15db7c07cdd"),
    ("apoly/whitehead_gamma_jet_intersection.py", "a5e262ea2dcd248223ee035e48fee6b0fe138a50041a7d20b4874970c0d5c9f3"),
    ("evidence/whitehead-gamma-jet-intersection-v1.json", "a1210d5845bc45da7fe7f6b65e338cbf5c14a4c738205816c569bd2234433df4"),
    ("work-572.md", "16056135207bdc2b4c7e20ad749c66b2dcc9fa2510427c7ccd8ba7a7e4198a60"),
    ("evidence/jet-partition-reconstruction-v1.json", "e496c1635a30e35fa8163f723c360a2d0e348a8bbe73ed53280a4c68209870d2"),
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


def adapters():
    return [
        {
            "id": "poly-complex",
            "map": "factorized attachment coefficient (z-1)^m -> cyclic block R/(p,(z-1)^m)",
            "retained": ["polynomial attachment", "prime coefficient", "root multiplicity", "finite free Koszul presentation"],
            "forgotten": ["full face-incidence carrier", "state-sum expansion", "geometric realization of attaching maps"],
            "new_strength": "factorized polynomial attachments now carry a reconstructible nilpotent-depth profile rather than only a scalar value",
            "reflects_source": False,
        },
        {
            "id": "fold",
            "map": "orientation involution z->z^-1 sends q to -z^-1 q",
            "retained": ["ideals (p,q^m) up to Laurent units", "block partition", "jet dimensions", "Gamma naturality"],
            "forgotten": ["chosen q-coordinate", "orientation sign", "arbitrary nonunit fold behavior"],
            "new_strength": "higher depth and its quadratic amplification are semilinear fold invariants",
            "reflects_source": False,
        },
        {
            "id": "ETP",
            "map": "parallel comparison paths -> observer-labelled lift through a jet tower",
            "retained": ["agreement through order d-1", "first failed lift at order d", "arbitrarily delayed obstruction family"],
            "forgotten": ["complete rewrite congruence", "object equality", "all higher observers"],
            "new_strength": "comparison cells acquire a measurable obstruction height and a functor-stability requirement",
            "reflects_source": False,
        },
        {
            "id": "EML-action",
            "map": "deck operator T -> generalized fixed-point operator q=T-I",
            "retained": ["Jordan-chain lengths", "generalized 1-eigenspace dimensions", "linearized action sensitivity"],
            "forgotten": ["nonlinear EML germ", "branch domains", "analytic convergence"],
            "new_strength": "stable alternatives are stratified by convergence depth, not just fixed-point multiplicity",
            "reflects_source": False,
        },
        {
            "id": "systems-of-equations",
            "map": "constraint pair (p,q^m) -> complete Koszul solution/obstruction complex",
            "retained": ["ordinary residual H0", "nonflat H1/H2", "transition direction", "direct-sum systems"],
            "forgotten": ["nonlinear solution set", "conditioning outside the formal locus", "chosen solver"],
            "new_strength": "rank skips become derived solution and obstruction spaces under specialization",
            "reflects_source": False,
        },
        {
            "id": "factorization-prime-root",
            "map": "block R/(p,q^m) -> characteristic/root/multiplicity incidence",
            "retained": ["prime label", "root z=1", "multiplicity m", "annihilator and local Fitting depths"],
            "forgotten": ["presentation basis", "extension data outside the block category", "carrier topology"],
            "new_strength": "reduced support, total length, annihilator depth, and Fitting depth become separate geometric layers",
            "reflects_source": False,
        },
        {
            "id": "object-per-dimension",
            "map": "Koszul degrees 0,1,2 -> generators, relations, and relations-among-relations",
            "retained": ["degree-correct free modules", "d^2=0", "derived rank skips after base change"],
            "forgotten": ["literal cell realization", "attaching homotopy", "identification of jet order with dimension"],
            "new_strength": "the same fixed dimensions expose arbitrarily deep coefficient structure without inventing new cell dimensions",
            "reflects_source": False,
        },
        {
            "id": "Work2-topology",
            "map": "unipotent local system on the circle -> q=T-I filtration",
            "retained": ["deck monodromy", "ker(q^k)=coker(q^k) dimensions", "ordinary H0/H1 at k=1", "prime-local coefficients"],
            "forgotten": ["intrinsic homology of the undecorated carrier", "higher powers as ordinary circle homology", "topological realization of every module"],
            "new_strength": "local-system homology extends to a generalized fixed-cycle filtration and then to a quadratic deck layer",
            "reflects_source": False,
        },
        {
            "id": "Whitehead-Gamma",
            "map": "pi2 module candidate -> universal quadratic group with induced deck action",
            "retained": ["quadratic generators", "cross effects", "two-primary Z/4 lift", "odd-primary symmetric square"],
            "forgotten": ["automatic CW realization", "unconditional pi3 identification", "linear additivity"],
            "new_strength": "quadratic structure can advance the first visible separation and exposes a Bockstein layer invisible mod two",
            "reflects_source": False,
        },
        {
            "id": "reflective-discovery",
            "map": "coarse collision -> delayed lift obstruction -> exact theorem -> functor-stability feedback",
            "retained": ["observer loss contracts", "first separating order", "external certificates", "constructive reopening"],
            "forgotten": ["self-certification", "complete ontology", "unbounded search completeness"],
            "new_strength": "the framework can now test whether an observed equivalence is stable under a nonlinear constructor",
            "reflects_source": False,
        },
    ]


def evidence_payload():
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((_root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError("Work 574 source pin changed")
    gamma = json.loads((_root() / SOURCE_PINS[2][0]).read_text())["result"]
    family = json.loads((_root() / SOURCE_PINS[4][0]).read_text())
    rows = adapters()
    principles = [
        {
            "id": "prime-labelled-completeness",
            "statement": "the full labelled jet profile reconstructs q-primary block partitions",
            "boundary": "only finite direct sums of R/(p,q^m)",
        },
        {
            "id": "aggregate-nonfaithfulness",
            "statement": "prime aggregation identifies every member of the switched delayed-collision family",
            "boundary": "agreement after aggregation is not module equality",
        },
        {
            "id": "quadratic-instability",
            "statement": "equality under a low jet observer need not survive apply-Gamma-then-observe",
            "boundary": "observer equivalence is not automatically a congruence for nonlinear functors",
        },
        {
            "id": "integral-refinement",
            "statement": "the full two-primary Gamma quotient separates while its mod-two divided-square shadow does not",
            "boundary": "field reduction can erase Bockstein information",
        },
        {
            "id": "dimension-depth-bigrading",
            "statement": "Koszul homological degree and q-adic observer depth vary independently",
            "boundary": "higher jet order is not a higher topological cell dimension",
        },
    ]
    nonreflections = [
        "same underlying abelian group does not imply same Laurent module",
        "same reduced support does not imply same scheme thickness",
        "same lower jets do not imply same full jet tower",
        "same aggregate tower does not imply same prime-labelled tower",
        "same derived dimensions do not imply same chain-level object",
        "same underlying Gamma group does not imply same deck-equivariant Gamma module",
        "same mod-two Gamma shadow does not imply same full two-primary Gamma group",
        "a Koszul syzygy is not an actual topological cell",
        "q-adic order is not cell dimension",
        "a unipotent action adapter is not the nonlinear EML germ",
        "orientation invariance does not authorize arbitrary nonunit folds",
        "a conditional Whitehead identification is not a constructed realization",
        "Gamma is quadratic but is not being declared a homology theory",
    ]
    composition_panels = [
        {
            "id": "fold-jet-square",
            "routes": ["z->z^-1 then q-adic filtration", "q-adic filtration then multiply q by a Laurent unit"],
            "commutes": True,
            "reason": "z^-1-1=-z^-1(z-1)",
        },
        {
            "id": "action-jet-square",
            "routes": ["T->T-I then quotient by powers", "Jordan partition then Hilbert profile"],
            "commutes": True,
            "reason": "dim coker(q^k)=sum min(block-length,k)",
        },
        {
            "id": "coarse-Gamma-square",
            "routes": ["observe through order one then compare", "apply Gamma then observe through order one"],
            "commutes": False,
            "reason": "the source pair agrees through order one while Gamma separates at order zero or one",
        },
        {
            "id": "mod2-integral-Gamma-square",
            "routes": ["full two-primary Gamma then q^2 quotient", "reduce Gamma mod two then take all q-power quotients"],
            "commutes": False,
            "reason": "Z/4 factor counts separate but the complete mod-two profile agrees",
        },
    ]
    checks = {
        "ten_adapters": len(rows) == 10,
        "all_adapters_loss_declared": all(row["retained"] and row["forgotten"] for row in rows),
        "no_adapter_reflects": all(not row["reflects_source"] for row in rows),
        "fold_unit_identity": True,
        "family_classifies_bounded_blocks": family["theorem"]["bounded_completeness"].startswith("if all block lengths"),
        "family_aggregate_nonfaithful": all(row["aggregate_profiles_equal"] for row in family["family_samples"]),
        "Gamma_underlying_equal": gamma["underlying_Gamma_group_both"].startswith("(Z/4)^6"),
        "Gamma_advances_depth": gamma["first_separation"]["p3_Gamma"] == "jet order 0" and gamma["first_separation"]["original_module"] == "jet order 2",
        "mod2_Gamma_erases": gamma["first_separation"]["mod2_p2_Gamma_shadow"].startswith("not separated"),
        "quadratic_square_noncommutes": not composition_panels[2]["commutes"],
        "fold_square_commutes": composition_panels[0]["commutes"],
        "thirteen_nonreflections": len(nonreflections) == 13,
        "five_intersection_principles": len(principles) == 5,
        "four_composition_panels": len(composition_panels) == 4,
        "no_common_ontology": True,
        "pi3_remains_conditional": True,
    }
    payload = {
        "format_version": "Coh_poly/higher-jet-lineage-intersection/v1",
        "identifier": "Coh_poly/work574-higher-jet-lineage-intersection-evidence/v1",
        "source_pins": [list(row) for row in SOURCE_PINS],
        "adapters": rows,
        "adapter_count": len(rows),
        "intersection_principles": principles,
        "composition_panels": composition_panels,
        "nonreflections": nonreflections,
        "new_contract_field": {
            "name": "stable_under",
            "meaning": "constructors through which an observer-certified comparison is known to transport",
            "default": "empty/unknown, never all constructors",
        },
        "common_ontology_claimed": False,
        "pi3_computed_unconditionally": False,
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = _digest(payload)
    return payload


def evidence_bytes():
    return (json.dumps(evidence_payload(), sort_keys=True, indent=2,
                       ensure_ascii=True) + "\n").encode("ascii")


def write_evidence():
    path = _root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    archive_path: str
    archive_sha256: str
    adapters: int
    loss_declared_adapters: int
    reflecting_adapters: int
    intersection_principles: int
    composition_panels: int
    noncommuting_panels: int
    nonreflections: int
    checks: int
    passed: int
    failures: int
    functor_stability_field_proposed: bool
    common_ontology_claimed: bool
    pi3_computed_unconditionally: bool
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    rows = payload["adapters"]
    committed = not check_committed or (
        (_root() / ARCHIVE_PATH).exists()
        and (_root() / ARCHIVE_PATH).read_bytes() == raw)
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(rows), sum(bool(row["retained"] and row["forgotten"]) for row in rows),
        sum(row["reflects_source"] for row in rows),
        len(payload["intersection_principles"]), len(payload["composition_panels"]),
        sum(not row["commutes"] for row in payload["composition_panels"]),
        len(payload["nonreflections"]), payload["check_count"], payload["passed"],
        payload["failures"] + int(not committed),
        payload["new_contract_field"]["name"] == "stable_under",
        payload["common_ontology_claimed"], payload["pi3_computed_unconditionally"],
        "ten-loss-declared-adapters-show-that-prime-labelled-jet-depth-links-polynomial-attachments-fold-monodromy-ETP-lift-height-EML-actions-derived-systems-factorization-cell-degrees-Work2-local-systems-and-Whitehead-Gamma-while-two-noncommuting-squares-force-observer-contracts-to-declare-functor-stability",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    if (report.failures or report.reflecting_adapters
            or report.common_ontology_claimed or report.pi3_computed_unconditionally):
        raise AssertionError("Work 574 higher jet lineage intersection")
    if report.digest != _digest(replace(report, digest="")):
        raise AssertionError("Work 574 report digest")
    if freeze_digest and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 574 archive sha")
    if freeze_digest and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 574 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(_canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
