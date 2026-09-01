"""Work 608: reflective r5 for orientation, descent, and realization."""
from __future__ import annotations

from copy import deepcopy
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path


IDENTIFIER = "Coh_poly/work608-reflective-orientation-realization-r5/v1"
FORMAT_VERSION = "Coh_poly/reflective-proof-complex/r5"
ARCHIVE_PATH = "evidence/reflective-orientation-realization-r5.json"
EXPECTED_REPORT_DIGEST = "12a8536a950147dff782d3c4130c4cef6551f4d12fe051bf6093218d9922e4c9"
EXPECTED_ARCHIVE_SHA256 = "f5d6ebf88df69a070f877a957738b3328bbd9a4f2a392250b4f5006c29509b71"
SOURCE_PINS = (
    ("evidence/reflective-realization-r4.json", "18a03fa73a85c30e1e44c2b71572e9da1dd4ab9aa79da4e9b562741a215edcaa"),
    ("evidence/rank-d-composite-resolution-v1.json", "303fc90797241d918f7801ca693af60813fa6c4df406c61cc24d4d6bcbf16986"),
    ("evidence/rank-d-cellular-realization-v1.json", "f91bdb426325223c5c53ed5304c0034e2852c0100e3fcc02df95d34cfed9e0f2"),
    ("evidence/orientation-reversal-criterion-v1.json", "cf21509c7b4ac0cff9d7f9bf47928b52ac16acf3136f4cbf85c1f2c08d6aac03"),
    ("evidence/crt-sign-synchronization-theorem-v1.json", "97bdd428a4a579f2ce1df5c79c71f65d533feeea6b74c89455b404bdfb47ffa4"),
    ("evidence/rank-d-quadratic-transport-v1.json", "aee82a51d6e05d719e3b7bf543086980b9109cb59daee2494d5d7c40f5ce38d5"),
    ("evidence/orientation-realization-lineage-intersection-v1.json", "f6094439d5ad436a179ce9cd7b60cae1c2b2c5c12fd112b1b3a3cf076536d600"),
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (list, tuple)):
        return [canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items())}
    return value


def digest(value):
    return hashlib.sha256(json.dumps(
        canonical(value), sort_keys=True, separators=(",", ":"),
    ).encode("ascii")).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def seal_archive(value):
    result = deepcopy(value)
    result.pop("archive_digest", None)
    result["archive_digest"] = digest(result)
    return result


def constructor(identifier, source, target, kind, scope, pre, post, keeps,
                forgets, level, obligation):
    return {
        "id": identifier, "source": source, "target": target, "kind": kind,
        "scope": scope, "preconditions": pre, "postconditions": post,
        "preserves": keeps, "forgets": forgets, "realization_level": level,
        "obligation": obligation,
    }


