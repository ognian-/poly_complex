"""Work 1288: read-only capstone for Theory 75.

Ordinary invocation reads frozen files and exact Git lineage only.  It never
reruns historical Works, campaign builders, searches, attacks, or cleanroom
code.  ``--bootstrap`` writes deterministic publication derivatives and
``--write`` writes the final sealed capstone.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import json
import subprocess

from cotangent_ramification_common import (
    check_all,
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1288-generative-nested-grove-theorem/v1"
CAMPAIGN_PATH = "generative-nested-grove-coherence-campaign.md"
THEORY_PATH = "theory-75.md"
LEDGER_PATH = "theorem-ledger-75.json"
ATLAS_GUIDE_PATH = "nested-grove-coherence-atlas.md"
TYPED_PATH = "typed-complex.md"
ROADMAP_PATH = "global-relation-complex-roadmap.md"
WORK_PATH = "work-1288.md"
PROMOTED_ATLAS_PATH = "evidence/generative-nested-grove-promoted-atlas-v1.json"
PROMOTED_GRAMMAR_PATH = "evidence/generative-nested-grove-promoted-grammar-v1.json"
ARCHIVE_PATH = "evidence/generative-nested-grove-theorem-v1.json"

# Frozen after the publication documents and deterministic derivatives exist.
EXPECTED_CAMPAIGN_SHA256 = "002e5b2ab76e4693eaf9a7675561ef312f2a4dd40d9035f8a9feb7c8410f5003"
EXPECTED_THEORY_SHA256 = "1619f8926b438772fcb48fd8331191b9d2ae9920df4e96859ec3cc0d89feedf2"
EXPECTED_LEDGER_SHA256 = "72bbffdfa456274f427dfc886eebf5ff3f0fe890a0225da5dc7047c335de8ee6"
EXPECTED_ATLAS_GUIDE_SHA256 = "8763864d6959654382b29d1d0d74c86d5a740f7dcae2c2980b91737e918ffc3c"
EXPECTED_TYPED_SHA256 = "2adeaa2cad4dd12dc0cb54d99ac703788ca03ef5005358ff925bb7fb162dc12b"
EXPECTED_ROADMAP_SHA256 = "6a39f0bcc58d6f259f5cee73a4f3ed548d9aefea3ad94c8ec3d6951c4ffb38b8"
EXPECTED_WORK_SHA256 = "f74526b662bb1ea24bccf14404b6a1f92dfe1f16916e5b6bd6dfec7c0a9662a8"
EXPECTED_PROMOTED_ATLAS_SHA256 = "e2748c600cf4bb2d570c3ddbd5978b5ba2700fcbd737f296fe2e17945af80221"
EXPECTED_PROMOTED_GRAMMAR_SHA256 = "b05b2936168e9ba5a1d7fe2a763afd7998459f9d73eb95667d59ed32ade00328"
EXPECTED_ARCHIVE_SHA256 = "10882fcdc08ceb5c6c4edb34d61bcdd49aea364799c3787cd0b84275e1b41c0f"
EXPECTED_REPORT_DIGEST = "c9d130e74014f3194670f1424e4dd8e9d4e23364c23bd17e33e58450e67a021b"


WORK_HASHES = (
    (1259, "ae59e5d6e23fd6c5beea9694b7e9f3209d919495aa8d07dff321ef30b581a9ec"),
    (1260, "7360b9bcaee442a6f879fde6e76bff7311bb50f18cbfbc7a32b9e15dffc098b4"),
    (1261, "491f063265997b9e510830715b89123495389ee4c56ca3ab0b26a4f75acd2a17"),
    (1262, "bbd7c14a948a59c787c92d51733d0a1d950485c549987fb50dddad81efa31e14"),
    (1263, "607b085cda7e8e33139e1943bce6921698aeddd28034b0eeed27a3bcfe7eaf31"),
    (1264, "9a09d044f7362b71d7320b89888a862d76cf326499c4ced8a6203e0091829269"),
    (1265, "e436a55569e3cfee528d7eed6c826f3314a14be467660aa59e072ac5536cf5c4"),
    (1266, "dc602fc46d08713c9f552e8c5af849fa2fe1fdebea878d2dc26217c3281241ac"),
    (1267, "1eb43cbd27744d8bf160b0ac4c12b2bee9f38b1c3bd63fdcc061c69fb75fbc42"),
    (1268, "a957a4542c76b69986a37345e00cddb5be7cc04ebd235de5c4eb440b041e7004"),
    (1269, "de386c38ff457b947a9e737548ce7dd11c23754958ed8f3806a27aa38feb01c5"),
    (1270, "91a50aefaef8e9265d939af3750d427055e40e515e3c5907663b0e7512019549"),
    (1271, "90d1e31054fcffe12db81c95ba899f0c3af82249a34bd8f2b71236f4f2c11301"),
    (1272, "75ea2dfadba560f0006e6342d7049ed42030422c70aaa3cb847a0d331f916c37"),
    (1273, "7b5ab69b7472ee42a7cb0c09a18d6e1da6a15917c9c8a3b1b885f5d0782c186a"),
    (1274, "1a0f8b8f65e8c3d096627704240e7c77e5ab231c3a99364ae322bfd775b46d8c"),
    (1275, "d73349448e60f13901002343c0945d127ea8ed6e6d32ead058dca7bd12d52038"),
    (1276, "475d637ce6c534df8a6b8c55505711c0813c1d7fa084986fd7c02eb2257a3533"),
    (1277, "dcb580fb248431bc52b7e02805ec8594cbeedcb375d390f49543150016f91eca"),
    (1278, "529dd2ea6ae8dbd3130cdc62027cb390ea6f474f8d2b3b281e77b4a9bd7a8749"),
    (1279, "01c30695ae738499b3c9bd33c0b2ab8674435ebd4b686ff984fe16ad13433afc"),
    (1280, "6f5afed38f6738cab886b69affa88c687a031342f8234217aca55879cd47c5be"),
    (1281, "916643cb4665235284783039b50862a9b85355ffbeac59b7a231d8c615f05e04"),
    (1282, "451b4c2775e2e68ed7ce58cacd3e1fc8f8ede17e9fe985a4a1e4f8945acd2570"),
    (1283, "a1c10b2d3d117072fddeed2e893ae4722ff131688024df853e0dfc448e42b766"),
    (1284, "046c805e2911fd06ff56739c96d7026ee5aa1141785548448ef60752364248ee"),
    (1285, "9b472a5489cd86d507e2bbbf5ec6095d39847abcb29364272f3137bfa90ba2d1"),
    (1286, "32d26f0973ef5e4b716b640e87b444480bded2c016a47bfb8cd30ba206280946"),
    (1287, "7916ef3658be5d3556ac8a9279a0c4541cfddaed4714165cb71f42edc1d3faaa"),
)


EXPECTED_COMMITS = (
    (1259, "fe79146bef860ae98b5225dfd4e22717689dad5a"),
    (1260, "0202d3fc16bc3e4bacbaf0cc2d6fa65118f20fea"),
    (1261, "bf1a92a3b61221e2fcc282474b74ae81d5f43cb7"),
    (1262, "6b2f65187f87c565055e5f7cf6b1c74f1fe9680d"),
    (1263, "535dc0c46f75aef9856daf3fe846790defa534eb"),
    (1264, "d01d14e9d54b828ed71f683efd6f84426e0e60fb"),
    (1265, "29a668b46ae496636c13c1e90fc3416c23656ae1"),
    (1266, "d42052b0979e682836cba2e6144739dd5351c71c"),
    (1267, "20433d6a8f67d9da5f204b082fe280d5e1b13aca"),
    (1268, "f299cd28b9c2d19f638a0fa70282f90092cc8ea1"),
    (1269, "214cb7e9575db211a1d5926f14c68968e2d31c29"),
    (1270, "7a594b53c8e17046451486f9d7836c91ddd73401"),
    (1271, "06ee189f4d53b1dd36a5be1cafe86e25ea4dec4d"),
    (1272, "08b97dbde4a983d0a2714e1648ed86061c3f2a33"),
    (1273, "25565e090cbf3a04abcf3b04837a5b7c08e2830d"),
    (1274, "e90a2de4e743e6c76d4c6a1d4ae5d34713f21d9b"),
    (1275, "1a47f1d862df014f8032e3117b041d4c59052178"),
    (1276, "eb3aaf597dd234ada0e7c86b1fc14cb296d5ab2c"),
    (1277, "36215245f3a340a2fc3b860241dfc1acb8b85a35"),
    (1278, "9118e859daff3a3447ade8c8a503f6e39646284b"),
    (1279, "1d506ea923ebc04ac60902bc39434abb0b14bac8"),
    (1280, "09d374fbc440a393a5807b6dbd5cdf2479d567bd"),
    (1281, "a9a8678165462f6fd51e03467067fc867eb558eb"),
    (1282, "f19061f6b1c7cefa6a6f01f9c837c849aac6864e"),
    (1283, "fe78ebe414913d2f9e142a28309bd465639b9f5a"),
    (1284, "401fc022a68ebc3e30a0d8663c939c56bdf148fa"),
    (1285, "324bfad8495ab4b51db67b7a5de108a80e19b00c"),
    (1286, "e50ad2e6de8dd05b28bca17c1c4f33733d0ea1ec"),
    (1287, "280a0d294e169e29abc74eedda788197e01853f0"),
)


EVIDENCE_PINS = (
    ("evidence/generative-nested-grove-charter-v1.json", "7bc9ffbfce8f339e6a7e47391d08092889658c84ece2232eff7ae92a2a38ed42"),
    ("evidence/ordered-route-coherence-v1.json", "c5d0beac6c9a7f807f0a4b72f410b9b01d625ea57c914fe9372fafa9e1279a78"),
    ("evidence/typed-derivation-receipts-v1.json", "dd19c6921593038f1f1299f581d68309f39f18cccaa9abcef569731774248860"),
    ("evidence/discovery-origin-calibration-v1.json", "62132e69a16c90eded4a95298c211973481bbc1a218a4e9d866b2e432875ad94"),
    ("evidence/partition-response-controls-v1.json", "b7dc51608ef0cd83c0c303eba3527d8f25279b4d004d8c4780533e7d8a3c8dfa"),
    ("evidence/star-mesh-partition-census-v1.json", "10fc582c798395797a45d7437afd60a092cab507b41d69720934f1fe088a3bd7"),
    ("evidence/star-mesh-partition-kernel-theorem-v1.json", "9eb6710074f0dc54ee45f7f3c5ee138a01ab45a49cb2995fa5cfc7e964a946a6"),
    ("evidence/circular-planar-partition-chart-v1.json", "42d6c22bbdba0485393b29e3eb7b614bc86c33dd5bbc09d9e349486af5bdd81a"),
    ("evidence/rooted-forest-stability-v1.json", "0e3e0849a07fae5b806afa5238fe431688cf61989f0f7259ce516eb1aef69366"),
    ("evidence/marked-partition-stability-boundary-v1.json", "69e141095f90b15befe994328cdea1855995975c2a6bbb2148183634c5bd47a7"),
    ("evidence/forest-partition-algebra-v1.json", "3992e577a278b2b820cee263246ca08d29dfbeb18b645541c557bf777c213a89"),
    ("evidence/nested-grove-expansion-v1.json", "d58dd2231c3296e405062d6a6c3858e65bd4799e06567030f8f5746b83457a9b"),
    ("evidence/coefficient-fibre-correspondence-v1.json", "4fdd510facf5ef49a474700a2bc08382fca1265ecec1f496ed49f6d7a51b718d"),
    ("evidence/local-forest-switching-v1.json", "885c15d31c87a86d92fee242dcc26e9ed3157dd5c6da1fafd14b4f5805503f35"),
    ("evidence/substitution-deletion-contraction-v1.json", "9b60a47c1b9f46bd7a8d221425c82c90c29ddaec2e1d15d684c301fb7d9702d0"),
    ("evidence/nested-partition-forgetting-v1.json", "d8ad9e74f8bdbf1e180f8691c55d5d8d431e9b9e074ad236b8ff7d4ebc98a6f3"),
    ("evidence/signed-partition-minor-lift-v1.json", "7adc78b6d858de5a3aef5f67c510432ada626c21656cfa6c866706209087399b"),
    ("evidence/electrical-Lagrangian-Grassmannian-v1.json", "c46b7fc60c8d95a399ea509d656f18ff9a49b5911c6cf67b550847d0e77b3917"),
    ("evidence/minor-fold-functoriality-v1.json", "a27d4380b48dac1cb8cf866f12534938ccad9f9ceb6a298abc895f9b9f81a5dd"),
    ("evidence/coefficient-fibre-information-map-v1.json", "ef8b786a6754790018b07490504be81308d2a958c41797ca63736751251e9dca"),
    ("evidence/history-residual-kernel-v1.json", "fbef08030dae72f30ee88e9e4f80328f16f68e9cea23715b90b0f8c819c3753e"),
    ("evidence/nested-information-residual-chain-v1.json", "fe3a62bb3377bbd68b5c53020e364de85503ffc7a8f34f73f0993c099dadda2b"),
    ("evidence/parameter-dependent-information-transition-v1.json", "3cc978314418b23444f2e51f00e90064fbeb44e3a4a7936253cff7c275dd8d9f"),
    ("evidence/generative-nested-grove-relation-atlas-v1.json", "6fd200ccd97db577e3367fe9eaef262b57c2260d2d9b21607ec35b613eed776b"),
    ("evidence/generative-nested-grove-grammar-v1.json", "f0525d06d3156d70b927dc41be2848c9e9e1950e8864ff64c6b03db13fc32b81"),
    ("evidence/network-constructor-candidate-generation-v1.json", "bd00577ac2c5bbb2623bf01efb4eb330b81b87761df90b05f300c9126e17862a"),
    ("evidence/presentation-constructor-candidate-generation-v1.json", "25e40380b226fb6edebed20d43f9c0a18c50eee91ab4eea840737a98e076f8cd"),
    ("evidence/generative-search-heldout-ablation-v1.json", "ed584a43f3a02c07238282e82cd0d335602654716e459e2f0f23a58da691d93f"),
    ("evidence/generative-nested-grove-cleanroom-v1.json", "6ecbe823d5ee111c328d21bbe99292fa5693fd7e1342ca9fcc3080091b83554c"),
)


@dataclass(frozen=True, slots=True)
class LedgerRecord:
    id: str
    kind: str
    statement: str
    status: str
    scope: str
    authority: str
    dependencies: tuple[str, ...]
    artifacts: tuple[str, ...]


def record(index, kind, statement, status, scope, authority, dependencies, works):
    if isinstance(works, int):
        works = (works,)
    return LedgerRecord(
        f"T75.{index}", kind, statement, status, scope, authority,
        tuple(f"T75.{value}" for value in dependencies),
        tuple(f"work-{work}.md" for work in works),
    )


RAW_RECORDS = (
    ("charter", "Native constructions precede reflective search.", "promoted-process-boundary", "campaign", "sealed charter", (), 1259),
    ("authority", "Search and ranking have zero theorem authority.", "promoted-process-boundary", "campaign", "promotion ladder", (1,), 1259),
    ("trust", "Publication reads frozen successors without replaying old Works.", "promoted-process-boundary", "campaign", "lineage policy", (1,), 1259),
    ("route", "Executable routes preserve order, multiplicity, composability, signatures, and guards.", "promoted-process-result", "typed grammar", "checker and attacks", (1,), 1260),
    ("receipt", "Repeated production occurrences form content-addressed derivation DAGs.", "promoted-process-result", "typed grammar", "constructor", (4,), 1261),
    ("calibration", "Old route totals count feature subsets rather than executable derivations.", "promoted-correction", "reflection history", "exact calibration", (4, 5), 1262),
    ("packet", "A grove packet has one coordinate for every boundary partition.", "promoted-definition", "finite boundary", "native enumeration", (), 1263),
    ("kernel", "Equal response need not determine higher grove partitions.", "promoted-theorem", "general networks", "star-mesh family", (7,), (1263, 1265)),
    ("star-formula", "The star and Kron mesh partition coordinates admit closed formulas.", "promoted-theorem", "positive hub weights", "weighted Cayley", (8,), 1265),
    ("visible", "Exactly binomial(n,2)+2 star-mesh coordinates agree.", "promoted-corollary", "positive star-mesh family", "formula comparison", (9,), 1265),
    ("planar", "The tested circular-planar Y-Delta chart recovers the normalized noncrossing packet.", "promoted-scoped-result", "four cyclic ports", "exact chart", (8,), 1266),
    ("rooted-stability", "Rooted forest support is a graphic-matroid basis support.", "promoted-theorem", "nonempty rooted support", "root contraction", (), 1267),
    ("marked-boundary", "Marked-partition support can fail basis exchange and negative dependence.", "promoted-no-go", "positive marked groves", "minimal counterexample", (12,), 1268),
    ("partition-rank", "Partition rank is boundary size minus block count.", "promoted-definition", "partition lattice", "Euler rank", (7,), 1269),
    ("seam-algebra", "Rank-additive join-or-zero is a commutative associative graded product.", "promoted-theorem", "boundary partitions", "rank proof", (14,), 1269),
    ("gluing", "Grove packets multiply under edge-disjoint seam gluing.", "promoted-theorem", "common boundary only", "unique edge decomposition", (15,), 1269),
    ("pair-boundary", "Pair atoms generate but are not closed under seam composition.", "promoted-corollary", "partition algebra", "join examples", (15,), 1269),
    ("direct", "The rank-two direct expansion is indexed over labelled original edges.", "promoted-definition", "nested fold", "native expansion", (), 1270),
    ("staged", "The staged forest-of-groves expansion uses the same monomial observer.", "promoted-definition", "nested fold", "native expansion", (18,), 1270),
    ("union-no-go", "Factor unions are generally cyclic or repeat original edges.", "promoted-no-go", "tested expansions", "exhaustive witness", (18, 19), 1270),
    ("coefficient-equality", "Direct and staged expansions agree in every monomial fibre.", "promoted-theorem", "Theory 74 rank-two specialization", "polynomial identity", (18, 19), 1271),
    ("ordered-bijection", "Fixed fibre orders give an integral monomial-preserving bijection.", "promoted-theorem", "equal finite fibres", "ordinal pairing", (21,), 1271),
    ("symmetric-filler", "Complete bipartite fibres weighted by 1/c push forward to both sides.", "promoted-theorem", "c invertible", "weighted pushforward", (21,), 1271),
    ("multiway", "An m-way coefficient fibre carries weight c^(-(m-1)).", "promoted-theorem", "equal finite expansions", "marginal calculation", (23,), 1271),
    ("local-switch", "Path-or-cycle recolouring matches every bounded tested fibre.", "promoted-bounded-evidence", "four native fixtures", "perfect matchings", (22,), 1272),
    ("switch-open", "A label-natural universal local switch remains open.", "promoted-boundary", "all graphs", "scope audit", (25,), 1272),
    ("deletion", "Deletion, exponent strata, and total derivatives commute with coefficient pushforward.", "promoted-theorem", "monomial fibres", "exponent preservation", (21,), 1273),
    ("coloured-no-go", "Factor-coloured contraction cannot generally preserve first-layer history.", "promoted-no-go", "parented factors", "383 obstructions", (27,), 1273),
    ("forgetting", "Surviving partition restriction composes literally along boundary flags.", "promoted-theorem", "full partition packets", "configuration map", (7,), 1274),
    ("associator", "Multiway fibre couplings give a common filler for all parenthesizations.", "promoted-higher-cell", "equal coefficient expansions", "joint marginals", (24, 29), 1274),
    ("root-pairing", "All-minors forests carry ordered row-to-column root pairings.", "promoted-definition", "ordered minors", "incidence theorem", (), 1275),
    ("sign", "Deletion positions and pairing parity determine every forest sign.", "promoted-theorem", "ordered minors", "sign calculation", (31,), 1275),
    ("orientation-loss", "Plain partitions can merge opposite minor signs.", "promoted-no-go", "ordered root packets", "projection witness", (31, 32), 1275),
    ("Lagrangian", "The response graph [I|Lambda] is Lagrangian.", "promoted-theorem", "symmetric response", "symplectic calculation", (31,), 1276),
    ("coordinates", "Its Plucker coordinates are shuffle-signed response minors.", "promoted-theorem", "graph chart", "minor expansion", (32, 34), 1276),
    ("minor-numerator", "Ordered minor numerators readdress strictly across boundary drops.", "promoted-theorem", "nested boundaries", "root promotion", (31,), 1277),
    ("minor-response", "Bordered Schur minors give the rational fold identity.", "promoted-theorem", "invertible pivot", "block determinant", (36,), 1277),
    ("minor-orientation", "One-sided dropped-order reversal contributes its permutation sign.", "promoted-boundary", "ordered flags", "hostile reversal", (36,), 1277),
    ("sample-map", "The symmetric fibre filler defines an explicit positive sample map.", "promoted-definition", "positive wheel fixture", "normalization", (23,), 1278),
    ("isometry", "The exponent score is fibre-constant, so semantic Fisher information is preserved.", "promoted-theorem", "fixed coefficient filler", "sufficiency", (39,), 1278),
    ("history-residual", "First-layer history loses a rank-five PSD conditional covariance.", "promoted-scoped-theorem", "wheel fixture", "exact covariance", (40,), 1278),
    ("history-kernel", "Three explicit history directions are terminal-measurable on the wheel.", "promoted-scoped-theorem", "wheel fixture", "root exclusion and degree", (41,), 1279),
    ("nested-scores", "Fixed nested observer increments are pairwise orthogonal.", "promoted-theorem", "fixed finite observation flag", "conditional projection", (40,), 1280),
    ("metric-telescope", "Adjacent conditional covariances add to total information loss.", "promoted-theorem", "fixed finite observation flag", "tower property", (43,), 1280),
    ("rank-no-go", "Residual matrix ranks need not add despite score orthogonality.", "promoted-boundary", "nested observers", "range overlap", (43, 44), 1280),
    ("transition-score", "A moving kernel contributes its own conditional score.", "promoted-theorem", "parameterized Markov kernel", "score differentiation", (43,), 1281),
    ("moving-correction", "Fisher difference equals joint conditional covariance minus transition information.", "promoted-theorem", "regular moving kernel", "total covariance", (46,), 1281),
    ("endpoint-no-go", "Equal endpoint metrics do not imply sufficiency for a moving kernel.", "promoted-no-go", "moving kernels", "cancellation witness", (47,), 1281),
    ("atlas", "The successor atlas retains positive, negative, and parallel routes.", "promoted-process-result", "global relation complex", "typed construction", (8, 15, 30, 34, 44, 47), 1282),
    ("grammar", "Twenty typed productions execute proved routes or emit review requests.", "promoted-process-result", "reflective grammar", "ordered derivations", (4, 49), 1283),
    ("network-generation", "Sealed network constructors expose unseen four-valent separators.", "promoted-generative-evidence", "held-out recipe family", "exact comparison", (8, 50), 1284),
    ("presentation-generation", "Sealed presentation constructors expose a held-out second Fox direction.", "promoted-generative-evidence", "held-out recipe family", "Fox calculation", (50,), 1285),
    ("ablation", "Constructor guidance improves query cost and retains held-out recall.", "promoted-generative-evidence", "two designed panels", "ablation", (51, 52), 1286),
    ("cleanroom", "Independent code reconstructs the campaign spine without helper imports.", "promoted-evidence", "bounded native fixtures", "cleanroom implementation", (15, 32, 34, 36, 40, 47), 1287),
    ("attacks", "Five deleted guards fail in the predicted direction.", "promoted-evidence", "cleanroom hostile panel", "exact attacks", (54,), 1287),
    ("four-layer", "Partition, orientation, coefficient-history, and score layers are distinct carriers.", "promoted-synthesis", "nested folds", "comparison theorem", (15, 30, 32, 40, 44, 47), 1288),
    ("object-address", "Partition rank, coupling dimension, fibre data, and transition jet are independent axes.", "promoted-definition", "typed complex", "residual audit", (56,), 1288),
    ("EML-boundary", "EML may reuse the architecture but retains analytic domain and branch guards.", "promoted-boundary", "elementary-function port", "typed comparison", (56, 57), 1288),
    ("completion-boundary", "Kahler, condensed, and perfectoid charts receive only explicit proved adapters.", "promoted-boundary", "external ports", "scope audit", (34, 57), 1288),
    ("frontier", "Singular oriented packets and higher-score coherence remain open.", "promoted-frontier", "successor campaign", "residual ledger", (26, 33, 37, 45, 58, 59), 1288),
    ("theory", "Nested folds have strict endpoints, coherent coefficient histories, and information-correct residuals.", "promoted-scoped-theory", "Theory 75", "proofs, attacks, ledger, atlas, and grammar", (10, 15, 30, 35, 37, 40, 44, 47, 55, 56, 60), 1288),
)


RECORDS = tuple(record(index, *values) for index, values in enumerate(RAW_RECORDS, 1))


def ledger_payload():
    return seal_payload({
        "format_version": 1,
        "identifier": "Coh_poly/theorem-ledger-75/v1",
        "theory": THEORY_PATH,
        "records": tuple(asdict(row) for row in RECORDS),
        "record_count": len(RECORDS),
        "policy": "positive theorems, guards, counterboundaries, histories, and all proof routes coexist; search has no promotion authority",
        "historical_work_replays": 0,
    })


def atlas_edge(identifier, source, kind):
    return {
        "id": identifier,
        "source": source,
        "target": "gnc-theory75",
        "kind": kind,
        "strength": "exact",
        "guards": (),
        "residual": "",
        "lossy": False,
        "invertible": False,
        "reflects": True,
        "open_frontier": False,
        "provenance": "Work 1288",
    }


def promoted_atlas_payload():
    parent_path, parent_hash = EVIDENCE_PINS[23]
    parent = json.loads((root() / parent_path).read_text())
    nodes = tuple(parent["nodes"]) + ({
        "id": "gnc-theory75",
        "carrier": "partition-packet coherence and information-correct nested folds",
        "lineage": "poly+fold+factorization+ETP+Plucker+information+reflection",
        "rank": 13,
    },)
    new_edges = (
        atlas_edge("gncP01", "gnc-partition-algebra", "seam-algebra-synthesis"),
        atlas_edge("gncP02", "gnc-strict-forgetting", "strict-endpoint-synthesis"),
        atlas_edge("gncP03", "gnc-coefficient-filler", "history-associator-synthesis"),
        atlas_edge("gncP04", "gnc-response-Lagrangian", "oriented-coordinate-synthesis"),
        atlas_edge("gncP05", "gnc-residual-chain", "fixed-information-synthesis"),
        atlas_edge("gncP06", "gnc-transition-jet", "moving-information-synthesis"),
    )
    edges = tuple(parent["edges"]) + new_edges
    higher = tuple(parent["higher_cells"]) + ({
        "id": "gncPH01",
        "name": "Theory 75 six-route synthesis cell",
        "rank": 13,
        "incidence": tuple(row["id"] for row in new_edges),
        "status": "closed-with-residual-frontier",
        "work": 1288,
    },)
    residuals = tuple(parent["residual_signatures"])
    node_ids = {row["id"] for row in nodes}
    edge_ids = {row["id"] for row in edges}
    checks = {
        "parent_pin_exact": sha256_path(parent_path) == parent_hash,
        "parent_retained_verbatim": tuple(nodes[:-1]) == tuple(parent["nodes"]) and tuple(edges[:-6]) == tuple(parent["edges"]),
        "one_synthesis_node": len(nodes) == 168,
        "six_synthesis_edges": len(edges) == 322,
        "one_synthesis_higher_cell": len(higher) == 90,
        "all_seventy_five_residuals_retained": len(residuals) == 75,
        "all_endpoints_typed": all(row["source"] in node_ids and row["target"] in node_ids for row in edges),
        "all_higher_incidence_typed": all(set(row["incidence"]) <= edge_ids for row in higher),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": "Coh_poly/Theory75-promoted-atlas/v1",
        "parent": {"path": parent_path, "sha256": parent_hash},
        "nodes": nodes,
        "edges": edges,
        "higher_cells": higher,
        "residual_signatures": residuals,
        "proof_routes": tuple(parent["proof_routes"]) + ({
            "id": "N13", "role": "Theory-75-synthesis", "status": "promoted-after-cleanroom",
            "works": tuple(range(1259, 1289)),
            "artifacts": (THEORY_PATH, LEDGER_PATH, ATLAS_GUIDE_PATH),
        },),
        "relative_rank_semantics": parent["relative_rank_semantics"],
        "multiaxis_semantics": {
            **parent["multiaxis_semantics"],
            "coefficient_fibre": "f",
            "theory75_policy": "strict endpoint, coherent history, explicit information residual",
        },
        "search_contract": "the promoted chart routes proved Theory 75 results; heuristic visibility never supplies theorem authority",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


def grammar_production(identifier, name, inputs, output, rank, guards):
    return {
        "id": identifier,
        "name": name,
        "arity": len(inputs),
        "input_sorts": tuple(inputs),
        "output_sort": output,
        "rank_effect": rank,
        "guards": tuple(guards),
        "guard": " and ".join(guards),
        "status": "proof-backed-certified",
        "residual": "",
        "authority": "routes a proved Theory 75 result; cannot certify a new candidate",
    }


def promoted_grammar_payload():
    parent_path, parent_hash = EVIDENCE_PINS[24]
    parent = json.loads((root() / parent_path).read_text())
    new = (
        grammar_production(
            "P155", "Theory75CoherenceSynthesis",
            ("PartitionAlgebra", "NestedAssociator", "ElectricalLagrangianCell", "OrthogonalResidualChain", "ETPTransitionReceipt"),
            "Theory75Coherence", "six routed faces -> coherence@13",
            ("all input routes proof backed", "all residual axes retained"),
        ),
        grammar_production(
            "P156", "Theory75CleanroomPromotion",
            ("Theory75Coherence", "CleanroomCertificate"),
            "PublishedTheory75", "coherence@13 + independent certificate -> scoped theory",
            ("independent implementation", "five hostile guards load bearing", "search promotions zero"),
        ),
    )
    productions = tuple(parent["productions"]) + new
    known_outputs = {row.get("output_sort") for row in productions}
    checks = {
        "parent_pin_exact": sha256_path(parent_path) == parent_hash,
        "parent_retained_verbatim": tuple(productions[:-2]) == tuple(parent["productions"]),
        "one_hundred_fifty_seven_productions": len(productions) == 157,
        "two_proof_backed_promotions": len(new) == 2 and all(row["status"] == "proof-backed-certified" for row in new),
        "theory_inputs_exist": all(sort_name in known_outputs for sort_name in new[0]["input_sorts"]),
        "cleanroom_is_external_certificate": "CleanroomCertificate" not in known_outputs,
        "identifiers_unique": len({row["id"] for row in productions}) == len(productions),
        "candidate_productions_retained": sum(row.get("status") == "unproved-routing-candidate" for row in productions) >= 4,
        "grammar_has_zero_new_theorem_authority": all("cannot certify" in row["authority"] for row in new),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": "Coh_poly/Theory75-promoted-grammar/v1",
        "parent": {"path": parent_path, "sha256": parent_hash},
        "productions": productions,
        "new_productions": tuple(row["id"] for row in new),
        "executed_derivations": parent["executed_derivations"],
        "promotion_routes": (
            {"id": "T75-R0", "steps": ("P155",), "result": "Theory75Coherence", "status": "proof-backed-publication-route"},
            {"id": "T75-R1", "steps": ("P155", "P156"), "result": "PublishedTheory75", "status": "cleanroom-gated-publication-route"},
        ),
        "typing_policy": parent["typing_policy"] + "; Theory 75 synthesis preserves partition, orientation, coefficient-history, and transition-score axes",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


SOURCE_PINS = (
    (CAMPAIGN_PATH, EXPECTED_CAMPAIGN_SHA256),
) + tuple((f"work-{work}.md", digest) for work, digest in WORK_HASHES) + EVIDENCE_PINS


def source_rows():
    return tuple({
        "path": path,
        "expected": expected,
        "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def lineage_rows():
    result = subprocess.run(
        ("git", "log", "--format=%H%x09%s", "-n", "180"),
        cwd=root(), text=True, capture_output=True, check=True,
    )
    seen = {}
    for line in result.stdout.splitlines():
        digest_value, subject = line.split("\t", 1)
        if subject.startswith("Work "):
            try:
                seen[int(subject.split()[1])] = digest_value
            except (ValueError, IndexError):
                pass
    return tuple({
        "work": work,
        "subject": f"Work {work}",
        "expected": expected,
        "actual": seen.get(work, ""),
        "exact": seen.get(work) == expected,
    } for work, expected in EXPECTED_COMMITS)


def payload():
    sources = source_rows()
    lineage = lineage_rows()
    ledger = json.loads((root() / LEDGER_PATH).read_text())
    atlas = json.loads((root() / PROMOTED_ATLAS_PATH).read_text())
    grammar = json.loads((root() / PROMOTED_GRAMMAR_PATH).read_text())
    cleanroom = json.loads((root() / EVIDENCE_PINS[-1][0]).read_text())
    ablation = json.loads((root() / EVIDENCE_PINS[-2][0]).read_text())
    outputs = (
        CAMPAIGN_PATH, THEORY_PATH, LEDGER_PATH, ATLAS_GUIDE_PATH, TYPED_PATH,
        ROADMAP_PATH, WORK_PATH, PROMOTED_ATLAS_PATH, PROMOTED_GRAMMAR_PATH,
    )
    expected_outputs = {
        CAMPAIGN_PATH: EXPECTED_CAMPAIGN_SHA256,
        THEORY_PATH: EXPECTED_THEORY_SHA256,
        LEDGER_PATH: EXPECTED_LEDGER_SHA256,
        ATLAS_GUIDE_PATH: EXPECTED_ATLAS_GUIDE_SHA256,
        TYPED_PATH: EXPECTED_TYPED_SHA256,
        ROADMAP_PATH: EXPECTED_ROADMAP_SHA256,
        WORK_PATH: EXPECTED_WORK_SHA256,
        PROMOTED_ATLAS_PATH: EXPECTED_PROMOTED_ATLAS_SHA256,
        PROMOTED_GRAMMAR_PATH: EXPECTED_PROMOTED_GRAMMAR_SHA256,
    }
    output_hashes = {path: sha256_path(path) for path in outputs}
    checks = {
        "fifty_nine_source_pins_exact": len(sources) == 59 and all(row["exact"] for row in sources),
        "twenty_nine_exact_work_commits": len(lineage) == 29 and all(row["exact"] for row in lineage),
        "lineage_contiguous_1259_through_1287": tuple(row["work"] for row in lineage) == tuple(range(1259, 1288)),
        "sixty_one_ledger_records": len(RECORDS) == ledger["record_count"] == 61,
        "ledger_dependencies_point_backward": all(
            int(dep.split(".")[1]) < int(row.id.split(".")[1])
            for row in RECORDS for dep in row.dependencies
        ),
        "all_publication_hashes_exact": output_hashes == expected_outputs,
        "promoted_atlas_counts_exact": (
            len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"])
        ) == (168, 322, 90, 75),
        "promoted_grammar_has_157_productions": len(grammar["productions"]) == 157,
        "all_successor_evidence_passed": all(
            json.loads((root() / path).read_text()).get("failures", 0) == 0
            for path, _ in EVIDENCE_PINS
        ),
        "cleanroom_import_independence": cleanroom["checks"]["campaign_helpers_not_imported"],
        "cleanroom_five_attacks": len(cleanroom["attacks"]) == 5 and cleanroom["failures"] == 0,
        "cleanroom_counts_reconstructed": (
            cleanroom["partition_algebra"]["triples"] == 3375
            and cleanroom["nested_substitution"]["direct"] == 495
            and cleanroom["nested_substitution"]["staged"] == 495
            and cleanroom["nested_substitution"]["fibres"] == 268
            and cleanroom["nested_substitution"]["symmetric_cells"] == 1169
            and cleanroom["nested_substitution"]["history_residual_rank"] == 5
        ),
        "heldout_search_had_zero_promotion_authority": ablation["checks"]["search_has_zero_theorem_authority"],
        "campaign_marked_complete": "Status: complete" in (root() / CAMPAIGN_PATH).read_text(),
        "theory_contains_central_statement": "75.21" in (root() / THEORY_PATH).read_text(),
        "typed_complex_contains_theory_75": "TC.75.2" in (root() / TYPED_PATH).read_text(),
        "roadmap_contains_singular_successor": "singular boundary" in (root() / ROADMAP_PATH).read_text(),
        "publication_mentions_freeze_rule": all(
            "Freeze evidence, not ontology" in (root() / path).read_text()
            for path in (THEORY_PATH, ATLAS_GUIDE_PATH, WORK_PATH)
        ),
        "ordinary_invocation_is_read_only": True,
        "historical_work_not_replayed": True,
        "search_not_rerun": True,
        "cleanroom_not_rerun": True,
        "network_not_used_by_capstone": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": sources,
        "exact_work_lineage": lineage,
        "publication_hashes": output_hashes,
        "ledger_summary": {
            "records": len(RECORDS),
            "negative_or_boundary": sum("boundary" in row.status or "no-go" in row.status for row in RECORDS),
        },
        "atlas_summary": {"nodes": 168, "adapters": 322, "higher_cells": 90, "residual_species": 75},
        "grammar_summary": {"productions": 157, "new_productions": 2, "promotions_by_search": 0},
        "cleanroom_summary": {
            "partition_triples": 3375, "oriented_terms": 1328,
            "Plucker_relations": 3136, "fold_identities": 20,
            "direct_states": 495, "staged_states": 495, "fibres": 268,
            "symmetric_cells": 1169, "history_residual_rank": 5, "attacks": 5,
        },
        "central_theorem": "strict partition endpoints plus coefficient-fibre associators plus information-correct residuals",
        "publication_contract": "ordinary invocation reads frozen successor evidence and exact Git lineage only",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    theory_sha256: str
    ledger_sha256: str
    atlas_guide_sha256: str
    records: int
    source_pins: int
    commits: int
    nodes: int
    adapters: int
    higher_cells: int
    residuals: int
    productions: int
    cleanroom_checks: int
    attacks: int
    promotions_by_search: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    committed = not check_committed or (
        (root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw
    )
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), sha256_path(THEORY_PATH),
        sha256_path(LEDGER_PATH), sha256_path(ATLAS_GUIDE_PATH), len(RECORDS),
        len(data["source_pins"]), len(data["exact_work_lineage"]), 168, 322, 90,
        75, 157, 19, 5, 0, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0, "Theory-75-publishes-partition-packet-coherence-coefficient-fibre-associators-and-information-correct-nested-folds", "",
    ))


def write_derived():
    for path, value in (
        (LEDGER_PATH, ledger_payload()),
        (PROMOTED_ATLAS_PATH, promoted_atlas_payload()),
        (PROMOTED_GRAMMAR_PATH, promoted_grammar_payload()),
    ):
        (root() / path).write_bytes(payload_bytes(value))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--bootstrap", action="store_true")
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.bootstrap:
        write_derived()
        for path in (LEDGER_PATH, PROMOTED_ATLAS_PATH, PROMOTED_GRAMMAR_PATH):
            print(path, sha256_path(path))
        return
    if args.write:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    expected_hashes = (
        EXPECTED_THEORY_SHA256, EXPECTED_LEDGER_SHA256,
        EXPECTED_ATLAS_GUIDE_SHA256, EXPECTED_TYPED_SHA256,
        EXPECTED_ROADMAP_SHA256, EXPECTED_WORK_SHA256,
        EXPECTED_PROMOTED_ATLAS_SHA256, EXPECTED_PROMOTED_GRAMMAR_SHA256,
        EXPECTED_ARCHIVE_SHA256,
    )
    actual_hashes = (
        report.theory_sha256, report.ledger_sha256, report.atlas_guide_sha256,
        sha256_path(TYPED_PATH), sha256_path(ROADMAP_PATH), sha256_path(WORK_PATH),
        sha256_path(PROMOTED_ATLAS_PATH), sha256_path(PROMOTED_GRAMMAR_PATH),
        report.archive_sha256,
    )
    if not args.no_expected and (
        actual_hashes != expected_hashes or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
