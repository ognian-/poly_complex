"""Work 835: Theory 55 publication, ledger, atlas, and formal-spine checker."""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess


IDENTIFIER = "Coh_poly/work835-presentation-residual-transfer-theorem/v1"
ARCHIVE_PATH = "evidence/presentation-residual-transfer-theorem-v1.json"
LEDGER_PATH = "theorem-ledger-55.json"
LEAN_PATH = "env-lean/EnvLean/PresentationResidualTransfer.lean"
EXPECTED_ARCHIVE_SHA256 = "c326225dec20e7aade319156b15cd72f1f1d98bf1e7af04afa35f7dcc2ee22f9"
EXPECTED_LEDGER_SHA256 = "6ecdbd7cacf367d8e510919e48df136f2f754e48e5919409c997a3cb1b5857ad"
EXPECTED_REPORT_DIGEST = "bec4fce88660b1298d1abc90f5acd707025639356d5f9799fbb6ed2ea5b11a17"

EVIDENCE_NAMES = (
    "presentation-residual-transfer-charter-v1",
    "presentation-residual-core-v1",
    "Fox-residual-transfer-v1",
    "smith-character-kernel-v1",
    "twisted-Fitting-jump-v1",
    "nonabelian-presentation-residual-v1",
    "presentation-move-transport-v1",
    "ETP-multi-attachment-filling-v1",
    "EML-vector-branch-lattice-v1",
    "presentation-module-factorization-v1",
    "presentation-syzygy-dimensions-v1",
    "presentation-fold-base-change-v1",
    "presentation-rank-metric-geometry-v1",
    "presentation-residual-bridge-atlas-v1",
    "presentation-reflective-chart-v1",
    "presentation-sieved-search-v1",
    "presentation-sieved-cleanroom-v1",
    "presentation-campaign-review-v1",
)