def build_archive():
    sources = {}
    for path, expected in SOURCE_PINS:
        if hashlib.sha256((root() / path).read_bytes()).hexdigest() != expected:
            raise AssertionError(f"Work 608 source pin changed: {path}")
        sources[path] = json.loads((root() / path).read_text())
    r4 = sources[SOURCE_PINS[0][0]]["archive"]
    subjects = [
        {"id": "r5-coordinate", "kind": "matrix-extension-coordinate"},
        {"id": "r5-resolution", "kind": "exact-free-resolution"},
        {"id": "r5-module", "kind": "deck-module"},
        {"id": "r5-marked-2type", "kind": "marked-Postnikov-2-type"},
        {"id": "r5-oriented-quotient", "kind": "signed-similarity-orbit"},
        {"id": "r5-local-sign-cover", "kind": "CRT-sign-presheaf"},
        {"id": "r5-finite-CW", "kind": "finite-cellular-realization"},
        {"id": "r5-quadratic", "kind": "deck-equivariant-Gamma-module"},
    ]
    specs = [
        ("r5-present", "r5-coordinate", "r5-resolution", "presentation-syzygy",
         "N>=2, d>=1, A in M_d(Z/N)", ["q=z-1", "R=Z[z,z^-1]"],
         ["0->R^d->R^2d->R^d->M_A->0 exact"],
         ["A modulo N", "chosen basis"], ["canonical basis-free presentation"],
         "algebraic", "r5-check-resolution", SOURCE_PINS[1][0]),
        ("r5-cokernel", "r5-resolution", "r5-module", "cokernel",
         "the exact displayed resolution", ["resolution exact"],
         ["coker(P_A)=M_A"], ["R-action"], ["free generators and syzygy basis"],
         "algebraic", "r5-check-module", SOURCE_PINS[1][0]),
        ("r5-classify-marked", "r5-module", "r5-marked-2type", "marked-classification",
         "the square-zero exponent-N^2 family", ["pi1 generator fixed"],
         ["equivalence iff A and B are similar over Z/N"],
         ["marked deck action"], ["chosen module basis"],
         "homotopical", "r5-check-marked", SOURCE_PINS[3][0]),
        ("r5-quotient-orientation", "r5-marked-2type", "r5-oriented-quotient",
         "orientation-quotient", "allow z->z^(+/-1)", ["one global sign"],
         ["equivalence iff B is similar to A or -A"],
         ["unoriented 2-type"], ["orientation of pi1"],
         "homotopical", "r5-check-orientation", SOURCE_PINS[3][0]),
        ("r5-restrict-CRT", "r5-oriented-quotient", "r5-local-sign-cover",
         "CRT-restriction", "prime-power components of Z/N", ["CRT decomposition"],
         ["local sign sets S_i(A,B)"], ["all local signed similarities"],
         ["global sign synchronization"], "descent", "r5-check-restrict", SOURCE_PINS[4][0]),
        ("r5-glue-signs", "r5-local-sign-cover", "r5-oriented-quotient",
         "sign-descent", "the CRT sign cover", ["intersection_i S_i nonempty"],
         ["one global signed conjugator"], ["orientation-free equivalence"],
         ["individual local conjugator choices"], "descent", "r5-check-glue", SOURCE_PINS[4][0]),
        ("r5-realize", "r5-resolution", "r5-finite-CW", "finite-CW-realization",
         "the displayed arbitrary-rank resolution", ["spherical lifts chosen"],
         ["4d+4 cells", "pi1=Z", "pi2=M_A", "H4=H3=0"],
         ["cellular chain complex"], ["canonical attaching maps", "regularity"],
         "cellular", "r5-check-realize", SOURCE_PINS[2][0]),
        ("r5-Gamma", "r5-module", "r5-quadratic", "universal-quadratic-transport",
         "M_A=(Z/N^2)^d with deck action I+NA", ["basis and action supplied"],
         ["odd Lie formula", "even parity correction"],
         ["deck equivariance", "quadratic cross effects"],
         ["reflection of the source module"], "algebraic", "r5-check-Gamma", SOURCE_PINS[5][0]),
        ("r5-Whitehead", "r5-finite-CW", "r5-quadratic", "Whitehead-identification",
         "the finite realization", ["H4=H3=0", "pi2=M_A"],
         ["pi3=Gamma(M_A) deck-equivariantly"],
         ["low-dimensional quadratic homotopy"], ["pi4 and higher", "full homotopy type"],
         "homotopical", "r5-check-Whitehead", SOURCE_PINS[2][0]),
    ]
    constructors = [constructor(*row[:-1]) for row in specs]
    obligations = []
    certificates = []
    roots = []
    for row in specs:
        obligation, artifact = row[-2], row[-1]
        result_digest = hashlib.sha256((root() / artifact).read_bytes()).hexdigest()
        obligations.append({
            "id": obligation, "state": "externally-discharged",
            "artifact": artifact, "result_digest": result_digest,
        })
        certificates.append({
            "id": "certificate-" + obligation, "obligation": obligation,
            "artifact": artifact, "issuer": "external-campaign-evidence/v1",
            "result_digest": result_digest, "success": True,
        })
        if artifact not in {item["artifact"] for item in roots}:
            roots.append({"artifact": artifact, "sha256": result_digest})
    promotions = [
        {
            "id": "r5-oriented-classification", "source": "r5-coordinate",
            "target": "r5-oriented-quotient",
            "via": ["r5-present", "r5-cokernel", "r5-classify-marked", "r5-quotient-orientation"],
            "scope": "Postnikov 2-types in the displayed family",
            "claim": "orientation-free equivalence iff signed similarity",
            "state": "externally-discharged", "obligation": "r5-check-orientation",
        },
        {
            "id": "r5-local-global-descent", "source": "r5-oriented-quotient",
            "target": "r5-oriented-quotient",
            "via": ["r5-restrict-CRT", "r5-glue-signs"],
            "scope": "pairs whose local sign-set intersection is nonempty",
            "claim": "CRT restriction and synchronized gluing recover global equivalence",
            "state": "externally-discharged", "obligation": "r5-check-glue",
        },
        {
            "id": "r5-algebraic-quadratic", "source": "r5-coordinate",
            "target": "r5-quadratic", "via": ["r5-present", "r5-cokernel", "r5-Gamma"],
            "scope": "the arbitrary-rank exponent-N^2 family",
            "claim": "compute the exact deck action on Gamma(M_A)",
            "state": "externally-discharged", "obligation": "r5-check-Gamma",
        },
        {
            "id": "r5-realized-quadratic", "source": "r5-coordinate",
            "target": "r5-quadratic", "via": ["r5-present", "r5-realize", "r5-Whitehead"],
            "scope": "each selected spherical realization",
            "claim": "identify the same quadratic object with actual pi3",
            "state": "externally-discharged", "obligation": "r5-check-Whitehead",
        },
    ]
    archive = {
        "format_version": FORMAT_VERSION,
        "identifier": "Coh_poly/work608-orientation-realization-proof/r5",
        "extends": {
            "format": r4["format_version"],
            "identifier": r4["identifier"],
            "archive_digest": r4["archive_digest"],
        },
        "source_pins": [list(row) for row in SOURCE_PINS],
        "subjects": subjects,
        "constructors": constructors,
        "promotions": promotions,
        "obligations": obligations,
        "certificates": certificates,
        "trusted_roots": roots,
        "comparison_cells": [{
            "id": "r5-Gamma-realization-square",
            "left": "r5-algebraic-quadratic",
            "right": "r5-realized-quadratic",
            "state": "externally-discharged",
            "obligation": "r5-check-Whitehead",
        }],
        "descent_contract": {
            "cover": "CRT prime-power components",
            "local_data": "sets S_i(A,B) subset {+1,-1}",
            "gluing_obligation": "intersection_i S_i(A,B) is nonempty",
            "rigid_obstruction": "class of local signs in reduced H^0(components;Z/2)",
            "full_space_localization_claimed": False,
        },
        "external_checker_contract": {
            "candidate_visibility": "heuristic-only",
            "promotion_authority": "external-obligation-plus-human-mathematical-review",
            "self_certification": "forbidden",
            "full_homotopy_converse": "forbidden",
            "Gamma_reflection": "forbidden",
        },
    }
    return seal_archive(archive)


