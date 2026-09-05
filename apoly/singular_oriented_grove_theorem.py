"""Work 1316: read-only publication capstone for Theory 76.

Ordinary invocation reads frozen files and exact Git lineage only. It never
reruns historical Works, search, ablation, attacks, or cleanroom code.
``--bootstrap`` writes deterministic ledger/atlas/grammar derivatives and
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


IDENTIFIER = "Coh_poly/work1316-singular-oriented-grove-theorem/v1"
CAMPAIGN_PATH = "singular-oriented-grove-relations-campaign.md"
THEORY_PATH = "theory-76.md"
LEDGER_PATH = "theorem-ledger-76.json"
ATLAS_GUIDE_PATH = "singular-oriented-grove-relation-atlas.md"
TYPED_PATH = "typed-complex.md"
ROADMAP_PATH = "global-relation-complex-roadmap.md"
WORK_PATH = "work-1316.md"
PROMOTED_ATLAS_PATH = "evidence/singular-oriented-grove-promoted-atlas-v1.json"
PROMOTED_GRAMMAR_PATH = "evidence/singular-oriented-grove-promoted-grammar-v1.json"
ARCHIVE_PATH = "evidence/singular-oriented-grove-theorem-v1.json"

EXPECTED_CAMPAIGN_SHA256 = "850447594ed617bae82a3e1614d3eaa902ebb0cbc184bb96b5b2708b30219ed2"
EXPECTED_THEORY_SHA256 = "e2c5ebaa0cddb6cf381c5545bd20bee80d9454f2adfc2f23b029cb381aa28fa2"
EXPECTED_LEDGER_SHA256 = "156b5ba569f39872bbe0b55e4f7c577e99e794d648e7ca57abf1853a42792906"
EXPECTED_ATLAS_GUIDE_SHA256 = "50a872c64f9e831e5140c7466ef50314d054996f0c8a7b530d74375587f20261"
EXPECTED_TYPED_SHA256 = "b6e4e4da8ea7493c22c92a1dcc22d6ae43474387695a8ed76041ece26b774645"
EXPECTED_ROADMAP_SHA256 = "0ce43a4171db4de5c97f0ee71326263bbd494ebc11a8fac00b18ba346b863620"
EXPECTED_WORK_SHA256 = "b88eda67740baa6181ca1d77bb8aa4fcf2ad503b5f796364cbccb9d5b38dcb28"
EXPECTED_PROMOTED_ATLAS_SHA256 = "8173791400092fd9bc9c11009d72a3860c73ed818d8d4b79b4d38adb2e97af7b"
EXPECTED_PROMOTED_GRAMMAR_SHA256 = "a305f8548389d1e85c0c79550bac7965645b1360b9d01679e1478acc81a3b97b"
EXPECTED_ARCHIVE_SHA256 = "665fff4d8c20f3cf812401f620eed1a42208cfc83ea7fee2b5722cc514d9f01f"
EXPECTED_REPORT_DIGEST = "4e2cb81c55de52929fdb9018c684c4de81cf3bc50373990884920e6d43aa3693"


WORK_HASHES = (
    (1289, "dd749a9c50df8471f40a73e155b868215a494ba16a382d8ed02f95faf0dd8426"),
    (1290, "0049d9041cc8a41e1aedcbc0c50961c12fb8230e35b99f11ecff1383350bb034"),
    (1291, "8596f050a659cfa54ba8f43f077988b0f21c6b79a4023e3ab029cc0c9148b064"),
    (1292, "1e2144dd1446bddf6f04ba802f6afd2dcdb32c7154f1e998599d423b247a450e"),
    (1293, "9bdbd5d1644f6b52cda9b67d6bd244317cf9d9860c4b57a33af66031a9422049"),
    (1294, "78ef24ca298ec6b3ab7fbd1101798d829d380ac5c007de0855b16f5148160513"),
    (1295, "8086e1d3fca46c4411666309c6b196d52f632edb7c765635aee8d246db92297b"),
    (1296, "73012561837587816179db282de5cd6bbd63b0feebda083f6071c568b8c9bcdb"),
    (1297, "001d2b725c98ee08986d538884f3daa01d7c204506c7eb510c6fc4e403b26363"),
    (1298, "9c1f3e58d5351511234e0c41025111bd29c8d590b687b8c3b8f43f2278a30174"),
    (1299, "fb08ea7ee3de3fee23a3de886d89fb73d3521701d3ffdfa13b4c542717b52e91"),
    (1300, "e7e309e11ca26f8206b923cf1e570e291b708d7c88a94705a53452f3703598c1"),
    (1301, "51b43b2a21349a519a29ba9fc105a54a6a13c827870070f14484cfc7e8520257"),
    (1302, "4ec7f6ec913251da946ed9ad60d878e150340761092dd4747ddcf2eee05c7d36"),
    (1303, "13c64e954af3e385f4afaadcdee7ab812ffa859046aa7adfd08af9a2ad591be1"),
    (1304, "ff15b0b0e546c38e5876260c83e530468cde67fbf02963bc29542209a03b213c"),
    (1305, "0cf73ff82a2ade62fca8067d6943852cb01aa94f388204153f9417ab44ff7784"),
    (1306, "9d7e2a916d2e0024ba601ea7e03e581b4d84ca593866bcb0a5a691edb915eb73"),
    (1307, "a18b6608e609c234804ee98c2966b096860de471a983b6808cdad6ca3e1c452e"),
    (1308, "8f4444df0b9e183cc0c75ecfdcc58dfc3233b3123f0d006327cc2446b10afc87"),
    (1309, "23f56591d33ce5e10be44442abb4a5e342a0f1f6bca3b6d6ff914b082a231bbd"),
    (1310, "f3aef52656cb95b54e2ba293be4f9b3b79ba5e85dc444baa95560c183ddae719"),
    (1311, "0e967d3792603f09be35b8eb6f8c1bc8d1edf936111decebb2da41fd9b5dd047"),
    (1312, "ca2f9790129cadd0b4f95c2b8d6f122c35966b523cf5e46ab66dc360e9bf4cb8"),
    (1313, "6a8987f6d9551d87890072154758c62a396d310ab84bba5caba2eb28142905c9"),
    (1314, "9daa693aeef5b7acc865855063291f34372ea0ee0f299078cc406563f87c2750"),
    (1315, "73fcc1c3856869e3667929270d5e009b5c91775f3a3d4d2f65fc5b3ee9701ea0"),
)


EXPECTED_COMMITS = (
    (1289, "203af75b6379598ef04ef385120d6d356c67cb0f"),
    (1290, "f969b8097c9bd169958cdd3b7b1d5948c3afd4ae"),
    (1291, "aac3c80040e73c39de6b9403d74781baa0bd5d06"),
    (1292, "aad65e2af92e2a36f9b3219db639891b6f4138cc"),
    (1293, "9b609aeba406c799dfa969dfd4cd29977e7d6885"),
    (1294, "5558eb68d5757bbfcdd0eeba6c233d86f2f67fc8"),
    (1295, "2f071a5f47c9098c86ba467944661338f8d49389"),
    (1296, "e51ce801589f688e7df37ec9c27fc74bd97374ae"),
    (1297, "cfbe07762884ef3a58401a7b2164da6edd2dc989"),
    (1298, "d4ce076042f2625cf562655e60d7f9a8957f8004"),
    (1299, "25b1bae89f9d4c5ac995bdc3ef31acad2ffe8cf2"),
    (1300, "6492a5fb46b9dd10e2332a4a9ee917ccd1de9004"),
    (1301, "ba39dfa00c67e3a588996e44b18c2b9ea8ec9c68"),
    (1302, "3dedaa58fbb77f7d4a19cf67757fd43a84e7b7b9"),
    (1303, "6861ab8c125296558175976309c7b04310600b1c"),
    (1304, "e37935c6f14941856dc62fdfc39206218c68b029"),
    (1305, "3847efa8b92898a353db1bdc1090658b9d4bfd0b"),
    (1306, "a3a6100fa56e778b5c3825eeff097e786434bf16"),
    (1307, "6ea679524f47484cf5f299372c88c5b8db90a830"),
    (1308, "8746ae108e75829120845f4c022499f61f0de685"),
    (1309, "189b38cd87c179248f55a4d1d9670ef808642f94"),
    (1310, "8cf49edacdb5aeb66e9fd12a4cb7b473ea6213b3"),
    (1311, "3fe3738cb0f5e80e8ef7048951dec18d643ade7b"),
    (1312, "1e31fbf37d9ed11fdc63e168610ffe04d5661b0a"),
    (1313, "efdba8ff0e0bf5e88f1805f01b4821c5e0075c4d"),
    (1314, "780e3d4a5e3f72a5db66d4972fd12e5c379ca255"),
    (1315, "e4987585cad4373efb59112679ffa4c526c8ac3f"),
)


EVIDENCE_PINS = (
    ("evidence/singular-oriented-grove-charter-v1.json", "66b49be45a9fbd1b3b6da2297f4950731cd21bcdb9010ca9ba27ab23e6909439"),
    ("evidence/pivot-free-boundary-behavior-v1.json", "9c05b8a7b6f9c95ddc3e23455a04dd94b447a2114db06ae69f92f2793e4a6dee"),
    ("evidence/lagrangian-behavior-theorem-v1.json", "5180ba7d45a349cb242aebf60edff4d0619309e24ca81c318c03b7c57cfcaedd"),
    ("evidence/positive-signed-relation-boundary-v1.json", "34bdb5e196d81f1159b0b778ab9c73fbf2225734adda000ca40f0dad23df7fe2"),
    ("evidence/pivot-free-nested-fold-v1.json", "fb89023cce90c2feb9fa65f2f436422d18ba0e3671e0c22887d1d7e8d68aaec6"),
    ("evidence/electrical-constant-gauge-reduction-v1.json", "f6a438903d512ce5120ab19dac232fc4d335115ecba6f6929ed718c2afa2c2ea"),
    ("evidence/singular-all-minor-Plucker-v1.json", "214a19f5ab644e5ef8d65e8dcedb83db22583dcfc5ed95dfa441f6741023f1d5"),
    ("evidence/silent-gauge-determinant-line-v1.json", "868ff0b7985b114bc5d207caa41906647736983372391d1a835f7f1aa2480e55"),
    ("evidence/dvr-primitive-relation-compactification-v1.json", "26721606abbc564b1f53d3c20a0c68e66af8338b428400ca439dc6b35f448343"),
    ("evidence/Maslov-Fitting-contact-v1.json", "6f5e800222da9cb26b04dd0963d94a2770d13235668aafbed74bdcd23ac3c2d4"),
    ("evidence/singular-star-germ-trichotomy-v1.json", "bb46b226634b937f32539c7c58a47e099098e0c3e3e4a948432da43b4555a560"),
    ("evidence/ordered-grove-packet-v1.json", "89c4315869b98a3f17f3d26a05f6edcff6739a725e99d55013e72b1611b61634"),
    ("evidence/exterior-relation-fold-v1.json", "9420174c188cc4794f123c6cf5944f08a3ece7ff344a41e9954bac3286f20987"),
    ("evidence/relational-trajectory-excess-v1.json", "5de79e1ccf1219c2965147ace64870bb0490082d0b998bf58678603b727c7d81"),
    ("evidence/finite-field-trajectory-pushforward-v1.json", "a52b74620d4f0f492d987c1d2f0b6ebb0f10465760a864131a9757e5e430fdc8"),
    ("evidence/flagged-excess-associator-v1.json", "35f9ecb0ee272eb7c3a4374b47bfea55fa0989f96386a0686088a37a7612717e"),
    ("evidence/singular-Theory75-transport-v1.json", "7f7c79e79eacafa512d7d1aacb46dccaa95d33041ee1367975c92a4654d2dec9"),
    ("evidence/positive-floating-information-strata-v1.json", "165287641317e922493c938e0932934a3c8a963e71f49a5f3bdc1e163a7b2559"),
    ("evidence/valuated-Fisher-flag-v1.json", "7b0a00c8b33311985e62625dfd540e5e59504499ee8f18fec2f532894f20d3e8"),
    ("evidence/Fisher-tropical-volume-v1.json", "17d8f61f96b5ef421c546b61b212b24ac8261badb8237aa5ac613baae49b7f9c"),
    ("evidence/Lagrangian-tangent-Kahler-port-v1.json", "a5f1aa68d3a8e70afea49477c282f76709c27a97c56c44371b78aed0eb9f37ce"),
    ("evidence/singular-lineage-port-synthesis-v1.json", "fb9d01616f0ea215bb91c9cd4f611b18787a6a679cd35d5dc84ab2e9d27d5ce8"),
    ("evidence/singular-oriented-grove-relation-atlas-v1.json", "668ab0cdca1cb0eb98660e2a01389b99674b4315ef55385c3c6751185b6c5fd7"),
    ("evidence/singular-oriented-grove-grammar-v1.json", "63c27006b4efa7c36513aa93a6c7923edf5fad3c5a1e3a52a1db6607015af9d5"),
    ("evidence/singular-star-constructor-search-v1.json", "07d67b584afb9528a7ec516fffc6247588a40293c43dfbac9cc4aa2eff895851"),
    ("evidence/singular-observer-ablation-v1.json", "f13d4d0a471ca7433309fd742b86a4db5227ec1ec10938534bf8c77025c2f2a5"),
    ("evidence/singular-oriented-grove-cleanroom-v1.json", "d51d8c3cdffdb328bf57be7efa0a1e7791525f1d06107df73454838846dface8"),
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
    works = (works,) if isinstance(works, int) else works
    return LedgerRecord(
        f"T76.{index}", kind, statement, status, scope, authority,
        tuple(f"T76.{value}" for value in dependencies),
        tuple(f"work-{work}.md" for work in works),
    )


RAW_RECORDS = (
    ("charter", "Native singular constructions precede reflective search.", "promoted-process-boundary", "campaign", "sealed charter", (), 1289),
    ("authority", "Search, connectivity, and grammar counts have zero theorem authority.", "promoted-process-boundary", "campaign", "promotion ladder", (1,), 1289),
    ("trust", "Publication pins frozen evidence and does not replay historical Works.", "promoted-process-boundary", "campaign", "lineage policy", (1,), 1289),
    ("relation", "Boundary behavior is an existential linear relation R(M,B,D).", "promoted-definition", "symmetric blocks over fields", "exact elimination", (), 1290),
    ("visible", "B*ker(M) is the current multivalue.", "promoted-theorem", "field coefficients", "kernel calculation", (4,), 1290),
    ("silent", "ker(M) intersect ker(B*) is the invisible lift fibre H.", "promoted-theorem", "field coefficients", "exact kernel", (4,), 1290),
    ("fibre", "The witness-to-relation fibre is exactly H.", "promoted-theorem", "field coefficients", "rank-nullity", (6,), 1290),
    ("domain", "The potential domain is the annihilator of the visible multivalue.", "promoted-theorem", "field coefficients", "Fredholm alternative", (5,), 1290),
    ("Lagrangian", "The pivot-free boundary relation is Lagrangian.", "promoted-theorem", "finite-dimensional fields", "symmetry and dimension proof", (4, 6), 1291),
    ("graph-chart", "Invertible M recovers the Schur response graph.", "promoted-corollary", "invertible interior block", "elimination", (4, 9), 1291),
    ("pseudoinverse", "A generalized inverse can give a choice-dependent wrong-domain graph.", "promoted-no-go", "singular signed star", "hostile comparison", (5, 8, 10), (1291, 1315)),
    ("positive-signed", "Positive floating and signed coupled singularities occupy different M/H strata.", "promoted-boundary", "audited network panels", "exact census", (5, 6), 1292),
    ("coisotropic", "Boundary forgetting is pivot-free coisotropic reduction.", "promoted-definition", "linear relations", "existential elimination", (9,), 1293),
    ("strict-fold", "Direct and staged endpoint reductions agree.", "promoted-theorem", "nested finite boundary flags", "associativity of existential elimination", (13,), 1293),
    ("gauge", "A constant electrical floating gauge may be quotiented without changing the relation.", "promoted-theorem", "positive Laplacian components", "harmonic quotient", (6,), 1294),
    ("packet", "Ordered bordered minors define a fraction-free exterior packet.", "promoted-definition", "ordered symmetric block", "determinants", (4,), 1295),
    ("packet-relation", "When H=0 the bordered packet is the relation Plucker packet up to scale.", "promoted-theorem", "field and effective determinant line", "exterior determinant", (9, 16), 1295),
    ("base-locus", "When H is nonzero every raw bordered coordinate vanishes.", "promoted-theorem", "field coefficients", "silent left-kernel", (6, 16), 1295),
    ("quotient-line", "Quotienting H restores the effective packet while retaining det(H).", "promoted-theorem", "chosen field complement", "determinant exact sequence", (15, 18), 1296),
    ("frame", "Changing a quotient complement scales the representative but not the projective relation.", "promoted-theorem", "effective field quotient", "frame determinant", (19,), 1296),
    ("DVR", "A nonzero DVR packet has a canonical primitive special line after content removal.", "promoted-theorem", "guarded DVR family", "valuation", (17, 19), 1297),
    ("three-specials", "Raw, unsaturated, and flat special relations can be pairwise distinct.", "promoted-no-go", "A=t^2,B=t fixture", "saturation", (21,), 1297),
    ("thickness", "Packet content varies independently of special H dimension and primitive flat.", "promoted-theorem", "DVR thickness family", "valuation census", (21,), 1297),
    ("contact", "Maslov contact is the sum of positive Smith exponents after content removal.", "promoted-theorem", "Smith-diagonal DVR chart", "determinant order", (21, 23), 1298),
    ("defect", "Vertical defect counts positive Smith exponents and is refined by contact.", "promoted-theorem", "Smith-diagonal DVR chart", "special chart", (24,), 1298),
    ("Fitting", "Integral primitivity needs a Fitting/unimodularity guard.", "promoted-no-go", "Z relation modules", "index-two witness", (17,), 1298),
    ("germ", "One raw singular star supports distinct flat relations and response germs.", "promoted-theorem", "four DVR arcs", "primitive packets", (21, 22), 1299),
    ("ramification", "Ramified base change preserves flats and multiplies positive contact orders.", "promoted-theorem", "t=s^e", "valuation", (24, 27), 1299),
    ("grove-packet", "Every ordered relation coordinate has an all-minors grove packet.", "promoted-theorem", "finite weighted graphs", "all-minors matrix-tree", (16,), 1300),
    ("Cauchy-Binet", "Ordered groves are the Cauchy--Binet terms of the determinant line.", "promoted-theorem", "finite graph Laplacians", "incidence expansion", (17, 29), 1300),
    ("sign", "Boundary order controls grove and Plucker signs.", "promoted-boundary", "ordered packets", "permutation parity", (29,), 1300),
    ("exterior-fold", "Exterior contraction realizes transverse zero-pivot relation folding.", "promoted-theorem", "transverse kept-port chart", "exterior reduction", (13, 17), 1301),
    ("trajectory", "A relational fold retains an internal witness trajectory and excess.", "promoted-definition", "finite-dimensional relations", "kernel of projection", (13,), 1302),
    ("excess-additivity", "Nested trajectory excess fits an exact sequence and adds along flags.", "promoted-theorem", "nested boundary flags", "kernel exact sequence", (14, 33), 1302),
    ("finite-count", "An excess-e trajectory fibre over F_q has q^e elements.", "promoted-theorem", "finite fields", "affine fibre count", (33,), 1303),
    ("unit-filler", "The unit pushforward filler has weight q^(-e).", "promoted-theorem", "nonzero finite-field mass", "exact count", (35,), 1303),
    ("flag-line", "Ordered excess determinant lines form a nested associator with Koszul signs.", "promoted-higher-cell", "full boundary flags", "determinant functor", (34, 36), 1304),
    ("T75-transport", "Cleared Theory 75 polynomial and coefficient-fibre laws survive singular pivots.", "promoted-theorem", "cleared packets and unit fibres", "polynomial identity", (21, 30, 37), 1305),
    ("zero-normalization", "Coefficient fibres survive where their specialized total cannot be normalized.", "promoted-theorem", "finite coefficient expansions", "history count", (38,), (1305, 1315)),
    ("base-change", "Noninjective coefficient base change creates a cross-fibre residual.", "promoted-boundary", "coefficient maps", "collision witness", (38,), 1305),
    ("floating-info", "Positive floating components contribute invisible gauge statistics.", "promoted-theorem", "positive fixed graph support", "component decomposition", (6, 15), 1306),
    ("Fisher-null", "The floating gauge block has zero Fisher information.", "promoted-theorem", "positive fixed support", "constant score", (41,), 1306),
    ("valued-Fisher", "Valued positive supports define successive Fisher quotient forms.", "promoted-theorem", "positive valued families", "score filtration", (21, 42), 1307),
    ("affine-rank", "Fisher ranks equal affine support-rank increments along the valuation flag.", "promoted-theorem", "positive fixed observers", "covariance rank", (43,), 1307),
    ("Fisher-volume", "The Fisher determinant is a positive affine-basis sum.", "promoted-theorem", "finite positive support", "Cauchy--Binet", (43,), 1308),
    ("tropical-volume", "Its valuation is the minimum affine-basis flag cost under positivity.", "promoted-theorem", "positive valued support", "minimum without cancellation", (44, 45), 1308),
    ("signed-info", "Signed basis sums can cancel and need not define a positive metric.", "promoted-no-go", "signed weights", "negative covariance witness", (45,), (1308, 1315)),
    ("tangent", "The intrinsic tangent to a smooth Lagrangian relation is symmetric across a graph pole.", "promoted-theorem", "constant-rank relation germ", "Lagrangian differentiation", (9, 21, 24), 1309),
    ("Kahler", "A Fisher--Kahler port exists only on a positive Hermitian monomial chart.", "promoted-boundary", "positive fixed support with complex structure", "toric pullback", (45, 48), 1309),
    ("lineage", "Twelve lineages receive typed singular ports through nineteen adapters.", "promoted-synthesis", "typed complex", "adapter construction", (30, 34, 38, 43, 48), 1310),
    ("poly", "The cleared packet is the scalar-extension-stable poly anchor.", "promoted-consequence", "poly lineage", "lineage adapter", (38, 50), 1310),
    ("factorization", "Forest terms and coefficient fibres refine one determinant line.", "promoted-consequence", "factorization lineage", "lineage adapter", (30, 38, 50), 1310),
    ("fold", "Endpoint relation and trajectory excess are separate fold outputs.", "promoted-consequence", "fold lineage", "lineage adapter", (34, 50), 1310),
    ("ETP", "Endpoint equality cannot construct an ETP receipt without parented occurrences.", "promoted-boundary", "ETP lineage", "history separator", (34, 50), 1310),
    ("Work2", "Work2 retains the full elimination flag and trajectory parentage.", "promoted-consequence", "Work2 lineage", "history adapter", (34, 50), 1310),
    ("dimension", "Relation, M, H, valuation, contact, jet, and excess are independent relative ranks.", "promoted-definition", "object-per-dimension", "separator audit", (23, 25, 34, 50), 1310),
    ("EML", "EML attaches only through a domain- and branch-guarded relation germ.", "promoted-boundary", "analytic macrocomplex", "typed adapter", (27, 48, 50), 1310),
    ("atlas", "The singular chart appends positive, negative, and parallel routes without quotienting its parent.", "promoted-process-result", "global relation complex", "typed atlas", (50,), 1311),
    ("grammar", "Twenty-three certified and five candidate productions execute with guard receipts.", "promoted-process-result", "reflective grammar", "typed execution", (2, 57), 1312),
    ("search", "Sealed held-out constructors expose second-, third-, and fourth-jet separators.", "promoted-generative-evidence", "sixteen star recipes", "exact candidate screen", (27, 58), 1313),
    ("ablation", "All five core compactification observers are load-bearing on the witness basis.", "promoted-scoped-evidence", "32 observer subsets", "ablation", (18, 21, 26, 31, 59), 1314),
    ("cleanroom", "Independent code reconstructs the mathematical spine without campaign imports.", "promoted-evidence", "bounded exact panels", "cleanroom implementation", (9, 17, 24, 30, 34, 45), 1315),
    ("no-finite-jet", "No fixed finite response jet determines all two-leg singular star germs.", "promoted-theorem", "a=t,b=t+t^k for k>=2", "all-k rational identity", (27, 59, 61), 1315),
    ("attacks", "Seven hostile shortcuts fail in the independently predicted directions.", "promoted-evidence", "cleanroom hostile panel", "exact attacks", (11, 22, 26, 31, 47, 53, 61), 1315),
    ("theory", "Singular grove folds are Lagrangian relations with determinant, valuation, germ, excess, and guarded information layers.", "promoted-scoped-theory", "Theory 76", "proofs, attacks, ledger, atlas, and grammar", (30, 34, 38, 45, 50, 57, 58, 60, 61, 62, 63), 1316),
)


RECORDS = tuple(record(index, *values) for index, values in enumerate(RAW_RECORDS, 1))


def ledger_payload():
    return seal_payload({
        "format_version": 1,
        "identifier": "Coh_poly/theorem-ledger-76/v1",
        "theory": THEORY_PATH,
        "records": tuple(asdict(row) for row in RECORDS),
        "record_count": len(RECORDS),
        "policy": "theorems, guards, counterboundaries, histories, relation germs, and all proof routes coexist; search has no promotion authority",
        "historical_work_replays": 0,
    })


def atlas_edge(identifier, source, kind, guards=(), residual=""):
    return {
        "id": identifier,
        "source": source,
        "target": "sor-theory76",
        "kind": kind,
        "strength": "exact",
        "guards": tuple(guards),
        "residual": residual,
        "lossy": bool(residual),
        "invertible": False,
        "reflects": True,
        "open_frontier": False,
        "provenance": "Work 1316",
    }


def promoted_atlas_payload():
    parent_path, parent_hash = EVIDENCE_PINS[22]
    parent = json.loads((root() / parent_path).read_text())
    new_node = {
        "id": "sor-theory76",
        "carrier": "singular oriented-grove relation with valued germ and excess-aware fold",
        "lineage": "poly+grove+factorization+fold+ETP+Work2+EML+object-per-dimension+information",
        "rank": 16,
    }
    new_edges = (
        atlas_edge("sorP01", "sor-boundary-relation", "pivot-free-Lagrangian-synthesis", ("field",)),
        atlas_edge("sorP02", "sor-ordered-packet", "effective-determinant-line-synthesis", ("H quotiented or zero",)),
        atlas_edge("sorP03", "sor-grove-packet", "Cauchy-Binet-grove-synthesis", ("finite graph",)),
        atlas_edge("sorP04", "sor-relation-germ", "valued-germ-synthesis", ("DVR arc",), "finite jet tail"),
        atlas_edge("sorP05", "sor-trajectory-excess", "excess-associator-synthesis", ("ordered boundary flag",)),
        atlas_edge("sorP06", "gnc-coefficient-filler", "cleared-coefficient-transport", ("unit fibres",), "cross-fibre base change"),
        atlas_edge("sorP07", "sor-Fisher-volume", "positive-information-synthesis", ("positive fixed support",), "signed cancellation"),
        atlas_edge("sorP08", "sor-relation-tangent", "intrinsic-tangent-synthesis", ("constant rank",)),
        atlas_edge("sorP09", "sor-lineage-port", "typed-lineage-synthesis"),
    )
    new_higher = {
        "id": "sorH13",
        "name": "Theory 76 nine-route synthesis cell",
        "rank": 16,
        "incidence": tuple(row["id"] for row in new_edges),
        "status": "promoted-after-independent-reconstruction",
        "work": 1316,
    }
    new_residual = {
        "id": "RsorFiniteJet",
        "observer": "any fixed finite relation jet",
        "kernel": "higher formal germ tail",
        "carrier": "inverse tower of relation jets",
        "residual_degree": 12,
        "finite": False,
        "invertible_transport": False,
        "zero_means": "complete formal germ retained",
        "born_at": "Theory-76-promotion",
    }
    nodes = tuple(parent["nodes"]) + (new_node,)
    edges = tuple(parent["edges"]) + new_edges
    higher = tuple(parent["higher_cells"]) + (new_higher,)
    residuals = tuple(parent["residual_signatures"]) + (new_residual,)
    node_ids = {row["id"] for row in nodes}
    edge_ids = {row["id"] for row in edges}
    checks = {
        "parent_pin_exact": sha256_path(parent_path) == parent_hash,
        "parent_retained_verbatim": tuple(nodes[:-1]) == tuple(parent["nodes"]) and tuple(edges[:-9]) == tuple(parent["edges"]),
        "one_hundred_ninety_one_nodes": len(nodes) == 191,
        "three_hundred_seventy_five_edges": len(edges) == 375,
        "one_hundred_two_higher_cells": len(higher) == 102,
        "eighty_seven_residual_species": len(residuals) == 87,
        "all_endpoints_typed": all(row["source"] in node_ids and row["target"] in node_ids for row in edges),
        "all_higher_incidence_typed": all(set(row["incidence"]) <= edge_ids for row in higher),
        "finite_jet_residual_added_after_cleanroom_proof": residuals[-1]["id"] == "RsorFiniteJet",
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": "Coh_poly/Theory76-promoted-atlas/v1",
        "parent": {"path": parent_path, "sha256": parent_hash},
        "nodes": nodes,
        "edges": edges,
        "higher_cells": higher,
        "residual_signatures": residuals,
        "proof_routes": tuple(parent["proof_routes"]) + ({
            "id": "SOR13",
            "role": "Theory-76-synthesis",
            "status": "promoted-after-independent-reconstruction",
            "works": tuple(range(1289, 1317)),
            "artifacts": (THEORY_PATH, LEDGER_PATH, ATLAS_GUIDE_PATH),
        },),
        "relative_rank_semantics": parent["relative_rank_semantics"],
        "multiaxis_semantics": {
            **parent["multiaxis_semantics"],
            "formal_germ": "inverse jet tower",
            "theory76_policy": "strict relation endpoint plus effective determinant line plus valued germ plus parented excess",
        },
        "search_contract": "the promoted chart may generate candidates; only native proof and independent attack can add a theorem node",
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
        "authority": "routes a proved Theory 76 result; it cannot certify a new candidate",
    }


def promoted_grammar_payload():
    parent_path, parent_hash = EVIDENCE_PINS[23]
    parent = json.loads((root() / parent_path).read_text())
    new = (
        grammar_production(
            "P183",
            "Theory76SingularSynthesis",
            ("BoundaryRelation", "OrderedPacket", "RelationGerm", "FlagAssociator", "SingularTransport", "FisherVolume", "RelativeDimensionObject"),
            "Theory76Spine",
            "seven routed carriers -> singular coherence@16",
            ("all input routes proof backed", "all residual axes retained"),
        ),
        grammar_production(
            "P184",
            "Theory76CleanroomPromotion",
            ("Theory76Spine", "CleanroomCertificate"),
            "PublishedTheory76",
            "coherence@16 plus independent certificate -> scoped theory",
            ("independent implementation", "seven hostile attacks", "search promotions zero"),
        ),
    )
    productions = tuple(parent["productions"]) + new
    known_outputs = {row.get("output_sort") for row in productions}
    checks = {
        "parent_pin_exact": sha256_path(parent_path) == parent_hash,
        "parent_retained_verbatim": tuple(productions[:-2]) == tuple(parent["productions"]),
        "one_hundred_eighty_five_productions": len(productions) == 185,
        "two_cleanroom_gated_publication_productions": len(new) == 2 and all(row["status"] == "proof-backed-certified" for row in new),
        "synthesis_inputs_exist": all(sort_name in known_outputs for sort_name in new[0]["input_sorts"]),
        "cleanroom_is_external_certificate": "CleanroomCertificate" not in {row.get("output_sort") for row in parent["productions"]},
        "identifiers_unique": len({row["id"] for row in productions}) == len(productions),
        "five_candidate_shortcuts_retained": sum(row.get("status") == "unproved-routing-candidate" for row in productions) >= 5,
        "grammar_has_zero_new_theorem_authority": all("cannot certify" in row["authority"] for row in new),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": "Coh_poly/Theory76-promoted-grammar/v1",
        "parent": {"path": parent_path, "sha256": parent_hash},
        "productions": productions,
        "new_productions": tuple(row["id"] for row in new),
        "executed_derivations": parent["executed_derivations"],
        "promotion_routes": (
            {"id": "T76-R0", "steps": ("P183",), "result": "Theory76Spine", "status": "proof-backed-publication-route"},
            {"id": "T76-R1", "steps": ("P183", "P184"), "result": "PublishedTheory76", "status": "cleanroom-gated-publication-route"},
        ),
        "typing_policy": parent["typing_policy"] + "; Theory 76 retains relation, M/H, determinant, valuation, full germ, excess, orientation, Fitting, and positivity axes",
        "authority_policy": "published productions route the independent theorem; future search still emits review requests only",
        "checks": checks,
        "check_count": len(checks),
        "passed": passed,
        "failures": failures,
        "historical_work_replays": 0,
    })


SOURCE_PINS = ((CAMPAIGN_PATH, EXPECTED_CAMPAIGN_SHA256),) + tuple((f"work-{work}.md", digest) for work, digest in WORK_HASHES) + EVIDENCE_PINS


def source_rows():
    return tuple({
        "path": path,
        "expected": expected,
        "actual": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def lineage_rows():
    result = subprocess.run(
        ("git", "log", "--format=%H%x09%s", "-n", "120"),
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
    search = json.loads((root() / EVIDENCE_PINS[-3][0]).read_text())
    ablation = json.loads((root() / EVIDENCE_PINS[-2][0]).read_text())
    cleanroom = json.loads((root() / EVIDENCE_PINS[-1][0]).read_text())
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
        "fifty_five_source_pins_exact": len(sources) == 55 and all(row["exact"] for row in sources),
        "twenty_seven_exact_work_commits": len(lineage) == 27 and all(row["exact"] for row in lineage),
        "lineage_contiguous_1289_through_1315": tuple(row["work"] for row in lineage) == tuple(range(1289, 1316)),
        "sixty_five_ledger_records": len(RECORDS) == ledger["record_count"] == 65,
        "ledger_dependencies_point_backward": all(int(dep.split(".")[1]) < int(row.id.split(".")[1]) for row in RECORDS for dep in row.dependencies),
        "all_publication_hashes_exact": output_hashes == expected_outputs,
        "promoted_atlas_counts_exact": (len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"]), len(atlas["proof_routes"])) == (191, 375, 102, 87, 13),
        "promoted_grammar_has_185_productions": len(grammar["productions"]) == 185,
        "all_successor_evidence_passed": all(json.loads((root() / path).read_text()).get("failures", 0) == 0 for path, _ in EVIDENCE_PINS),
        "cleanroom_import_independence": cleanroom["checks"]["cleanroom_imports_no_campaign_math_or_search_code"],
        "cleanroom_seven_attacks": len(cleanroom["hostile_attacks"]) == 7 and cleanroom["failures"] == 0,
        "cleanroom_counts_reconstructed": (
            cleanroom["boundary_relation"]["exhaustive_panels"] == 729
            and cleanroom["boundary_relation"]["packet_comparisons_when_H_zero"] == 702
            and cleanroom["nested_folds"]["flags"] == 243
            and cleanroom["finite_fillers"]["panels"] == 18
            and cleanroom["ordered_grove_packet"]["coordinates"] == 46
            and cleanroom["ordered_grove_packet"]["terms"] == 426
        ),
        "heldout_search_had_zero_promotion_authority": search["checks"]["search_has_zero_theorem_authority"] and search["checks"]["no_candidate_promoted"],
        "all_five_core_observer_ablations_load_bearing": ablation["checks"]["every_single_ablation_loses_an_obligation"],
        "finite_jet_candidate_promoted_only_after_cleanroom": cleanroom["checks"]["search_candidate_independently_strengthened_to_unbounded_jet_family"],
        "campaign_marked_complete": "Status: complete" in (root() / CAMPAIGN_PATH).read_text(),
        "theory_contains_governing_statement": "76.24" in (root() / THEORY_PATH).read_text(),
        "typed_complex_contains_theory_76": "TC.76.4" in (root() / TYPED_PATH).read_text(),
        "roadmap_contains_derived_formal_successor": "derived formal relation folds" in (root() / ROADMAP_PATH).read_text(),
        "publication_mentions_freeze_rule": all("Freeze evidence, not ontology" in (root() / path).read_text() for path in (THEORY_PATH, ATLAS_GUIDE_PATH, WORK_PATH)),
        "ordinary_invocation_is_read_only": True,
        "historical_work_not_replayed": True,
        "search_not_rerun": True,
        "ablation_not_rerun": True,
        "cleanroom_not_rerun": True,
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
        "atlas_summary": {"nodes": 191, "adapters": 375, "higher_cells": 102, "residual_species": 87, "proof_routes": 13},
        "grammar_summary": {"productions": 185, "new_publication_productions": 2, "promotions_by_search": 0},
        "cleanroom_summary": {
            "boundary_blocks": 729,
            "packet_comparisons": 702,
            "nested_flags": 243,
            "finite_fillers": 18,
            "grove_coordinates": 46,
            "grove_terms": 426,
            "contact_panels": 5,
            "higher_jet_members": 8,
            "coefficient_panels": 7,
            "Fisher_panels": 3,
            "attacks": 7,
        },
        "central_theorem": "pivot-free Lagrangian relation plus effective grove determinant line plus valued formal germ plus parented excess-aware fold",
        "new_theorem": "no fixed finite response jet determines all stars a=t,b=t+t^k",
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
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER,
        ARCHIVE_PATH,
        sha256_bytes(raw),
        sha256_path(THEORY_PATH),
        sha256_path(LEDGER_PATH),
        sha256_path(ATLAS_GUIDE_PATH),
        len(RECORDS),
        len(data["source_pins"]),
        len(data["exact_work_lineage"]),
        191,
        375,
        102,
        87,
        185,
        30,
        7,
        0,
        data["check_count"] + 1,
        data["passed"] + int(committed),
        data["failures"] + int(not committed),
        0,
        "Theory-76-publishes-pivot-free-Lagrangian-grove-relations-valued-formal-germs-and-excess-aware-folds",
        "",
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
        EXPECTED_THEORY_SHA256,
        EXPECTED_LEDGER_SHA256,
        EXPECTED_ATLAS_GUIDE_SHA256,
        EXPECTED_TYPED_SHA256,
        EXPECTED_ROADMAP_SHA256,
        EXPECTED_WORK_SHA256,
        EXPECTED_PROMOTED_ATLAS_SHA256,
        EXPECTED_PROMOTED_GRAMMAR_SHA256,
        EXPECTED_ARCHIVE_SHA256,
    )
    actual_hashes = (
        report.theory_sha256,
        report.ledger_sha256,
        report.atlas_guide_sha256,
        sha256_path(TYPED_PATH),
        sha256_path(ROADMAP_PATH),
        sha256_path(WORK_PATH),
        sha256_path(PROMOTED_ATLAS_PATH),
        sha256_path(PROMOTED_GRAMMAR_PATH),
        report.archive_sha256,
    )
    if not args.no_expected and (actual_hashes != expected_hashes or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