SOURCE_PINS = (
    ("work-817.md", "6d394c40d2bc1b4690e4387f0e3b9975ec5893a8271099636ecfc7e478019d13"),
    ("work-818.md", "87ea8ba964e7f8ef9589c257bff7534a221775cd8a61e71dc6553cdb014bee64"),
    ("work-819.md", "94b52ffd8de8c01157a5da25422cfc57ea7ebc29426faab8f83dac6e34dfdb7e"),
    ("work-820.md", "ae7b79c0681ebe67a1982d5be6383801d963b2e0809707c5fb6fc4a1e91180b5"),
    ("work-821.md", "427e7e8f85801cb377561f6f41d94e99448832df152ab3ef12449ed645628ebe"),
    ("work-822.md", "2d151807a2be9317dc688983ce2b0431c13207983c88e083c9073ef3c3280101"),
    ("work-823.md", "848595a88941213d7ad8fd6ec3919de1d0f55f68a8d286bb71f29a62fc555a00"),
    ("work-824.md", "43d5b104424a1b8204ecd211bd711303d26d758bb1e06615fd5757a4ab728300"),
    ("work-825.md", "65b1114563df3509dcf79678795c24a800bdf41526dd23fd364a6e8b8393adc4"),
    ("work-826.md", "e858b4d39af6d8fec1af611bc1786fce88c1930d4635b17391f1edf9c2765a9e"),
    ("work-827.md", "9914b22f5eb5b2f407d27cea5ff1c7a037ddf29862342d75682d9d3bd265a095"),
    ("work-828.md", "14ae2c3ee70abd3dfc6cce179ab28e3c22e852a9db8cc308cca88d05263ffede"),
    ("work-829.md", "38c8392a9af5f1b9f910f45a538a27c23ee9a1b609e9ffa67666b552d09ebddf"),
    ("work-830.md", "8fe04a940351a727ed4aa7f20f9ac63691181701ee38858560c7707aff4c2f86"),
    ("work-831.md", "b3e525db78dab58eded13ea94ee2fed248a57b3479ef35f3b7fa92dd2ae3b5fa"),
    ("work-832.md", "bc74078442e40ac938dc1119a153359c8a8505fb66f05a7bc51f6b6de535186b"),
    ("work-833.md", "00a35881aefee7db6102ce7ed7acdafc1ca004e24f25e008626d15938c010a91"),
    ("work-834.md", "c1b6ac046383a761bf440c672e09bb8faaa8d9e284c03042076acf45df7c21cc"),
    ("evidence/presentation-residual-transfer-charter-v1.json", "81009fb55b836f7601ea3c90ed9b84729d8d3137c5e2d1507327832f2e3c258d"),
    ("evidence/presentation-residual-core-v1.json", "2edd7f5c35a4175dbc1166ed78aebed19110a507601a024e8b1fb3f86a21e2a8"),
    ("evidence/Fox-residual-transfer-v1.json", "bac0fbcea17f36f6c98cee9c920b1c7f756362ebf07bb270d994e6b1c6be80a4"),
    ("evidence/smith-character-kernel-v1.json", "d49eb282223e190882c99662af10a760e7cf9719e3aa38d5336ae73b7bab221b"),
    ("evidence/twisted-Fitting-jump-v1.json", "53b706a78cbc4066b3ecfc1298d80e7edcbd5af4de975f6cb3e2cd58879c11d9"),
    ("evidence/nonabelian-presentation-residual-v1.json", "076c9b23b6e00a48d7f512f3ffd234f3d80b97c5b540132042077cf41068fae0"),
    ("evidence/presentation-move-transport-v1.json", "9d9f6e5af8f680eb8e6010812438405f6ade3bc508e456b38b18422a936c0877"),
    ("evidence/ETP-multi-attachment-filling-v1.json", "9570587969a1044502fd2e4bc1fa9a66d6d01322718769eb67a09ca93ba02db8"),
    ("evidence/EML-vector-branch-lattice-v1.json", "cfd23defa943f3b3e11494ad51df6232bc3361240166a5c5fecdb3f5592408aa"),
    ("evidence/presentation-module-factorization-v1.json", "56fdc469602ace7f33f4e07cf28644ccbe8cd28bb17233e2ceecf496a75a82f0"),
    ("evidence/presentation-syzygy-dimensions-v1.json", "fde162f2f422cf366e1d0c9f7a65ba925e7d44151301730d8b7d1225ae17f74c"),
    ("evidence/presentation-fold-base-change-v1.json", "e9d5a8a3fc4ca2cfcb3da8318e2381af738d06a98716bfad96acec9f32406674"),
    ("evidence/presentation-rank-metric-geometry-v1.json", "e53ec0f798226db5e2b19fb3ab83fcb7afef0a80920bad12ba2bee341f864170"),
    ("evidence/presentation-residual-bridge-atlas-v1.json", "a149ea34dc4b32889defcc5d975120851ef594b8472e6ce4e757c1b5420fa9aa"),
    ("evidence/presentation-reflective-chart-v1.json", "acb915ba933420944c1b49a13c6097ac486d22ac2dd5937f3992778696ca0815"),
    ("evidence/presentation-sieved-search-v1.json", "97af27cfb788ace3e91cdc7ee2b78a6fcd47402ffd83b91faf6a033033a07661"),
    ("evidence/presentation-sieved-cleanroom-v1.json", "646c14606702aea7628c332aeb259dae5de9a6f8d9645588ca0533e8703378da"),
    ("evidence/presentation-campaign-review-v1.json", "c46ac3dd44b5fdc31de48c865afc22e3aaebaf294766e5d0d1abe15fb34cd22f"),
    ("apoly/presentation_residual_transfer_charter.py", "12be35b20a78466a4737fb173c5790252d79a7c80ba85790898c5b38c961aa77"),
    ("apoly/presentation_residual_core.py", "e50c56ca0e546f25a0137bb1a6c3be9a4ab06c74fadd14f8da10386ce312c7b7"),
    ("apoly/fox_residual_transfer.py", "a43e0feadb41779f7873254ce3df1080061ef7ae030eac56dbd809f9e3cf5ee0"),
    ("apoly/smith_character_kernel.py", "6807ef0c34347f28989feb2aa86faf059a30d6e5b540c7eaf334692275acdbb5"),
    ("apoly/twisted_fitting_jump.py", "dc0ebfd6fe431760a13ab8c901e5466722ca89503f38042839b4a39f208d1aa4"),
    ("apoly/nonabelian_presentation_residual.py", "a7ee2bdd81966ae4ca0980282314e5d45b75e4520c2312c15fe9a62ad2ff9baa"),
    ("apoly/presentation_move_transport.py", "a7f3c447b98574e4b72d448b353c078783ac04a4d2de3361b198e49d780fef33"),
    ("apoly/etp_multi_attachment_filling.py", "43dc59cadb2dd732a235fa928984567ae0f6d32a4c3b7f1c0c41968bfe54e1c0"),
    ("apoly/eml_vector_branch_lattice.py", "18cbac57e78ff2950ed1cf579afb472d7eb206bfa111c94aa15ac198d1ee95f8"),
    ("apoly/presentation_module_factorization.py", "1c37ce42dc0b66bc1f6cedd310fa7b4bcdd2d2eb0dc37a7f862ea207b0ecad57"),
    ("apoly/presentation_syzygy_dimensions.py", "19ffb0f8e24931b95f736b8d20f1a5e720214340c384d2b114509848843d0a4f"),
    ("apoly/presentation_fold_base_change.py", "951b1784d88e50085c0ce138ad9c6ad85954fd0c551f5aabe8c738b5b4eb02c5"),
    ("apoly/presentation_rank_metric_geometry.py", "7bd5f702b0a97afe08e03d0783a58fbbeb5add172eb2d442a0bdfcf23231fb2f"),
    ("apoly/presentation_residual_bridge_atlas.py", "8c126e92542e1fab82b5961a5ca8a0fdb9150e42d5ee6a418379311136fb61c1"),
    ("apoly/presentation_reflective_chart.py", "3d9138ba1770a5ef95cac3e75d2b8994070b8ec88374ae2ff47539dc875ae4d0"),
    ("apoly/presentation_sieved_search.py", "c75b02534a65b3e1f5e706ebf41ea8cfeae9a7451ca4fa9687dee6d1c77013cc"),
    ("apoly/presentation_sieved_cleanroom.py", "48437fd630167d3f729e506f73e3fdfab4ccc90dca836ded2dcbc769dd3fe4e1"),
    ("apoly/presentation_campaign_review.py", "f5b81a2b0133f48c1c3753ff5bdce1c7f696e902b2ed18c91cdeedb440327cb8"),
    ("presentation-residual-transfer-campaign.md", "67f4e63b2e39a19c54ff49320264000d3304b92b706583e149ac0dd2774a37a6"),
    ("presentation-residual-bridge-atlas.md", "ac7c32f515b2e66aebb45d2cbbda7d4ad1ce8bc0e4ed50ca42ef67b263611eff"),
    ("theory-54.md", "a7839f2469b1833c37dc206cee026bc2ca2b3bcd85346552f9b1bfe50573e34b"),
    ("theorem-ledger-54.json", "381f789aa71e6869bf74b927bdf3db425cd33fdacb3c36700f17d93bb96aeb36"),
    ("exact-ranked-reflection-atlas.md", "5be0ae75f569abfd3b4b4c423d41922e1801f398481b3dd44888f64d1b540972"),
    ("typed-complex.md", "b84d1eeb522ce1cebeec068516774c4dc8579504b4253113fa5d0184c2eb2d22"),
    ("theory-1.md", "dc4632b457e49718e9f8580d2e4e16deb5f4902386cc1cb293b3c7dfe951bea7"),
    ("theory-55.md", "748b7d102086f616f91cf65b5004e2fd59e03e66ec20c1d6eab84a6c40f28432"),
    ("presentation-residual-transfer-atlas.md", "ac082cdc9953cf285f189cbaf41535fa61b5ce38e2094b181dc0dd1ee4311d22"),
    (LEAN_PATH, "152c4050c5ddeb7e2c96eca4d38fa717057a821942c51713c2dee4103e4ffd7d"),
)