def validate(archive):
    if archive.get("format_version") != FORMAT_VERSION:
        raise ValueError("r5 format")
    if seal_archive(archive)["archive_digest"] != archive.get("archive_digest"):
        raise ValueError("r5 digest")
    subjects = {row["id"] for row in archive["subjects"]}
    obligations = {row["id"]: row for row in archive["obligations"]}
    certificates = {row["obligation"]: row for row in archive["certificates"]}
    roots = {row["artifact"]: row for row in archive["trusted_roots"]}
    constructors = {}
    levels = {"algebraic", "cellular", "homotopical", "descent"}
    required = {"id", "source", "target", "kind", "scope", "preconditions",
                "postconditions", "preserves", "forgets", "realization_level",
                "obligation"}
    for row in archive["constructors"]:
        if set(row) != required or row["id"] in constructors:
            raise ValueError("r5 constructor schema")
        constructors[row["id"]] = row
        if row["source"] not in subjects or row["target"] not in subjects:
            raise ValueError("r5 constructor endpoint")
        if (not row["scope"] or not row["preconditions"] or not row["postconditions"]
                or not row["preserves"] or not row["forgets"]
                or row["realization_level"] not in levels):
            raise ValueError("r5 constructor contract")
        obligation = row["obligation"]
        if obligation not in obligations or obligation not in certificates:
            raise ValueError("r5 obligation")
        certificate = certificates[obligation]
        if (obligations[obligation]["state"] != "externally-discharged"
                or not certificate["success"] or certificate["artifact"] not in roots
                or certificate["artifact"] == archive["identifier"]):
            raise ValueError("r5 external discharge")
    for row in archive["promotions"]:
        current = row["source"]
        if not row["scope"] or row["state"] != "externally-discharged":
            raise ValueError("r5 promotion contract")
        for name in row["via"]:
            if name not in constructors or constructors[name]["source"] != current:
                raise ValueError("r5 promotion composition")
            current = constructors[name]["target"]
        if current != row["target"] or row["obligation"] not in obligations:
            raise ValueError("r5 promotion endpoint")
    contract = archive["external_checker_contract"]
    if (contract["candidate_visibility"] != "heuristic-only"
            or contract["self_certification"] != "forbidden"
            or contract["full_homotopy_converse"] != "forbidden"
            or contract["Gamma_reflection"] != "forbidden"):
        raise ValueError("r5 safety contract")
    if archive["descent_contract"]["full_space_localization_claimed"]:
        raise ValueError("r5 localization overclaim")
    return True


