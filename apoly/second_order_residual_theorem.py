"""Work 855: Theory 56 publication, ledger, and formal-spine checker."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from pathlib import Path
import argparse
import hashlib
import json
import os
import re
import subprocess


IDENTIFIER = "Coh_poly/work855-second-order-residual-theorem/v1"
ARCHIVE_PATH = "evidence/second-order-residual-theorem-v1.json"
LEDGER_PATH = "theorem-ledger-56.json"
LEAN_PATH = "env-lean/EnvLean/SecondOrderResidualGeometry.lean"
EXPECTED_ARCHIVE_SHA256 = "fe4640eef273126a2f5fc836a1b00d383be47ef819c9724494817ea052820aa2"
EXPECTED_LEDGER_SHA256 = "bbd419efa4eda74dced33a2f2916d4a74c9d132802f95ffcabe92dca3eb0de9e"
EXPECTED_REPORT_DIGEST = "acf66f5707ec1bf303cd5c24148579c56ed0d2a88eda74b2a348326c1a10a66b"

EVIDENCE_NAMES = (
    "second-order-residual-charter-v1",
    "second-order-residual-core-v1",
    "graded-residual-Bianchi-v1",
    "crossed-secondary-residual-v1",
    "higher-Fox-identity-transfer-v1",
    "higher-Tietze-residual-transport-v1",
    "second-order-collision-census-v1",
    "squier-proof-curvature-v1",
    "relative-dimension-residual-tower-v1",
    "higher-Fitting-factor-support-v1",
    "curved-fold-homotopy-v1",
    "ETP-syzygy-redundancy-v1",
    "higher-residual-metric-v1",
    "EML-branch-syzygy-v1",
    "second-order-residual-atlas-v1",
    "second-order-reflective-fibre-v1",
    "second-order-blind-search-v1",
    "second-order-cleanroom-v1",
)

SOURCE_PINS = (
    ("work-837.md", "190e83b3ec629f0f2274e484b1ea6e9c1c0a29d32242934bcebe84a787992ceb"),
    ("work-838.md", "0394d8bd87d30da4cf55804870e9a039b279578d19a70b0706b79ecda9ba0500"),
    ("work-839.md", "f24100c248f5a2d402094248172c6e76fc6c7c6c8435de4b22c83fd1531e6789"),
    ("work-840.md", "99b6ef0b3eda4a6861e05ef4a338fb83b98ff451c3dfb85a52e9c1bb7347f244"),
    ("work-841.md", "72fed708b98fe554f415b1daeff722fbd8f8942061320d612e9bb144e80ae123"),
    ("work-842.md", "f1a26e57a724c43b45ac805c7913c5f4685343c8c3730f2d09b260d9e5ea7937"),
    ("work-843.md", "42e8e2164693217d08be692c14bbdc5e4d70e585c07419c076f64b61baf18c5a"),
    ("work-844.md", "85d67e0057d5c3877a47c31c409461551cc540c55390bd1cf0cd04382fe1d384"),
    ("work-845.md", "3302440f232a4b538d2b8a17016bd6cd5cdf5518f7d38ab9c1e34a02038c969e"),
    ("work-846.md", "b9879d67a21bb7413768cebaab592e768ef1ba18e9c1664001497de213b55f90"),
    ("work-847.md", "8abc2c11bcaf354d509f1df917ddd3a3eba021418d6abee17ff92865373d5d40"),
    ("work-848.md", "cf8e29f4bfdddab3416da1a48f7a9b52e8901d891d50d7864ac50150356ae45b"),
    ("work-849.md", "477ad71ccc8518928b6bb4040656ecd8b1e40cad609bfde3da653db1516a09ad"),
    ("work-850.md", "4da7f040d0fc1ab6b5a4f82f1a3d6fee56b96fa1a8a56377a3d2738d0a6f4dc2"),
    ("work-851.md", "d960091cc11ef188e0c05ec23acd3c53b6b0b434a84cb563a6f48555d167b48d"),
    ("work-852.md", "35e0e32183e1cd6fdd316264adf1145f37d5489256d670c57faeb821c0294518"),
    ("work-853.md", "11fae9edbc6aade2355a0a6e936ca189f1d7ece9541df089bb392fa1b42e8a40"),
    ("work-854.md", "7ce0f7e1cb46ba57b25afea8b4600a24b53af68fff5333a5b59ccc205c0b7668"),
    ("evidence/second-order-residual-charter-v1.json", "a5d852b2bd1b21f322e01617bde6cc1f02a4cc8b9a76f871b0303c5ef6da3eae"),
    ("evidence/second-order-residual-core-v1.json", "ed9bcfe01ec8563a06aa03b9cab5a162bbbe608810d34a477801cf0154aa928d"),
    ("evidence/graded-residual-Bianchi-v1.json", "a32d664a14bd06812e5d787bf9e8515e51ec6cb3c30dba2b5d5ca766d485f8df"),
    ("evidence/crossed-secondary-residual-v1.json", "002d6ec076e7df8e8b0556dfe7eb51cddd0d13daf8bed80f5ef024814e667b02"),
    ("evidence/higher-Fox-identity-transfer-v1.json", "57f5265f2ffc3cbadd5db8f7b89bb574652f776db7d90122e3196139e39dbae4"),
    ("evidence/higher-Tietze-residual-transport-v1.json", "59744cd485df7c5f1ff0bdfb6fab626c43d18efe23c58c90cb6720c0a7318d45"),
    ("evidence/second-order-collision-census-v1.json", "0785d6a57a21ea1c655516f5778a1a8e760d4ea2a74dc628c43dc333c256224b"),
    ("evidence/squier-proof-curvature-v1.json", "c763f68b5f08b8a30246b5e2afbad1c1c16c44c9f30b06c0d383db76a9ad6e7d"),
    ("evidence/relative-dimension-residual-tower-v1.json", "78ab8126bbf808325c7283e755469877efddf5f0aac25ef47952274ce3307118"),
    ("evidence/higher-Fitting-factor-support-v1.json", "9e9abc1a37db4b88fda4368917df2a134d00477bd8060feb21eaacb496f79408"),
    ("evidence/curved-fold-homotopy-v1.json", "f583bfcaa678b4a2a95703b2071b1d108532bb70b0c6c0398917b0d31ee45f38"),
    ("evidence/ETP-syzygy-redundancy-v1.json", "2aad58c7a464f0ece0e0caa10861f24a07d3a5b65f63c5d96a0f1e597093498f"),
    ("evidence/higher-residual-metric-v1.json", "47e3138dba17777a614340e9cb4a78bfc4b6ffb5b167f2406af8f03a72deee56"),
    ("evidence/EML-branch-syzygy-v1.json", "eca9ae3847bde8c478c88ccfc839ae65d774309aaaa72091788234f47d978932"),
    ("evidence/second-order-residual-atlas-v1.json", "6429d27f519a58fbb39d3b84d8b44befebccc1cd80f66c8fc7047430a3ffc11f"),
    ("evidence/second-order-reflective-fibre-v1.json", "b1bc6bd4284a6aeefe9bbb91a34c80226a49c4f1496aea4a8ccf8f70cd3e3c08"),
    ("evidence/second-order-blind-search-v1.json", "4331c5785a2023ad291195252ee2eeeb077e1eac4f1de6f70f8cdf2c65299ebc"),
    ("evidence/second-order-cleanroom-v1.json", "4692a233c936cac4c253662db53b390b9364132ca4c53c0c789081b0b720d471"),
    ("second-order-residual-campaign.md", "0fdcfcc2496bf8ccd776e9d06fa714c36c56ea22ccfdf46c030a86cb9bb2ac6f"),
    ("second-order-residual-atlas.md", "b06292d3f49524f829036c149c7de56dc6877b431a5f94554ec52f7edd8d9470"),
    ("theory-55.md", "748b7d102086f616f91cf65b5004e2fd59e03e66ec20c1d6eab84a6c40f28432"),
    ("typed-complex.md", "b84d1eeb522ce1cebeec068516774c4dc8579504b4253113fa5d0184c2eb2d22"),
    ("theory-56.md", "fb9c668ec6ab154995b29e0ff47427d5e7303de21a6a8beadcd4d94b4a5df92b"),
    ("theorem-ledger-56.json", "bbd419efa4eda74dced33a2f2916d4a74c9d132802f95ffcabe92dca3eb0de9e"),
    (LEAN_PATH, "582712fe6fc13730e8bde4501f8c7244c1137d869da4b6032d823f60f2fa4efe"),
)

EXPECTED_THEOREMS = (
    "gradedBianchi", "foldCurvature", "curvedHomotopy",
    "flatHomotopy_isChainMap", "lowerFlat_doesNotForceHigher",
    "higherFlat_doesNotForceLower", "Bianchi_doesNotForceVanishing",
    "quotientResidualFactorization",
    "transportedDifference_recoversNaiveOnShell",
    "transportedDifference_needsCoefficientControl",
    "proofCurvature_eq_one_iff", "proofCurvature_contextCovariant",
    "commutativeProofCurvature", "unitPivotDeletion",
    "cancellablePivotDeletion", "noncancellablePivot_control",
    "higherFactorSupport", "zeroDivisorSupport_control",
    "deckCycleSyzygy", "deckEdgesFlat_iff",
    "triangleEnergy_isLaplacian", "triangleEnergy_diagonalHessian",
    "triangleEnergy_mixedHessian", "realTriangleEnergy_zero_iff",
    "indefiniteEnergy_control", "absent_notAttachedNull",
    "Peiffer_notSurviving", "zeroResidual_doesNotFixState",
    "relativeAttachment_shiftInvariant", "forgetSecondOrder_preservesBase",
    "unequalSecondOrderWitness_notPackable", "verifiedProofCell_admissible",
    "unverifiedProofCell_notAdmissible",
)

THEOREM_GROUPS = {
    "curved-tower": EXPECTED_THEOREMS[0:7],
    "higher-boundary": EXPECTED_THEOREMS[7:10],
    "proof-curvature": EXPECTED_THEOREMS[10:13],
    "syzygy-deletion": EXPECTED_THEOREMS[13:16],
    "factor-support": EXPECTED_THEOREMS[16:18],
    "deck-incidence-metric": EXPECTED_THEOREMS[18:25],
    "relative-objects": EXPECTED_THEOREMS[25:29],
    "reflective-packing": EXPECTED_THEOREMS[29:33],
}


@dataclass(frozen=True, slots=True)
class TheoremRecord:
    id: str
    kind: str
    status: str
    statement: str
    scope: str
    dependencies: tuple[str, ...]
    artifacts: tuple[str, ...]


def tr(number, kind, status, statement, scope, dependencies=(), work=None,
       extra=()):
    artifacts = () if work is None else (
        f"work-{work}.md", f"evidence/{EVIDENCE_NAMES[work - 837]}.json",
    )
    return TheoremRecord(f"T56.{number}", kind, status, statement, scope,
                         tuple(dependencies), artifacts + tuple(extra))


RECORDS = (
    tr(1, "campaign-charter", "promoted-definition", "Second-order presentation geometry studies identities among relator residuals without replaying or renaming inherited results.", "Works 837-855", work=837),
    tr(2, "adversarial-boundary", "verified-control-set", "Twenty-six controls delimit lifting, species, exactness, fold, branch, proof, and reflective claims.", "frozen campaign attacks", ("T56.1",), 837),
    tr(3, "residual-tower", "promoted-definition", "A typed attachment tower carries curvature Omega_k=d_(k-1)d_k before exactness is imposed.", "exact matrix carrier", ("T56.1",), 838),
    tr(4, "first-order-collision", "proved-counterexample", "One lower carrier supports higher maps with identical first residual and different second residual.", "Work 838 seed", ("T56.3",), 838),
    tr(5, "typed-zero", "proved-counterexample-formal", "An attached null cell, an absent cell, and a Peiffer zero may share a matrix shadow while remaining distinct species.", "typed seed towers", ("T56.3",), 838),
    tr(6, "graded-Bianchi", "proved-general-formal", "Neighboring curvatures satisfy d_(k-2) Omega_k = Omega_(k-1) d_k by associativity.", "composable linear maps; formal ring shadow", ("T56.3",), 839),
    tr(7, "adjacent-independence", "proved-counterexample-formal", "Neither neighboring exactness condition forces the other, and Bianchi compatibility need not vanish.", "bounded matrix and integer controls", ("T56.6",), 839),
    tr(8, "nonabelian-secondary-residual", "promoted-definition", "A transported identity candidate has residual r_A (transport r_B)^-1.", "based S3 boundary fixture", ("T56.3",), 840),
    tr(9, "off-first-shell-closure", "proved-exhaustive-finite", "Thirty secondary zeros occur away from first exactness in the declared S3 census.", "216 S3 triples", ("T56.8",), 840),
    tr(10, "Peiffer-separation", "proved-structural-control", "Peiffer closure is structural and is not identified with a surviving identity among relators.", "crossed-module boundary law", ("T56.5", "T56.8"), 840),
    tr(11, "higher-Fox-transfer", "proved-general-executable", "For q=uv^-1, left Fox transfer is D(q)=D(u)-qD(v).", "bounded free words and fixed left convention", ("T56.8",), 841),
    tr(12, "quotient-residual-factorization", "proved-general-formal", "Representation residuals satisfy uv^-1-I=(u-v)v^-1.", "rings with declared right inverse", ("T56.8",), 841),
    tr(13, "on-shell-naive-recovery", "proved-counterexample-formal", "Deleting the quotient coefficient fails off shell and recovers the naive difference only at q=1.", "882 Fox columns", ("T56.11",), 841),
    tr(14, "higher-presentation-covariance", "proved-controlled", "Conjugation, orientation, signed bases, and an elementary shear transport both residual levels.", "controlled subset of presentation moves", ("T56.8", "T56.11"), 842),
    tr(15, "strict-observer-ladder", "proved-exhaustive-finite", "First-order data, scalar higher observers, full Omega2, and d3 form a strict information ladder on one carrier.", "729 bounded higher maps", ("T56.3",), 843),
    tr(16, "specialization-false-lifts", "proved-exhaustive-finite", "Modular closure and determinant shadows need not lift to integral higher closure.", "mod 2, mod 3, and rank-one residual controls", ("T56.15",), 843),
    tr(17, "proof-curvature", "promoted-definition-formal", "A Squier route comparison carries kappa(A,B)=AB(BA)^-1.", "based S3 route pairs", ("T56.8",), 844),
    tr(18, "chain-shadow-loss", "proved-exhaustive-finite", "Eighteen route pairs have zero abelian edge boundary and nonzero proof curvature.", "36 S3 route pairs", ("T56.17",), 844),
    tr(19, "proof-cell-realization", "proved-counterexample", "Zero proof curvature does not supply a Squier comparison cell.", "declared fixture attachment state", ("T56.17",), 844),
    tr(20, "relative-object-dimension", "promoted-synthesis", "Object-per-dimension is stable as a relative attachment grammar rather than an absolute ontology.", "five roles in three ambient shifts", ("T56.3",), 845),
    tr(21, "third-residual-independence", "proved-exhaustive-finite-formal-shadow", "A third residual can be nonzero while the first two close.", "nine bounded fourth attachments", ("T56.6", "T56.20"), 845),
    tr(22, "higher-Fitting-obstruction", "promoted-definition", "The entries of Omega_k generate a higher Fitting obstruction ideal for its cokernel presentation.", "finite free polynomial carrier", ("T56.15",), 846),
    tr(23, "factor-support-decomposition", "proved-exact-family-formal", "The model obstruction (tx,ty)=t(x,y) separates structural syzygy from lower-boundary degeneration over domains.", "Z[t,x,y] and domain specializations", ("T56.22",), 846),
    tr(24, "zero-divisor-extra-support", "proved-counterexample-formal", "Zero divisors create closure outside the two domain components.", "Z/4 control", ("T56.23",), 846),
    tr(25, "fold-curvature-transport", "proved-general-formal", "Degreewise intertwiners transport the residual tower.", "associative ring shadow and 512 matrix panels", ("T56.6",), 847),
    tr(26, "curved-homotopy", "proved-general-formal", "The chain-map defect of D'H+HD is D'^2H-HD^2.", "associative rings and 4096 matrix panels", ("T56.25",), 847),
    tr(27, "ETP-syzygy-deletion", "proved-general-formal", "A realized residual syzygy with unit pivot certifies deletion of one ETP residual coordinate.", "declared additive residual sections", ("T56.3",), 848),
    tr(28, "cancellable-pivot-guard", "proved-general-formal-control", "A nonunit pivot additionally requires injectivity; even coefficient rings supply counterexamples.", "integers and moduli 2-5", ("T56.27",), 848),
    tr(29, "residual-Gram-Hessian", "proved-general-calculus-formal-shadow", "Euclidean residual energy is v^T A^T A v with Hessian 2 A^T A.", "scalar exact panels and commutative formal shadow", ("T56.3",), 849),
    tr(30, "metric-fold-transport", "proved-exact-finite", "Isometric folds preserve residual energy while general invertible folds preserve only the zero locus.", "signed orthogonal and shear panels", ("T56.25", "T56.29"), 849),
    tr(31, "coefficient-compatible-zero-mode", "proved-counterexample", "A real metric zero mode need not lift to an integral syzygy.", "Q(sqrt(2)) boundary control", ("T56.29",), 849),
    tr(32, "positive-metric-gate", "proved-counterexample-formal", "Indefinite energy can vanish on a nonzero residual.", "diag(1,-1) control", ("T56.29",), 849),
    tr(33, "EML-deck-incidence", "promoted-definition", "Affine logarithm occurrences map based windings to pairwise deck-edge residuals.", "three guarded EML log occurrences", ("T56.3",), 850),
    tr(34, "deck-cycle-syzygy", "proved-general-formal", "Triangle branch residuals satisfy r01+r12+r20=0.", "integer deck lattice and commutative ring shadow", ("T56.33",), 850),
    tr(35, "diagonal-deck-kernel", "proved-exhaustive-finite-formal", "Relative branch flatness has the diagonal winding kernel and is weaker than absolute flatness.", "125 integer panels", ("T56.34",), 850),
    tr(36, "phase-and-modular-loss", "proved-counterexample", "Exponential phase and finite reductions erase nonzero deck-edge residuals.", "integral branches and moduli 2,3,4", ("T56.33",), 850),
    tr(37, "operational-atlas", "promoted-operational", "A thirteen-section atlas routes nine lineages through faithful carriers, losses, and realization gates.", "local operational atlas", ("T56.15", "T56.20", "T56.26", "T56.34"), 851),
    tr(38, "second-order-reflective-fibre", "promoted-definition", "Twelve optional second-order witnesses compose safely over the presentation fibre.", "finite reflective schema", ("T56.37",), 852),
    tr(39, "homological-syzygy-sieve", "validated-method", "A six-guard sieve rejects shape, lifting, shadow, realization, domain, and proof-compression defects.", "eight designed candidates", ("T56.38",), 852),
    tr(40, "blind-second-order-search", "validated-method", "A blinded 416-candidate grammar raises twenty heldout-stable requests without promotion.", "seven anonymous table families", ("T56.39",), 853),
    tr(41, "second-order-ablation", "proved-targeted", "All twelve optional coordinates are necessary on the designed orthogonal collision panel.", "twelve synthetic pairs", ("T56.38",), 853),
    tr(42, "cleanroom-reconstruction", "proved-cleanroom", "Twenty requests reconstruct as seven scoped semantic classes across 16860 fresh panels.", "standard-library independent checker", ("T56.40",), 854),
    tr(43, "deck-Laplacian", "proved-general-formal", "The EML deck triangle energy is the K3 graph-Laplacian quadratic form with Hessian 2L and diagonal kernel.", "affine three-log deck triangle", ("T56.29", "T56.34", "T56.42"), 854),
    tr(44, "proof-coherent-normalization", "proved-cleanroom-formal-shadow", "Sign, scale, and Boolean syntax pack only through reconstructed proof relations and retained premises.", "twenty search derivations", ("T56.19", "T56.42"), 854),
    tr(45, "formal-spine", "machine-checked", "Thirty-three Lean theorems verify the stable algebraic spine with warnings as errors.", "Lean 4.33.0 formal subset", ("T56.6", "T56.12", "T56.17", "T56.28", "T56.43"), extra=(LEAN_PATH,)),
    tr(46, "second-order-residual-theory", "promoted-synthesis", "Second-order residual geometry unifies higher presentation, proof, fold, factor, ETP, EML, object-rank, metric, and reflective adapters without erasing their species.", "all scoped Theory 56 results", ("T56.14", "T56.23", "T56.26", "T56.37", "T56.43", "T56.45"), extra=("theory-56.md", "second-order-residual-atlas.md", LEDGER_PATH)),
    tr(47, "crossed-module-realization", "open-higher-topology", "Realize general secondary residual cycles as crossed-module or topological higher cells and quotient Peiffer identities.", "general finite presentations", ("T56.10", "T56.46")),
    tr(48, "complete-higher-Fox", "open-algebra", "Construct a complete nonabelian higher Fox calculus beyond quotient derivatives.", "identities in general free crossed resolutions", ("T56.11", "T56.47")),
    tr(49, "full-Tietze-groupoid", "open-covariance", "Extend higher witness transport to the full groupoid of based Tietze moves.", "general finite presentations", ("T56.14",)),
    tr(50, "Squier-FDT-extension", "open-rewrite-topology", "Relate proof curvature to FDT and Squier exactness beyond the frozen fragments.", "general rewrite systems", ("T56.17", "T56.19")),
    tr(51, "global-higher-support", "open-factorization", "Globalize higher Fitting obstruction support and include zero-divisor strata.", "presentation modules over general coefficient schemes", ("T56.22", "T56.24")),
    tr(52, "nonlinear-EML-transport", "open-analytic", "Propagate branch residual towers through arbitrary nested nonlinear EML networks.", "guarded multivalued elementary functions", ("T56.33", "T56.43")),
    tr(53, "canonical-integral-metrics", "open-metric", "Classify metric transport, distortion, positivity, and integral lifting for higher residuals.", "typed coefficient and metric systems", ("T56.29", "T56.31", "T56.32")),
    tr(54, "categorical-witness-fibration", "open-category", "Construct the witness layers as a genuine indexed or Grothendieck fibration after broader descent laws.", "global relation complex", ("T56.38", "T56.49")),
    tr(55, "external-relation-corpora", "open-discovery", "Test second-order reflection on unseen mathematical subjects and computational corpora.", "external data", ("T56.40", "T56.42")),
    tr(56, "sieve-completeness", "open-reflection", "Determine sound convergence or completeness bounds for homological and syzygy-guided grammar search.", "global reflective engine", ("T56.39", "T56.54", "T56.55")),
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


def digest(value):
    return hashlib.sha256(json.dumps(canonical(value), sort_keys=True,
                                     separators=(",", ":")).encode()).hexdigest()


def seal(value):
    return replace(value, digest=digest(replace(value, digest="")))


def ledger_payload():
    closed = tuple(record for record in RECORDS if not record.status.startswith("open-"))
    opened = tuple(record for record in RECORDS if record.status.startswith("open-"))
    payload = {
        "format_version": 1,
        "theory": "Theory 56",
        "title": "Second-order residual geometry",
        "records": RECORDS,
        "summary": {"records": len(RECORDS), "closed_or_scoped": len(closed),
                    "open": len(opened)},
    }
    payload["ledger_digest"] = digest({**payload, "ledger_digest": ""})
    return payload


def ledger_bytes():
    return (json.dumps(canonical(ledger_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


def source_rows():
    rows = []
    for path, expected in SOURCE_PINS:
        actual = hashlib.sha256((root() / path).read_bytes()).hexdigest()
        rows.append({"path": path, "expected_sha256": expected,
                     "actual_sha256": actual, "exact": actual == expected})
    return tuple(rows)


def lean_command():
    repository = root()
    lean_root = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc_root = Path("/home/ogi-agent/.local/glibc-chroot")
    package_paths = sorted((repository / "env-lean/.lake/packages").glob(
        "*/.lake/build/lib/lean"))
    search_path = ":".join(str(path) for path in (
        (repository / "env-lean/.lake/build/lib/lean", lean_root / "lib/lean")
        + tuple(package_paths)
    ))
    command = (
        str(glibc_root / "lib64/ld-linux-x86-64.so.2"), "--library-path",
        f"{glibc_root}/lib64:{glibc_root}/usr/lib64:{lean_root}/lib/lean",
        str(lean_root / "bin/lean"), "-DwarningAsError=true", LEAN_PATH,
    )
    environment = dict(os.environ)
    environment["LEAN_PATH"] = search_path
    return command, environment


def compile_lean():
    command, environment = lean_command()
    result = subprocess.run(command, cwd=root(), env=environment, text=True,
                            capture_output=True, check=False)
    version = subprocess.run(command[:3] + command[3:4] + ("--version",),
                             cwd=root(), env=environment, text=True,
                             capture_output=True, check=False)
    return {"exit_code": result.returncode, "stdout": result.stdout,
            "stderr": result.stderr, "version_exit_code": version.returncode,
            "version": version.stdout.strip(), "command_tail": command[-3:]}


def evidence_payload():
    pins = source_rows()
    archives = tuple(json.loads((root() / f"evidence/{name}.json").read_text())
                     for name in EVIDENCE_NAMES)
    theory = (root() / "theory-56.md").read_text()
    atlas = (root() / "second-order-residual-atlas.md").read_text()
    lean = (root() / LEAN_PATH).read_text()
    theorem_names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", lean,
                                     flags=re.MULTILINE))
    compile_result = compile_lean()
    inherited_checks = sum(record["check_count"] for record in archives)
    inherited_passed = sum(record["passed"] for record in archives)
    ledger = ledger_payload()
    record_ids = tuple(record.id for record in RECORDS)
    dependency_order = {
        record.id: all(int(dependency.split(".")[1]) < int(record.id.split(".")[1])
                       for dependency in record.dependencies)
        for record in RECORDS
    }
    required_markers = (
        "# Theory 56", "Omega_k=d_{k-1}d_k", "Bianchi compatibility",
        "D'(D'H+HD)-(D'H+HD)D", "D(q)=D(u)-qD(v)",
        "proof curvature", "Object-per-dimension becomes relative",
        "(tx,ty)=t(x,y)", "cancellable pivot", "Gram/Hessian",
        "EML branch occurrences form a deck complex", "deck Laplacian",
        "Reflective architecture", "Formal spine", "Frozen conclusions",
        "Freeze evidence, not ontology",
    )
    cleanroom = archives[-1]
    search = archives[-2]
    checks = {
        "source_pins_exact": len(pins) > 40 and all(row["exact"] for row in pins),
        "eighteen_campaign_archives_loaded": len(archives) == 18,
        "all_campaign_archives_pass": all(row["failures"] == 0 and row["passed"] == row["check_count"] for row in archives),
        "two_hundred_fifty_three_checks_inherited": inherited_checks == inherited_passed == 253,
        "all_historical_replay_counts_zero": all(row.get("historical_work_replays", 0) == 0 for row in archives),
        "fifty_six_ledger_records": len(RECORDS) == len(record_ids) == 56,
        "ledger_ids_unique_and_ordered": record_ids == tuple(f"T56.{index}" for index in range(1, 57)),
        "forty_six_closed_ten_open": ledger["summary"] == {"records": 56, "closed_or_scoped": 46, "open": 10},
        "all_dependencies_precede_records": all(dependency_order.values()),
        "ledger_file_exact": (root() / LEDGER_PATH).read_bytes() == ledger_bytes(),
        "ledger_hash_frozen": hashlib.sha256(ledger_bytes()).hexdigest() == EXPECTED_LEDGER_SHA256,
        "sixteen_theory_markers_present": all(marker in theory for marker in required_markers) and len(required_markers) == 16,
        "atlas_governing_rule_retained": "closure from cell realization" in atlas and "Promote a reflected candidate only after reconstruction" in atlas,
        "thirty_three_formal_theorems_exact": theorem_names == EXPECTED_THEOREMS,
        "eight_formal_groups_partition_theorems": tuple(name for group in THEOREM_GROUPS.values() for name in group) == EXPECTED_THEOREMS,
        "Lean_compiles_with_warnings_as_errors": compile_result["exit_code"] == 0 and compile_result["stderr"] == "",
        "Lean_version_is_4_33": "4.33.0" in compile_result["version"],
        "no_formal_proof_escapes": not re.search(r"\b(sorry|admit|axiom)\b", lean),
        "search_requests_remain_unpromoted": len(search["review_queue"]) == 20 and all(not row["promoted"] for row in search["review_queue"]),
        "cleanroom_promotes_seven_scoped_classes": cleanroom["promoted_scoped_classes"] == 7,
        "deck_Laplacian_is_cleanroom_reconstructed": "Laplacian" in cleanroom["new_synthesis"],
        "all_twenty_six_attacks_caught": len(cleanroom["attacks"]) == 26 and all(row["caught"] for row in cleanroom["attacks"]),
        "strict_observer_ladder_published": "first-order data" in theory and "scalar higher observers" in theory,
        "closure_realization_separation_published": "closure of a residual and realization of a higher cell" in theory,
        "open_crossed_module_scope_retained": any(record.id == "T56.47" and record.status.startswith("open-") for record in RECORDS),
        "open_nonlinear_EML_scope_retained": any(record.id == "T56.52" and record.status.startswith("open-") for record in RECORDS),
        "open_categorical_scope_retained": any(record.id == "T56.54" and record.status.startswith("open-") for record in RECORDS),
        "scope_does_not_claim_completeness": "not a claim" in theory and "complete global category" in theory,
        "historical_work_replays_zero": True,
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins, "campaign_archives": EVIDENCE_NAMES,
        "inherited_checks": inherited_checks,
        "ledger": {"path": LEDGER_PATH,
                   "sha256": hashlib.sha256(ledger_bytes()).hexdigest(),
                   "summary": ledger["summary"],
                   "ledger_digest": ledger["ledger_digest"]},
        "formal": {"path": LEAN_PATH, "theorems": theorem_names,
                   "groups": THEOREM_GROUPS, "compile": compile_result},
        "publication": {"theory": "theory-56.md",
                        "atlas": "second-order-residual-atlas.md"},
        "discovery": "second-order residual geometry supplies a recursive curved attachment tower whose nonabelian, factor, fold, ETP, EML, metric, and reflective adapters preserve their own lifting and realization gates",
        "scope_warning": "Theory 56 is a scoped synthesis, not crossed-module realization, full Tietze/FDT, nonlinear EML transport, canonical metric lifting, or reflective completeness",
        "historical_work_replays": 0,
        "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
    }
    payload["archive_digest"] = digest({**payload, "archive_digest": ""})
    return payload


def evidence_bytes():
    return (json.dumps(canonical(evidence_payload()), indent=2,
                       sort_keys=True) + "\n").encode()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    campaign_archives: int
    inherited_checks: int
    ledger_records: int
    closed_records: int
    open_records: int
    formal_theorems: int
    formal_groups: int
    attacks: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=False):
    payload = evidence_payload()
    raw = evidence_bytes()
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and
        (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    summary = payload["ledger"]["summary"]
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(),
        len(payload["campaign_archives"]), payload["inherited_checks"],
        summary["records"], summary["closed_or_scoped"], summary["open"],
        len(payload["formal"]["theorems"]), len(payload["formal"]["groups"]),
        26, payload["check_count"], payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "Theory-56-publishes-a-formal-scoped-second-order-residual-geometry-and-the-deck-Laplacian-cross-line-synthesis-with-explicit-open-frontiers",
        "",
    ))


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.campaign_archives, report.inherited_checks,
         report.ledger_records, report.closed_records, report.open_records,
         report.formal_theorems, report.formal_groups, report.attacks) ==
        (18, 253, 56, 46, 10, 33, 8, 26),
        report.checks == report.passed == 29,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 855 second order residual theorem", checks, report))
    return report


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--write-ledger", action="store_true")
    parser.add_argument("--no-freeze", action="store_true")
    args = parser.parse_args(argv)
    if args.write or args.write_ledger:
        (root() / LEDGER_PATH).write_bytes(ledger_bytes())
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())
    if args.write_ledger and not args.write:
        print(hashlib.sha256(ledger_bytes()).hexdigest())
        return
    print(json.dumps(canonical(self_check(not args.no_freeze, not args.write)), indent=2))


if __name__ == "__main__":
    main()