EXPECTED_THEOREMS = (
    "productResidual", "residualZero_of_eqOne", "productExact_of_eachExact",
    "conjugationResidual", "inverseResidual", "foxProductSyzygy",
    "duplicateColumnSyzygy", "transportedCoefficient_isNecessaryControl",
    "nestedProductDerivative", "commonWeight_factorsFromPacket",
    "commonWeight_preservesZeroPacket", "multiFill_nil",
    "multiFill_cons_iff", "multiFill_append_iff", "multiFill_pair_iff",
    "aggregateZero_notMultiFill", "smithTorsionCount_nil",
    "smithTorsionCount_singleton", "smithTorsionCount_append",
    "smithKernelCount_cyclic", "smithKernelCount_free",
    "cauchyBinet_threeByTwo", "orientationFlip_preservesGramEntry",
    "scalarPhaseHessian", "zeroDet_doesNotForceZeroMatrix",
    "sameDet_doesNotForceSameEntries", "productIntertwines",
    "residualIntertwines", "linearCombinationIntertwines",
    "exactFold_iterates", "partialOperatorFold_notCoefficientDescent",
    "forgetPresentation_preservesTheory54",
    "unequalPresentationWitness_notPackable",
    "unverifiedProofCell_notAdmissible", "verifiedProofCell_isAdmissible",
    "nearZero_isNotExact", "finiteShadow_doesNotRecoverInteger",
)