def mutations(archive):
    probes = []

    def rejected(change):
        mutant = deepcopy(archive)
        change(mutant)
        mutant = seal_archive(mutant)
        try:
            validate(mutant)
        except ValueError:
            return True
        return False

    c = lambda p: p["constructors"][0]
    q = lambda p: p["promotions"][0]
    probes.extend((
        rejected(lambda p: p.update(format_version="r6")),
        rejected(lambda p: c(p).update(source="missing")),
        rejected(lambda p: c(p).update(target="missing")),
        rejected(lambda p: c(p).update(scope="")),
        rejected(lambda p: c(p).update(preconditions=[])),
        rejected(lambda p: c(p).update(postconditions=[])),
        rejected(lambda p: c(p).update(preserves=[])),
        rejected(lambda p: c(p).update(forgets=[])),
        rejected(lambda p: c(p).update(realization_level="ontology")),
        rejected(lambda p: c(p).update(obligation="missing")),
        rejected(lambda p: q(p).update(via=["r5-Gamma", "r5-present"])),
        rejected(lambda p: q(p).update(target="r5-finite-CW")),
        rejected(lambda p: q(p).update(scope="")),
        rejected(lambda p: q(p).update(state="candidate")),
        rejected(lambda p: p["certificates"][0].update(success=False)),
        rejected(lambda p: p["trusted_roots"].clear()),
        rejected(lambda p: p["external_checker_contract"].update(self_certification="allowed")),
        rejected(lambda p: p["descent_contract"].update(full_space_localization_claimed=True)),
    ))
    return probes


def evidence_bytes():
    archive = build_archive()
    probes = mutations(archive)
    result = {
        "archive": archive,
        "mutation_probes": probes,
        "checks": {
            "archive_valid": validate(archive),
            "extends_r4": archive["extends"]["format"] == "Coh_poly/reflective-proof-complex/r4",
            "nine_constructors": len(archive["constructors"]) == 9,
            "four_promotions": len(archive["promotions"]) == 4,
            "one_comparison_cell": len(archive["comparison_cells"]) == 1,
            "all_eighteen_mutations_rejected": len(probes) == sum(probes) == 18,
            "self_certification_forbidden": archive["external_checker_contract"]["self_certification"] == "forbidden",
            "full_homotopy_converse_forbidden": archive["external_checker_contract"]["full_homotopy_converse"] == "forbidden",
            "Gamma_reflection_forbidden": archive["external_checker_contract"]["Gamma_reflection"] == "forbidden",
            "full_space_localization_withheld": not archive["descent_contract"]["full_space_localization_claimed"],
        },
    }
    result["check_count"] = len(result["checks"])
    result["passed"] = sum(result["checks"].values())
    result["failures"] = sum(not value for value in result["checks"].values())
    result["evidence_digest"] = digest(result)
    return (json.dumps(result, sort_keys=True, indent=2) + "\n").encode("ascii")


def write_evidence():
    path = root() / ARCHIVE_PATH
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(evidence_bytes())


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    format_version: str
    archive_path: str
    archive_sha256: str
    constructors: int
    promotions: int
    comparison_cells: int
    mutation_probes: int
    mutations_rejected: int
    self_certification_forbidden: bool
    full_homotopy_converse_forbidden: bool
    Gamma_reflection_forbidden: bool
    failures: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    raw = evidence_bytes()
    data = json.loads(raw)
    archive = data["archive"]
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER, FORMAT_VERSION, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(archive["constructors"]), len(archive["promotions"]),
        len(archive["comparison_cells"]), len(data["mutation_probes"]),
        sum(data["mutation_probes"]),
        archive["external_checker_contract"]["self_certification"] == "forbidden",
        archive["external_checker_contract"]["full_homotopy_converse"] == "forbidden",
        archive["external_checker_contract"]["Gamma_reflection"] == "forbidden",
        data["failures"] + int(not committed),
        "additive-r5-turns-resolution-orientation-CRT-descent-cellular-realization-and-quadratic-transport-into-nine-loss-declared-externally-discharged-constructors-while-forbidding-self-certification-full-homotopy-converses-and-Gamma-reflection",
        "",
    ))


def self_check(freeze=True, check_committed=True):
    report = build_report(check_committed)
    if (report.failures or report.constructors != 9 or report.promotions != 4
            or report.comparison_cells != 1 or report.mutation_probes != 18
            or report.mutations_rejected != 18
            or not report.self_certification_forbidden
            or not report.full_homotopy_converse_forbidden
            or not report.Gamma_reflection_forbidden):
        raise AssertionError("Work 608 reflective r5")
    if report.digest != digest(replace(report, digest="")):
        raise AssertionError("Work 608 report digest")
    if freeze and report.archive_sha256 != EXPECTED_ARCHIVE_SHA256:
        raise AssertionError("Work 608 archive hash")
    if freeze and report.digest != EXPECTED_REPORT_DIGEST:
        raise AssertionError("Work 608 frozen report")
    return report


if __name__ == "__main__":
    import sys
    if "--write" in sys.argv:
        write_evidence()
    print(json.dumps(canonical(self_check(False, "--write" not in sys.argv)),
                     indent=2, sort_keys=True))