THEOREM_GROUPS = {
    "residual-algebra": EXPECTED_THEOREMS[0:5],
    "Fox-syzygy": EXPECTED_THEOREMS[5:11],
    "multi-fill": EXPECTED_THEOREMS[11:16],
    "Smith-count": EXPECTED_THEOREMS[16:21],
    "Gram-minors": EXPECTED_THEOREMS[21:26],
    "representation-descent": EXPECTED_THEOREMS[26:31],
    "nested-witness-packing": EXPECTED_THEOREMS[31:35],
    "exactness-controls": EXPECTED_THEOREMS[35:37],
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
        f"work-{work}.md", f"evidence/{EVIDENCE_NAMES[work - 817]}.json",
    )
    return TheoremRecord(f"T55.{number}", kind, status, statement, scope,
                         tuple(dependencies), artifacts + tuple(extra))


RECORDS = (
    tr(1, "campaign-charter", "promoted-definition", "A finite based presentation carries one residual coordinate per relator.", "Theory 55 campaign", work=817),
    tr(2, "adversarial-boundary", "verified-control-set", "Twenty-four mutations delimit word, residual, chain, factor, branch, fold, metric, and reflective claims.", "frozen campaign controls", ("T55.1",), 817),
    tr(3, "based-word-carrier", "proved-exact", "Reduced based words retain attaching provenance before abelianization.", "free groups on the declared generators", ("T55.1",), 818),
    tr(4, "exponent-projection", "proved-general", "Exponent sums are the abelian cellular boundary of a based word.", "finite free words", ("T55.3",), 818),
    tr(5, "word-cellular-collision", "proved-counterexample", "The empty word and a commutator can share exponent boundary and ordinary Betti data.", "two-relator seed presentations", ("T55.4",), 818),
    tr(6, "Fox-derivative", "promoted-definition", "Fox columns linearize based relators over the free group ring.", "fixed free basis and left Fox convention", ("T55.3",), 819),
    tr(7, "Fox-fundamental-formula", "proved-general-executable", "Every relator residual factors through Fox coefficients and generator residuals.", "integral free group rings", ("T55.6",), 819),
    tr(8, "representation-residual-transfer", "proved-general-formal-shadow", "Every ring representation transports the Fox residual identity, including noncommuting matrix images.", "unital representations with fixed side convention", ("T55.7",), 819),
    tr(9, "exact-chain-gate", "promoted-synthesis", "Specialized Fox operators are admitted as twisted chains only when every relator residual vanishes.", "declared representation and presentation", ("T55.8",), 819),
    tr(10, "Smith-profile", "promoted-definition", "Smith factors stratify the finite abelian shadow of the exponent relation matrix.", "integer relation matrices", ("T55.4",), 820),
    tr(11, "Smith-kernel-count", "proved-general-exhaustive", "The modulo-N kernel count is N^(n-r) times the product of gcd(N,d_i).", "integer matrices and positive N", ("T55.10",), 820),
    tr(12, "cyclic-recovery", "proved-general-formal-core", "The cyclic gcd(k,N) attachment law is the one-column Smith instance.", "one generator and one degree-k relator", ("T55.11",), 820),
    tr(13, "Smith-nonabelian-loss", "proved-counterexample", "Smith data cannot recover commutator attaching information.", "seed collision", ("T55.5", "T55.11"), 820),
    tr(14, "twisted-chain-admissibility", "verified-gate", "Twisted ranks and homology are evaluated only at exact representation points.", "finite character panels", ("T55.9",), 821),
    tr(15, "twisted-jump-separation", "proved-exact-finite", "Specialized Fox homology separates the seed on 156 of 455 exact characters.", "declared finite character panel", ("T55.5", "T55.14"), 821),
    tr(16, "Fitting-rank-strata", "proved-exact-finite", "Lower minors retain rank information when maximal minors vanish.", "specialized seed Fox matrices", ("T55.14",), 821),
    tr(17, "determinant-incompleteness", "proved-counterexample", "A zero maximal determinant need not make a presentation matrix zero or determine its module.", "two-column seed matrices", ("T55.16",), 821),
    tr(18, "GL2-residual-separation", "proved-exhaustive-finite", "Noncommuting rational two-by-two images separate the abelian seed collision on 2000 of 2288 valid pairs.", "declared GL2 census", ("T55.5", "T55.8"), 822),
    tr(19, "S3-residual-separation", "proved-exhaustive-finite", "Permutation images separate the seed on 12 of 24 declared pairs.", "declared S3 census", ("T55.5",), 822),
    tr(20, "singular-residual-control", "proved-counterexample-formal", "A nonzero matrix residual can have zero determinant.", "explicit integer two-by-two matrix", ("T55.17", "T55.18"), 822),
    tr(21, "relator-product-transport", "proved-general-formal", "Relator multiplication transports residuals and Fox columns with the left coefficient r.", "associative rings and left Fox calculus", ("T55.7",), 823),
    tr(22, "inverse-conjugation-transport", "proved-general-formal", "Inverse and conjugation moves transport rather than preserve literal residual/Fox coordinates.", "declared invertible words", ("T55.21",), 823),
    tr(23, "generator-equivariance", "proved-general-executable", "Generator permutations act equivariantly by column transport.", "fixed ordered free bases", ("T55.6",), 823),
    tr(24, "presentation-covariance", "promoted-synthesis", "Certified presentation moves preserve represented semantics while transporting witnesses.", "tested move family; not full Tietze theorem", ("T55.21", "T55.22", "T55.23"), 823),
    tr(25, "ETP-cellwise-filling", "proved-general-formal-core", "Multi-attachment filling is the intersection of individual residual zero loci.", "finite relator sections", ("T55.1", "T55.9"), 824),
    tr(26, "ETP-filtration-provenance", "proved-finite", "Attachment orders may differ at intermediate stages while sharing the terminal filling intersection.", "declared finite ETP panel", ("T55.25",), 824),
    tr(27, "aggregate-filling-control", "proved-counterexample-formal", "An aggregate residual product can vanish while individual residuals remain nonzero.", "integer and finite-group controls", ("T55.25",), 824),
    tr(28, "EML-winding-lattice", "proved-analytic-family", "Several based logarithmic branches form an integer winding lattice.", "guarded nonzero EML inputs", ("T55.1",), 825),
    tr(29, "branch-character-projection", "proved-exhaustive-finite", "Based windings project through finite phases to the Smith character kernel.", "4851 declared projections", ("T55.11", "T55.28"), 825),
    tr(30, "branch-forgetting", "proved-counterexample", "Distinct winding vectors can share a finite phase and exponentiation forgets integral log shifts.", "finite phases and complex exponential", ("T55.28", "T55.29"), 825),
    tr(31, "branch-abelian-loss", "proved-counterexample", "The winding-character projection does not recover a commutator word.", "seed presentation", ("T55.13", "T55.29"), 825),
    tr(32, "presentation-resolution-ladder", "promoted-synthesis", "Fox and Laurent matrices form typed intermediate objects between words and cellular boundary.", "based finite presentations", ("T55.4", "T55.6"), 826),
    tr(33, "Laurent-Fox-factorization", "proved-exact-finite", "The abelianized commutator Fox matrix retains Laurent factors erased by augmentation.", "two-generator seed", ("T55.32",), 826),
    tr(34, "Fitting-filtration", "proved-exact-finite", "All relevant minor orders form a stricter presentation lens than one determinant.", "144 declared factor panels", ("T55.16", "T55.33"), 826),
    tr(35, "factorization-upgrade", "promoted-synthesis", "Multi-relator factorization is presentation-module geometry rather than scalar polynomial factorization alone.", "Laurent Fox and Fitting sector", ("T55.12", "T55.34"), 826),
    tr(36, "Fox-product-syzygy", "proved-general-formal", "The relation -D(r)-rD(s)+D(rs)=0 is an exact group-ring higher cell.", "left Fox columns", ("T55.21",), 827),
    tr(37, "syzygy-transport-necessity", "proved-counterexample-formal", "Deleting the coefficient r destroys the product syzygy before augmentation.", "explicit word pair", ("T55.36",), 827),
    tr(38, "associativity-coherence", "proved-exhaustive", "The two nested product derivatives agree and provide the next coherence.", "9261 bounded word triples", ("T55.36",), 827),
    tr(39, "relative-object-dimension", "promoted-synthesis", "Presentation resolution depth supplies relative object-per-dimension cells and coherences.", "product-generated presentation sector", ("T55.36", "T55.38"), 827),
    tr(40, "coefficient-fold-descent", "proved-general-formal", "Generator intertwiners propagate to all words and linear combinations.", "associative representation rings", ("T55.8",), 828),
    tr(41, "residual-Fox-fold-descent", "proved-general-executable", "Coefficient descent transports word residuals and Fox entries.", "declared exact intertwiner", ("T55.40",), 828),
    tr(42, "partial-fold-controls", "proved-counterexample-formal", "A selected residual or d2 fold need not imply generator or full-chain descent.", "explicit bounded folds", ("T55.41",), 828),
    tr(43, "phase-Hessian-Gram", "proved-calculus-family", "At exact abelian characters the Euclidean phase Hessian is 2 A-transpose A.", "declared phase metric", ("T55.10",), 829),
    tr(44, "Cauchy-Binet-metric-factor", "proved-general-formal-core", "Gram volume is the sum of squared maximal relation minors.", "full-column-rank commutative setting", ("T55.34", "T55.43"), 829),
    tr(45, "gap-character-Fox-transport", "proved-general-executable", "Multiplicative total-gap weights preserve Fox cancellation packets while affine weights may fail.", "ranked presentation paths", ("T55.36",), 829),
    tr(46, "metric-gauge-controls", "proved-counterexample", "Gram and Frobenius observers lose orientation, change under nonunitary gauges, and do not turn near-zero into exactness.", "declared Euclidean frames", ("T55.20", "T55.43"), 829),
    tr(47, "cross-lineage-atlas", "promoted-operational", "Nineteen typed adapters and ten collision escalators route eight lineages through the presentation residual.", "operational local atlas", ("T55.24", "T55.35", "T55.39", "T55.46"), 830),
    tr(48, "optional-presentation-fibre", "promoted-definition", "Eleven optional presentation fields compose over the optional Theory 54 fibre.", "finite reflective chart schema", ("T55.47",), 831),
    tr(49, "presentation-production-gates", "proved-bounded", "Twelve productions enforce exactness, provenance, coefficient, descent, and metric prerequisites.", "finite chart implementation", ("T55.48",), 831),
    tr(50, "sieved-reflective-search", "validated-method", "A blinded homological-Fitting sieve raises seven heldout-stable review requests without promotion.", "226 anonymous candidates", ("T55.34", "T55.49"), 832),
    tr(51, "presentation-lens-ablation", "proved-targeted", "Eight optional coordinates jointly separate all ten designed collisions while the inherited base separates none.", "synthetic orthogonality panel", ("T55.48", "T55.50"), 832),
    tr(52, "cleanroom-bridge-reconstruction", "proved-cleanroom", "Seven opaque requests reconstruct as six semantic classes on 24283 fresh panels.", "standard-library independent reconstruction", ("T55.50",), 833),
    tr(53, "proof-coherent-packing", "proved-bounded-formal-shadow", "Two sign-opposite derivations pack only through a verified higher proof cell; all 24 attacks are caught.", "one duplicate pair and charter controls", ("T55.2", "T55.52"), 834),
    tr(54, "presentation-residual-theory", "promoted-synthesis", "Presentation-valued residual transfer forms a loss-aware resolution ladder and reflective proof fibre across the unified complex.", "all scoped Theory 55 results", ("T55.9", "T55.25", "T55.35", "T55.39", "T55.47", "T55.53"), extra=("theory-55.md", "presentation-residual-transfer-atlas.md", LEAN_PATH)),
    tr(55, "full-Tietze-covariance", "open-topology", "Prove functorial witness transport over the full groupoid of based presentations.", "general finite presentations", ("T55.24", "T55.54")),
    tr(56, "Alexander-Fitting-extension", "open-factorization", "Extend the finite Laurent panels to multivariable Alexander modules and higher elementary ideals.", "general presentation modules", ("T55.35",)),
    tr(57, "derived-coefficient-systems", "open-derived", "Construct noncommutative and derived local-system chains with explicit side conventions.", "general coefficient categories", ("T55.9", "T55.41")),
    tr(58, "identities-among-relations", "open-higher-topology", "Continue product syzygies to crossed modules, Peiffer relations, and pi2.", "presentation resolutions beyond first syzygies", ("T55.39",)),
    tr(59, "EML-Fox-sheaf-bridge", "open-analytic", "Compare EML branch sheaves and Fox cellular linearization beyond finite abelian characters.", "multivalued elementary functions", ("T55.28", "T55.32")),
    tr(60, "nonabelian-jump-varieties", "open-representation", "Study higher-dimensional representation varieties and twisted jump loci beyond finite panels.", "general finitely presented groups", ("T55.15", "T55.18")),
    tr(61, "metric-residual-limits", "open-metric", "Classify unitary gauges and controlled limits of matrix residual energies without weakening exactness.", "continuous and large finite representation spaces", ("T55.43", "T55.46")),
    tr(62, "proof-coherent-higher-congruence", "open-reflection", "Generalize one proof cell to critical-pair-aware higher congruence and homological sieves.", "global relation chart", ("T55.53",)),
    tr(63, "external-presentation-corpora", "open-discovery", "Test the presentation fibre on unseen mathematical corpora and computational workloads.", "external data", ("T55.50", "T55.51")),
    tr(64, "categorical-presentation-fibration", "open-category", "Construct an indexed or Grothendieck presentation fibre only after broader descent laws are earned.", "global typed complex", ("T55.48", "T55.55")),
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
    closed = tuple(row for row in RECORDS if not row.status.startswith("open-"))
    opened = tuple(row for row in RECORDS if row.status.startswith("open-"))
    payload = {
        "format_version": 1,
        "theory": "Theory 55",
        "title": "Presentation-valued residual transfer and proof-coherent reflection",
        "records": RECORDS,
        "summary": {"records": len(RECORDS),
                    "closed_or_scoped": len(closed), "open": len(opened)},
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
        str(glibc_root / "lib64/ld-linux-x86-64.so.2"),
        "--library-path",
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
    return {
        "command_tail": command[-3:], "exit_code": result.returncode,
        "stdout": result.stdout, "stderr": result.stderr,
        "version_exit_code": version.returncode,
        "version": version.stdout.strip(),
    }


def archive_body(row):
    return row.get("report", row)


def evidence_payload():
    pins = source_rows()
    archives = tuple(json.loads((root() / f"evidence/{name}.json").read_text())
                     for name in EVIDENCE_NAMES)
    bodies = tuple(archive_body(row) for row in archives)
    theory = (root() / "theory-55.md").read_text()
    atlas = (root() / "presentation-residual-transfer-atlas.md").read_text()
    lean = (root() / LEAN_PATH).read_text()
    theorem_names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", lean,
                                     flags=re.MULTILINE))
    groups = tuple({
        "group": name, "theorems": members,
        "all_present": all(member in theorem_names for member in members),
    } for name, members in THEOREM_GROUPS.items())
    compilation = compile_lean()
    ids = tuple(row.id for row in RECORDS)
    positions = {identifier: index for index, identifier in enumerate(ids)}
    dependencies_ordered = all(
        dependency in positions and positions[dependency] < index
        for index, row in enumerate(RECORDS) for dependency in row.dependencies
    )
    artifacts_exist = all((root() / artifact).exists()
                          for row in RECORDS for artifact in row.artifacts)
    ledger_raw = ledger_bytes()
    ledger_committed = ((root() / LEDGER_PATH).exists()
                        and (root() / LEDGER_PATH).read_bytes() == ledger_raw)
    inherited_checks = sum(body["check_count"] for body in bodies)
    inherited_passed = sum(body["passed"] for body in bodies)
    checks = {
        "sixty_four_source_pins_exact": len(pins) == 64 and all(row["exact"] for row in pins),
        "eighteen_evidence_archives": len(archives) == 18,
        "all_archives_pass": all(body["failures"] == 0 for body in bodies),
        "two_hundred_thirty_eight_inherited_checks": inherited_checks == 238,
        "all_inherited_checks_pass": inherited_passed == 238,
        "eighteen_work_titles": all((root() / f"work-{number}.md").read_text().startswith(f"# Work {number}") for number in range(817, 835)),
        "sixty_four_ledger_records": len(RECORDS) == 64,
        "record_ids_sequential": ids == tuple(f"T55.{number}" for number in range(1, 65)),
        "dependencies_resolve_backward": dependencies_ordered,
        "all_declared_artifacts_exist": artifacts_exist,
        "fifty_four_closed_or_scoped": sum(not row.status.startswith("open-") for row in RECORDS) == 54,
        "ten_open_reopenings": sum(row.status.startswith("open-") for row in RECORDS) == 10,
        "every_record_scoped": all(row.scope for row in RECORDS),
        "ledger_bytes_match": ledger_committed,
        "ledger_sha_frozen": hashlib.sha256(ledger_raw).hexdigest() == EXPECTED_LEDGER_SHA256,
        "theory_has_nineteen_numbered_equations": all(f"55.{number}" in theory for number in range(1, 20)),
        "theory_states_freeze_rule": "Freeze evidence, not ontology" in theory,
        "theory_has_explicit_frontier": "## 13. Explicit frontier" in theory,
        "theory_names_cellwise_residual": "cell-indexed representation residual" in theory,
        "atlas_has_nine_lineage_adapters": all(name in atlas for name in ("### Poly complex", "### ETP", "### EML", "### Work2 topology", "### Factorization", "### Object-per-dimension", "### Fold and dynamics", "### Metrics", "### Reflection")),
        "atlas_has_eleven_collision_escalators": atlas.count("| same ") + atlas.count("| empty ") + atlas.count("| equal ") + atlas.count("| zero ") + atlas.count("| small ") >= 11,
        "typed_complex_updated": "Theory 55 presentation-valued residual transfer" in (root() / "typed-complex.md").read_text(),
        "theory_one_updated": "Current unified continuation: Theory 55" in (root() / "theory-1.md").read_text(),
        "Lean_4_33_detected": compilation["version_exit_code"] == 0 and "version 4.33.0" in compilation["version"],
        "Lean_compiles_with_warnings_as_errors": compilation["exit_code"] == 0,
        "Lean_output_empty": compilation["stdout"] == compilation["stderr"] == "",
        "thirty_seven_named_Lean_theorems": theorem_names == EXPECTED_THEOREMS,
        "eight_formal_groups": len(groups) == 8 and all(row["all_present"] for row in groups),
        "Lean_has_no_proof_escape": all(not re.search(pattern, lean, flags=re.MULTILINE) for pattern in (r"\bsorry\b", r"^\s*axiom\b", r"\badmit\b")),
        "search_remains_nonpromoting": len(bodies[15]["review_queue"]) == 7 and all(not row["promoted"] and row["review_required"] for row in bodies[15]["review_queue"]),
        "cleanroom_reconstructs_six_classes": len(bodies[16]["semantic_classes"]) == 6 and sum(bodies[16]["fresh_panels"].values()) == 24283,
        "review_catches_twenty_four_attacks": len(bodies[17]["attacks"]) == 24 and all(row["caught"] for row in bodies[17]["attacks"]),
        "proof_cell_verified_before_packing": len(bodies[17]["proof_cells"]) == 1 and bodies[17]["proof_cells"][0]["verified"] is True and len(bodies[17]["proof_coherent_packed_items"]) == 6,
        "historical_work_replays_zero": all(body.get("historical_work_replays", 0) == 0 for body in bodies),
    }
    payload = {
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "ledger": {"path": LEDGER_PATH,
                   "sha256": hashlib.sha256(ledger_raw).hexdigest(),
                   "records": len(RECORDS)},
        "inherited": {"archives": len(archives), "checks": inherited_checks,
                      "historical_work_replays": 0},
        "Lean_compilation": compilation,
        "Lean_theorems": theorem_names,
        "Lean_groups": groups,
        "publication": {
            "theory": "theory-55.md",
            "atlas": "presentation-residual-transfer-atlas.md",
            "formal_spine": LEAN_PATH,
        },
        "status_counts": {status: sum(row.status == status for row in RECORDS)
                          for status in sorted({row.status for row in RECORDS})},
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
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
    ledger_path: str
    ledger_sha256: str
    source_pins: int
    archives: int
    inherited_checks: int
    records: int
    closed_or_scoped: int
    open_records: int
    Lean_theorems: int
    Lean_groups: int
    compile_exit_code: int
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
        (root() / ARCHIVE_PATH).exists()
        and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal(Report(
        IDENTIFIER, ARCHIVE_PATH, hashlib.sha256(raw).hexdigest(), LEDGER_PATH,
        payload["ledger"]["sha256"], len(payload["source_pins"]),
        payload["inherited"]["archives"], payload["inherited"]["checks"],
        payload["ledger"]["records"],
        sum(not row.status.startswith("open-") for row in RECORDS),
        sum(row.status.startswith("open-") for row in RECORDS),
        len(payload["Lean_theorems"]), len(payload["Lean_groups"]),
        payload["Lean_compilation"]["exit_code"], payload["check_count"],
        payload["passed"] - int(not committed),
        payload["failures"] + int(not committed), 0,
        "Theory55-promotes-presentation-valued-Fox-residual-transfer-as-a-proof-coherent-loss-aware-resolution-ladder-across-the-unified-typed-complex",
        "",
    ))


def write_publication():
    (root() / LEDGER_PATH).write_bytes(ledger_bytes())
    (root() / ARCHIVE_PATH).write_bytes(evidence_bytes())


def self_check(freeze_digest=True, check_committed=True):
    report = build_report(check_committed)
    checks = (
        report.failures == 0,
        (report.source_pins, report.archives,
         report.inherited_checks) == (64, 18, 238),
        (report.records, report.closed_or_scoped,
         report.open_records) == (64, 54, 10),
        (report.Lean_theorems, report.Lean_groups,
         report.compile_exit_code) == (37, 8, 0),
        report.checks == report.passed,
        report.historical_work_replays == 0,
        report.digest == digest(replace(report, digest="")),
        not freeze_digest or report.archive_sha256 == EXPECTED_ARCHIVE_SHA256,
        not freeze_digest or report.ledger_sha256 == EXPECTED_LEDGER_SHA256,
        not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST,
    )
    if not all(checks):
        raise AssertionError(("Work 835 presentation residual theorem", checks, report))
    return report


if __name__ == "__main__":
    print(json.dumps(canonical(build_report(False)), indent=2))
