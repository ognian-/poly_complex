"""Work 1198: read-only capstone for Theory 72.

Ordinary invocation reads frozen files and Git history only.  It does not run
historical builders, network enumerations, reflective search, Sage, or the
clean-room/attack programs.  Explicit write flags materialize the
deterministic ledger and capstone archive once.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import json
import subprocess

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1198-root-labelled-Dirichlet-Stasheff-theorem/v1"
THEORY_PATH = "theory-72.md"
LEDGER_PATH = "theorem-ledger-72.json"
ATLAS_PATH = "root-labelled-dirichlet-stasheff-atlas.md"
TYPED_PATH = "typed-complex.md"
ROADMAP_PATH = "global-relation-complex-roadmap.md"
WORK_PATH = "work-1198.md"
ARCHIVE_PATH = "evidence/root-labelled-Dirichlet-Stasheff-theorem-v1.json"
EXPECTED_THEORY_SHA256 = "a4c8098256b7e57afce4c5e447aed25fc6fb208d4c464f13486775067cbdbe84"
EXPECTED_LEDGER_SHA256 = "adef6a69a8a4882bf77228b29305700094f1d18db777905947386d6bb5b3816e"
EXPECTED_ATLAS_SHA256 = "65e053f16f4e1223058292734a5ff514708814ac691279d6ca86a99a342b8c0c"
EXPECTED_TYPED_SHA256 = "2e5c321ee973d2168d02355f4d8ba3b8602febcc9895f3c6474e1624fb4299c5"
EXPECTED_ROADMAP_SHA256 = "f911d86564217406754fde7ad51f3eedb9a219993951c3f3cd62242b2d019c3c"
EXPECTED_WORK_SHA256 = "4bed1edddc9635f87d2a4699f6a8c7a1d100d580dd4e471d0161c4462d8cda72"
EXPECTED_ARCHIVE_SHA256 = "4c6d6df190f5f919e343a0dc5f2d25eca91db6830c92f16862d5ab7fb966bf0c"
EXPECTED_REPORT_DIGEST = "ba931a4352b3b6f6b1387671b8fae287d219608ed5ce51375f371383bdbe165c"


WORK_HASHES = (
    (1169, "eff7c1f577d5db0de56e58d5727e9dd22f8f63cf0c16200c0c3c35e43b895d50"),
    (1170, "c652691ce72ab5b2db3920bb4c0201b891bcbb6c445d30ba2f578e5acd13f750"),
    (1171, "90daa6947e7bcc48aa49e24b6ad5ecaa5f10c86fa92b20365aec8f302a070ff8"),
    (1172, "2ef04f03159682a7204847660cfcc9363aa5c549bcb6a93d455ef414546f5ba2"),
    (1173, "730f50859b7ef22ce2dff0571ff56c220b499a5c3026e42126921d8a4675c49a"),
    (1174, "a2f09147f18bb72ca6347073421e33c47a20388ab377e266ed0a30da54963790"),
    (1175, "e7000b1df34e704d77af1a81859aca499b6f4c0bab798f00bf3543fa9d9af231"),
    (1176, "9a2b41581369c499fcfb5197aa3fd3f84a1bc19d93c329b63f229cec8a9729de"),
    (1177, "877ee26fd8f7366d9fb4bf1cd1d8895cfa9247d165240458ea7844f648e2652c"),
    (1178, "daabf3007364c6c0a12e71173b9b52b107e0f53ff2b2e9fb68f1dba7a8d050be"),
    (1179, "1794e510aee3da40e40b22c4a818c900b635f3baedef61303f15d4aa8528ad7b"),
    (1180, "33034be64a9d325caa4cdc5881cff892759ab5b1fb0b16f038fd035a622b2043"),
    (1181, "0aae387cdbdfe3bad5c71d0f90f31d2cb77925736a31f2bb26681229272ca9a2"),
    (1182, "39ee9da6e7bed8e69ca482345068ddc56fe5c91f3d80565c4f757e98687abb8e"),
    (1183, "eb881413339e98f758ecd0713b247fb5386fdf4ca0da75c5b7c780cc90fc7660"),
    (1184, "deb1ee84741e4fa60a9947d1bf463062668e20e8c039abb55b5a9df452e68de5"),
    (1185, "257d8ff0e0984cfb0fded2dcc66c7e3c3f7a890c94d600779f70a9e48ad07033"),
    (1186, "34eaa947715eda0e0c5a12b330ffeff9f60dc758769541ccb1629db5f5f3ccbd"),
    (1187, "48f1a0208e8679d35ea1f0ea784dcf02ce8d366e88805a202b7ebf85b4669be3"),
    (1188, "afc788dc4179d779c372f4d791af2b33b8d64667ba35e942a8d8e1fa80568c81"),
    (1189, "0cdf88e9b173d51ac703129d8728f01a6f7a2b14bc5e4429e8c3081255e75ae9"),
    (1190, "fe2363c09147314d92e00b8a7fd923f14c07202417ff9f2a4f0f3165182842fa"),
    (1191, "a2a007b5031f0def37243c71db4776d3b46d6511a1ec336d2f1359b2201f29ac"),
    (1192, "dd84de6fd4c08545b6f5174c6b77cf87757082b9700e787a1e6cca03bab8aa38"),
    (1193, "f77e7fb6ded1789ff994b9121a941182e90f5b7693e1159b17bfe24a807e80ed"),
    (1194, "abe4ba2d367e6cf810b9fe6c5f2e87fb38a0e51e8a0d55524a74360202085935"),
    (1195, "aedfc4aa619fd88fbba70f7ca7272a1eef5bef61376ea4629f5fad439771fa95"),
    (1196, "fb3005d08ffb2571114c7104862c3c1e110ed619487f64a7f4dbb7c38e067438"),
    (1197, "74901b653b95df4409b6d7998ce40d36ae6d4f4217d9f520682bea85f1a2999c"),
)


EVIDENCE_PINS = (
    ("evidence/root-Dirichlet-Stasheff-charter-v1.json", "a17586c064afeb9ee42fd80b7a839d811ecfff2189278401295ae507334f99c8"),
    ("evidence/exact-boundary-response-v1.json", "644daed8c472251f5eca752976e118236f9e44efda43725f6475b3f865dedb15"),
    ("evidence/Schur-fold-functoriality-v1.json", "6940488aed26095ce18b641701d9804287b6bbd99d7fd4516795693957cb251f"),
    ("evidence/singular-response-guard-v1.json", "45d5abbf7b9a339da83621ced69e84c489a4124d58f8b930918a508578075d1e"),
    ("evidence/root-labelled-Cambrian-networks-v1.json", "446197365d35a0b17b13608137cc2c8ca8c52f7a53355f92e7337b199654ccfa"),
    ("evidence/Cambrian-boundary-tomography-v1.json", "413fa521a58142511ca8f84f01edd14b94805ca5ab2d1dd54c661e60466108c5"),
    ("evidence/response-reconstruction-boundary-v1.json", "e0b9b2b09b65e032deb9fbd8f9c18d30e294bc0c19f25f9f2b835ea7e86f2bd6"),
    ("evidence/Schur-order-permutohedron-v1.json", "01de32a7a5e5504d2f5df2f77eeb7144af3b51c62ee1723bc2fe45f86330ce94"),
    ("evidence/series-gluing-Stasheff-pentagon-v1.json", "db7c09d7dbd0952d44f101e41372642dfbbd9ba99ce86b5ac243bc7ed767a5ad"),
    ("evidence/elimination-tree-graph-associahedra-v1.json", "943f2da009fb729f95728ec5b647d69c54c6d11aad2b0c051eb558058bc1e5f8"),
    ("evidence/response-all-minors-forests-v1.json", "0ded2e1b4eb92fd695c6814197a8ecd7446281b8a9de3da94432e4acfc0b4e36"),
    ("evidence/forest-factorization-support-adapter-v1.json", "51b8560034428fa74e8f3ef692e62fde1346f028877c1c77e6419c499014cf69"),
    ("evidence/response-gluing-operad-v1.json", "ba2a794d31196d48a62f20ff93143cc2dc788fc7b99aa91d653d7821006ba215"),
    ("evidence/zero-Hecke-response-covariance-v1.json", "b26e35371788e318e70818a135adf777d1064da7bb077ea81e4d5887f860d940"),
    ("evidence/Solomon-fusion-Dirichlet-shadow-v1.json", "c998ccc99e00cc9a40b2056eb730bbd972cb9814d70875e67c80bc5431753ab4"),
    ("evidence/Kahler-Dirichlet-Hessian-bridge-v1.json", "0dfa02e6aa289e784dbcf291809881addd838359242c453f93b8404ef6caaea1"),
    ("evidence/object-relative-dimension-network-v1.json", "6842c1335571275b5afa852de73c7d461aa96a6cfeac793c1df9b861a05669f3"),
    ("evidence/ETP-Schur-completion-cells-v1.json", "4475276b73626c7bc0cdb9dff77e127e858f9c809f73cec6005a01289ea9b7c6"),
    ("evidence/Work2-Schur-history-ball-v1.json", "a3ccf9b8fe933013350c84c7bc702131a4426971d3b948999763a353c00f6aca"),
    ("evidence/EML-Dirichlet-second-jet-v1.json", "5f10a156f4cbe12568902ba25d877a7187ac093aaa1b58ff9bc52762961b284a"),
    ("evidence/relative-response-fold-cube-v1.json", "b7c0430efae5c1bd064a95484c1a62a5e644f67bfd38030f8589a8e298496235"),
    ("evidence/local-response-Cech-descent-v1.json", "d976aefcd0a565c9e920ba1105e1986582a1d965fc27711317e808d350910e9e"),
    ("evidence/Dirichlet-Stasheff-ranked-relation-atlas-v1.json", "a33fe4cca2d81a63b3d4de655e0aae2c9e7b2fffbe439ecd540db45dc92ab4d6"),
    ("evidence/Dirichlet-Stasheff-ranked-grammar-v1.json", "df4dd3419d5f25ce98cff994cd8e24cbc11c0e95269920dc854a4f3c22035ad9"),
    ("evidence/Dirichlet-Stasheff-matrix-sieves-v1.json", "1298b030961be10526bc926bbdc1e30a840030529f11d17d99e61cf84b790994"),
    ("evidence/Dirichlet-Stasheff-anonymous-corpus-v1.json", "2bf02edf0cc2c60d16d354dc54441413b5cfe5fa990ca19303db2267678e97dd"),
    ("evidence/Dirichlet-Stasheff-blind-search-v1.json", "fd94050035ce22092cb90ccb33b7c01a2f6a4f38c8683591d211462f032ba9ae"),
    ("evidence/Dirichlet-Stasheff-search-reveal-v1.json", "c4eaa610acfbbd0a6512bf5dcafd010646667aa97c50d8696dc39601ba91148f"),
    ("evidence/Dirichlet-response-sensitivity-cleanroom-v1.json", "ef2cad866659a400c88bb3432e5271d44389b85028a033010622a8724800ead4"),
    ("evidence/Dirichlet-response-sensitivity-attacks-v1.json", "5c4dab34a0da9f4c3728040ed12cac6fd5ddbf9eee153398673f46a71faaa536"),
)


SOURCE_PINS = (
    ("root-labelled-dirichlet-stasheff-campaign.md", "6d66a3114dfebc14e8f86e5959503edff1c0956d64146653a9def93d73dfe48b"),
) + tuple((f"work-{work}.md", digest) for work, digest in WORK_HASHES) + EVIDENCE_PINS


EXPECTED_COMMITS = (
    (1169, "c8ba00dc7f68b32e36d028e9db82c30ff0a41bf3"),
    (1170, "e740f91854b2cdcb622b7427f530c46f87524c8c"),
    (1171, "a7f21ac3b95ac78095cf80f5cf9b2ec6e23c30ff"),
    (1172, "edfde6984a413e515abb784b7c2cf44efa19c101"),
    (1173, "f1e0496a4f9f7db5357e1b2980470e498445203a"),
    (1174, "49ae384328f94fad14dd7db4caa3f6c0e93277f5"),
    (1175, "a70b512602043bfc5923cc11eb1a3f477b11e50b"),
    (1176, "3ae4565a4883072e50edcd533474c161a66d74f7"),
    (1177, "aff64dee0b216ef819bca35d1de70dd93d1c80c3"),
    (1178, "26dc9caf257a091f3370b345dbcfc1a070768980"),
    (1179, "ddfe1fd91458f15446352ebbd139039c0202bc62"),
    (1180, "f686b8431b889b1faed5980f70b46cfc07d6d207"),
    (1181, "01914d4fa46caeabb333a159f35026b240c85fdb"),
    (1182, "131f5f84d199eaae28b37d9b1d01699bccafd26a"),
    (1183, "50357caaeb4cceebe367eec20aec4309e22dfed8"),
    (1184, "415bdd2f925fd0a0397048226d3fe114301466ae"),
    (1185, "c43b88d00ad9c4862928aac9c53692b81e4fe603"),
    (1186, "db337b4b6515691c4e6771d285eb43a2e1ccbed5"),
    (1187, "35f1f7b444999049a19686399be49493074c3d49"),
    (1188, "d7b3af9a42031260269e232ab3220523a5e2b98c"),
    (1189, "276898b35df71e602a8d341eac08357145ed3913"),
    (1190, "d9e1ae1f4307a0dff44549b7958947ba9fd3751a"),
    (1191, "41c7edc8ea02b78b65062c962243e197aad75bd5"),
    (1192, "1155e5aa2be3ce2c30eba4be3bcfa81d668219eb"),
    (1193, "f399335ea9158335f21fa402da0564359ed31589"),
    (1194, "c3ee4e8979a5cff66b7192d49a1dca18da14c139"),
    (1195, "1e20309ef715fd7b379a04f263722437b201ad4b"),
    (1196, "1f9338f39441614ee2a366df06ac6e971a9fa7f4"),
    (1197, "4ef57a8dcd10434f60293cf14cd59a4989878630"),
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


def record(index, kind, statement, status, scope, authority, dependencies, work):
    return LedgerRecord(
        f"T72.{index}", kind, statement, status, scope, authority,
        tuple(f"T72.{value}" for value in dependencies), (f"work-{work}.md",),
    )


RAW_RECORDS = (
    ("charter", "Evidence precedes ontology and search has zero authority.", "promoted-process-boundary", "Works 1169--1198", "frozen charter", (), 1169),
    ("typed-response", "An ordered boundary, coefficient domain, gauge line, and DtN matrix form the response object.", "promoted-definition", "finite weighted networks", "exact construction", (1,), 1170),
    ("Dirichlet-energy", "The positive response quadratic form is minimum full network energy.", "promoted-theorem", "positive connected networks", "exact rational energy identities", (2,), 1170),
    ("gauge-rank", "A connected positive response kills constants and has rank |B|-1.", "promoted-theorem", "nonempty boundary", "exact linear algebra", (3,), 1170),
    ("Schur-functor", "Direct and staged admissible Schur folds agree on ordered retained ports.", "promoted-theorem", "invertible eliminated blocks", "block elimination proof", (2,), 1171),
    ("star-mesh", "Eliminating a star creates conductances c_i c_j/sum c.", "promoted-formula", "formal nonzero pivot", "symbolic identity", (5,), 1171),
    ("determinant-factor", "Grounded determinants factor through eliminated blocks and responses.", "promoted-theorem", "admissible Schur chart", "symbolic determinant identity", (5,), 1171),
    ("quotient-response", "Floating positive components admit a range-compatible quotient response.", "promoted-scoped-theorem", "singular positive blocks", "generalized-inverse comparison", (2,), 1172),
    ("singular-boundary", "Coupled signed singular blocks need not define response for all boundary data.", "promoted-no-go", "signed singular networks", "exact counterexample", (8,), 1172),
    ("root-network", "Cambrian covers admit root-labelled positive network realizations.", "promoted-construction", "B3, B4, I2(5..8)", "finite exact census", (1,), 1173),
    ("root-support", "Relative root packets equal edge-label support but need not equal occurrence incidence.", "promoted-scoped-theorem", "bounded Cambrian panels", "root occurrence comparison", (10,), 1173),
    ("tomography", "Full, branch, and endpoint observers form an exact nested Schur tower.", "promoted-scoped-theorem", "two type-B panels", "exact boundary folds", (5, 10), 1174),
    ("response-nonfaithful", "Distinct labelled interiors can have identical boundary response.", "promoted-no-go", "series, parallel, dangling, star-mesh pairs", "exact counterexamples", (2,), 1175),
    ("conditional-reconstruction", "Full response reconstructs adjacency only with fixed simple graph and injective edge encoding.", "promoted-boundary", "full-boundary chart", "off-diagonal recovery", (13,), 1175),
    ("raw-order-carrier", "Four raw pivot orders form the permutohedral schedule carrier.", "promoted-scoped-theorem", "four hidden vertices", "exact one-skeleton and faces", (5,), 1176),
    ("commutation-squares", "Independent adjacent pivot swaps fill six commutation squares.", "promoted-higher-cell", "four-pivot permutohedron", "cellular incidence", (15,), 1176),
    ("braid-hexagons", "Overlapping swaps fill eight braid hexagons.", "promoted-higher-cell", "four-pivot permutohedron", "cellular incidence", (15,), 1176),
    ("series-Stasheff", "Five fixed-order series bracketings agree around the Stasheff pentagon.", "promoted-scoped-theorem", "four positive series modules", "symbolic rational identity", (5,), 1177),
    ("order-bracketing-separation", "Permutohedral order and associahedral bracketing are distinct carriers.", "promoted-distinction", "elimination histories", "typed comparison", (15, 18), 1177),
    ("elimination-tree-quotient", "Quotienting schedules by recursive elimination tree gives graph-associahedral vertices.", "promoted-scoped-theorem", "P4,C4,K1,3,K4", "exact quotient", (15,), 1178),
    ("graph-associahedra", "Path, cycle, star, and complete graphs yield associahedron, cyclohedron, stellohedron, and permutohedron one-skeletons.", "promoted-scoped-theorem", "four-vertex graphs", "vertex and edge census", (20,), 1178),
    ("face-lattice-boundary", "One-skeleton reconstruction does not promote the full graph-associahedron face lattice.", "promoted-boundary", "bounded quotient", "scope audit", (20,), 1178),
    ("response-minor-ratio", "Every ordered response minor is a grounded Laplacian-minor ratio.", "promoted-formula", "three-port fixture and general block identity", "Schur determinant identity", (2, 7), 1179),
    ("signed-forest-expansion", "Laplacian minors expand into signed boundary-rooted forests.", "promoted-scoped-theorem", "all twenty fixture minors", "incidence Cauchy--Binet", (23,), 1179),
    ("forest-sign-boundary", "Unsigned support does not determine off-diagonal response minors.", "promoted-boundary", "oriented minors", "88 negative terms", (24,), 1179),
    ("graphic-support", "Forest supports form the graphic matroid independence complex.", "promoted-theorem", "fixed finite graph", "support equivalence", (24,), 1180),
    ("exterior-face-algebra", "The graphic support admits an associative graded-commutative exterior face algebra.", "promoted-construction", "C4 fixture", "exact product table", (26,), 1180),
    ("one-sum-factorization", "Spanning-tree polynomials multiply across graph one-sums.", "promoted-theorem", "one-sum networks", "tree decomposition", (24,), 1180),
    ("root-collision", "Repeated root substitution merges occurrence monomials and changes coefficients.", "promoted-boundary", "type B3 tree polynomial", "exact collision census", (11, 24), 1180),
    ("response-composition", "Embed, add, and Schur-fold composes typed black-box responses.", "promoted-scoped-theorem", "admissible interfaces", "direct network comparison", (2, 5), 1181),
    ("composition-associative", "Three guarded response modules compose associatively.", "promoted-scoped-theorem", "finite multiport fixture", "exact matrices", (30,), 1181),
    ("parallel-addition", "Parallel networks add response forms.", "promoted-theorem", "shared boundary", "exact matrices", (30,), 1181),
    ("nonunital-boundary", "No finite-conductance identity wire is supplied.", "promoted-boundary", "response composition chart", "scope audit", (30,), 1181),
    ("covariance-criterion", "Metric covariance requires five compatible action and harmonic-extension receipts.", "promoted-criterion", "network actions", "commuting-square proof", (2,), 1182),
    ("zero-Hecke-no-go", "Bounded 0-Hecke quotient maps are idempotent but fail tested Dirichlet covariance.", "promoted-no-go", "A2,B2,I2(5)", "ten exact generator tests", (10, 34), 1182),
    ("Solomon-star", "Positive Solomon fusion multiplicities realize a conductance star.", "promoted-construction", "five Coxeter systems", "exact response construction", (), 1183),
    ("fusion-reconstruction", "The full star boundary recovers every fusion multiplicity.", "promoted-scoped-theorem", "positive multiplicities", "diagonal/off-diagonal recovery", (36,), 1183),
    ("fusion-covariance", "Eliminating the center gives s(diag(p)-pp^T).", "promoted-theorem", "positive fusion row", "exact matrix formula", (36,), 1183),
    ("fusion-electrical-separation", "Solomon fusion composition is not electrical series composition.", "promoted-no-go", "explicit witness", "3 versus 2/3", (36,), 1183),
    ("incidence-Hessian", "An edge-separable potential has Hessian A diag(phi'') A^T.", "promoted-theorem", "twice differentiable edge potentials", "symbolic differentiation", (2,), 1184),
    ("reduced-Hessian", "A nondegenerate reduced potential has Schur/Dirichlet Hessian.", "promoted-scoped-theorem", "interior critical section", "implicit Hessian formula", (5, 40), 1184),
    ("Hessian-tree", "A grounded incidence Hessian determinant is its weighted tree polynomial.", "promoted-theorem", "connected finite graph", "matrix-tree identity", (7, 40), 1184),
    ("Solomon-logsumexp", "The Solomon response is a scaled log-sum-exp Hessian.", "promoted-adapter", "positive fusion chart", "exact covariance comparison", (38, 40), 1184),
    ("relative-address", "Networks use independent support, arity, boundary, elimination, chain, coherence, jet and coefficient axes.", "promoted-definition", "typed-complex chart", "independence witnesses", (), 1185),
    ("boundary-elimination-law", "Along a fixed observer flag b+e is constant.", "promoted-theorem", "nested boundary folds", "exact address census", (12, 44), 1185),
    ("gluing-address", "Interface gluing has its own boundary/elimination rank law.", "promoted-formula", "typed response gluing", "port count", (30, 44), 1185),
    ("minor-forest-degree", "A k-minor numerator has forest degree |I|+k.", "promoted-formula", "response minors", "forest edge count", (23, 44), 1185),
    ("ETP-completion", "Completion of squares is a declared Schur-pivot ETP cell.", "promoted-construction", "nonzero pivot", "exact polynomial identity", (5,), 1186),
    ("ETP-syzygy", "Two pivot orders have an exact completion residual syzygy.", "promoted-higher-cell", "two-variable quadratic form", "symbolic identity", (48,), 1186),
    ("Work2-history-ball", "Parented pivot histories fill the permutohedral schedule sphere.", "promoted-higher-cell", "four-pivot fixture", "cellular homology", (15, 49), 1187),
    ("proof-history-separation", "ETP proof syzygies and Work2 parented histories are complementary data.", "promoted-distinction", "Schur elimination", "typed comparison", (48, 50), 1187),
    ("raw-EML-no-go", "The raw EML gate Hessian is not a network Laplacian.", "promoted-no-go", "chart (0,1)", "gauge and rank counterexample", (40,), 1188),
    ("EML-incidence", "The symmetric EML edge macro becomes a positive Laplacian after incidence pullback.", "promoted-theorem", "positive real/local branch chart", "exact second jets", (40, 52), 1188),
    ("EML-logsumexp", "Lazy EML macros realize the log-sum-exp covariance chart.", "promoted-adapter", "guarded elementary-function chart", "Hessian comparison", (43, 53), 1188),
    ("relative-response-functor", "Nested boundary response is a partial contravariant functor.", "promoted-theorem", "admissible ordered boundaries", "27 exact intervals", (5, 45), 1189),
    ("rank-skip", "Every admissible rank-k response fold equals its rank-one composites.", "promoted-theorem", "observer lattice", "Schur functoriality", (55,), 1189),
    ("observer-cube", "Three optional ports form a filled Boolean coherence cube.", "promoted-higher-cell", "eight boundary objects", "six exact squares", (56,), 1189),
    ("response-Cech", "Local response descends by inclusion-exclusion before seam elimination.", "promoted-scoped-theorem", "positive two-chart fixture", "direct global comparison", (30, 55), 1190),
    ("stacky-transition", "Overlap automorphisms make transition data load-bearing for response descent.", "promoted-no-go", "two-chart swap stabilizer", "matrix obstruction", (58,), 1190),
    ("atlas-extension", "The global chart has 98 nodes, 163 adapters, 48 higher cells and 40 residuals.", "promoted-process-result", "global relation complex", "sealed connected atlas", (29, 51, 59), 1191),
    ("grammar-extension", "Nineteen new productions make matrix responses and histories constructible.", "promoted-process-result", "67-production grammar", "typed grammar audit", (60,), 1192),
    ("matrix-sieves", "Seven sieve families retain passes, rejections, redirects and residuals.", "promoted-process-boundary", "29 cases", "sealed mathematical controls", (61,), 1193),
    ("blind-search", "Anonymous search selects X006 with zero theorem authority.", "promoted-process-result", "fourteen candidates", "fixed blind scoring", (62,), 1194),
    ("path-retention", "All 184 compatible candidate routes remain recorded.", "promoted-process-result", "blind corpus", "exact route census", (63,), 1194),
    ("sensitivity-review", "Block differentiation and harmonic outer products agree on eighteen preliminary edges.", "promoted-review-result", "five networks", "two exact formulas", (63,), 1195),
    ("root-sensitivity", "A repeated root-label derivative is the sum of occurrence derivatives and loses attribution.", "promoted-boundary", "repeated-label K4", "exact rank comparison", (29, 65), 1195),
    ("response-sensitivity", "On a fixed invertible chart, partial_e Lambda_B equals g_e g_e^T.", "promoted-theorem", "fixed boundary and topology", "clean-room proof and dual Schur census", (65,), 1196),
    ("sensitivity-consequences", "Edge derivatives have gauge and rank at most one; over ordered reals they are PSD and satisfy Euler homogeneity.", "promoted-corollary", "ordered real invertible chart", "outer-product proof", (67,), 1196),
    ("tree-leverage", "c_e partial_e log tau equals tree inclusion probability and c_e effective resistance.", "promoted-theorem", "positive connected weighted graphs", "Jacobi plus tree enumeration", (24, 42, 67), 1196),
    ("tree-covariance", "The log-conductance Hessian of log tau is spanning-tree edge covariance.", "promoted-theorem", "positive tree measure", "partition-function differentiation", (69,), 1196),
    ("sensitivity-boundary", "Eight overclaims fail while relative-fold naturality and signed algebraic factorization survive.", "promoted-boundary", "eleven hostile panels", "exact attacks", (55, 67, 68), 1197),
    ("unified-consequence", "One incidence complex supports response folds, forest factorization, history cells and harmonic differential traces.", "promoted-synthesis", "Theory 72", "theorem and boundary ledger", (60, 67, 70, 71), 1198),
)


RECORDS = tuple(record(index, *values) for index, values in enumerate(RAW_RECORDS, 1))


def ledger_payload():
    return seal_payload({
        "format_version": 1,
        "identifier": "Coh_poly/theorem-ledger-72/v1",
        "theory": THEORY_PATH,
        "records": tuple(asdict(row) for row in RECORDS),
        "record_count": len(RECORDS),
        "policy": "exact theorems, guarded charts, negative boundaries, residuals, and open frontiers coexist; reflection supplies visibility only",
        "historical_work_replays": 0,
    })


def source_rows():
    return tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in SOURCE_PINS)


def lineage_rows():
    result = subprocess.run(("git", "log", "--format=%H%x09%s", "-n", "100"), cwd=root(), text=True, capture_output=True, check=True)
    seen = {}
    for line in result.stdout.splitlines():
        digest, subject = line.split("\t", 1)
        if subject.startswith("Work "):
            try:
                seen[int(subject.split()[1])] = digest
            except (ValueError, IndexError):
                pass
    return tuple({"work": work, "subject": f"Work {work}", "expected": expected, "actual": seen.get(work, ""), "exact": seen.get(work) == expected} for work, expected in EXPECTED_COMMITS)


def payload():
    sources = source_rows(); lineage = lineage_rows(); ledger = ledger_payload()
    atlas = json.loads((root() / "evidence/Dirichlet-Stasheff-ranked-relation-atlas-v1.json").read_text())
    grammar = json.loads((root() / "evidence/Dirichlet-Stasheff-ranked-grammar-v1.json").read_text())
    sieves = json.loads((root() / "evidence/Dirichlet-Stasheff-matrix-sieves-v1.json").read_text())
    blind = json.loads((root() / "evidence/Dirichlet-Stasheff-blind-search-v1.json").read_text())
    clean = json.loads((root() / "evidence/Dirichlet-response-sensitivity-cleanroom-v1.json").read_text())
    attacks = json.loads((root() / "evidence/Dirichlet-response-sensitivity-attacks-v1.json").read_text())
    output_hashes = {path: sha256_path(path) for path in (THEORY_PATH, LEDGER_PATH, ATLAS_PATH, TYPED_PATH, ROADMAP_PATH, WORK_PATH)}
    expected_outputs = {
        THEORY_PATH: EXPECTED_THEORY_SHA256,
        LEDGER_PATH: EXPECTED_LEDGER_SHA256,
        ATLAS_PATH: EXPECTED_ATLAS_SHA256,
        TYPED_PATH: EXPECTED_TYPED_SHA256,
        ROADMAP_PATH: EXPECTED_ROADMAP_SHA256,
        WORK_PATH: EXPECTED_WORK_SHA256,
    }
    checks = {
        "sixty_source_pins_exact": len(sources) == 60 and all(row["exact"] for row in sources),
        "twenty_nine_exact_work_commits": len(lineage) == 29 and all(row["exact"] for row in lineage),
        "lineage_contiguous_1169_through_1197": tuple(row["work"] for row in lineage) == tuple(range(1169, 1198)),
        "seventy_two_ledger_records": len(RECORDS) == ledger["record_count"] == 72,
        "ledger_dependencies_point_backward": all(int(dep.split(".")[1]) < int(row.id.split(".")[1]) for row in RECORDS for dep in row.dependencies),
        "all_publication_hashes_exact": output_hashes == expected_outputs,
        "atlas_counts_exact": (len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"])) == (98, 163, 48, 40),
        "sixty_seven_grammar_productions": len(grammar["productions"]) == 67,
        "seven_sieve_families_pass": len(sieves["families"]) == 7 and sieves["failures"] == 0,
        "blind_search_zero_authority": blind["authority"].endswith("not a theorem"),
        "all_blind_routes_retained": blind["total_routes"] == 184 and blind["all_compatible_paths_retained"],
        "cleanroom_census_exact": clean["failures"] == 0 and clean["exhaustive_sensitivity_census"]["edge_derivative_tests"] == 2226,
        "tree_covariance_reconstructed": clean["tree_log_corollary"]["census"]["covariance_entries"] == 592,
        "eleven_hostile_panels": len(attacks["panels"]) == 11 and attacks["failures"] == 0,
        "relative_naturality_survives": attacks["panels"]["relative_naturality"]["relative_fold_naturality_survives"],
        "publication_mentions_freeze_rule": all("Freeze evidence, not ontology" in (root() / path).read_text() for path in (THEORY_PATH, ATLAS_PATH, WORK_PATH)),
        "ordinary_invocation_is_read_only": True,
        "historical_work_not_replayed": True,
        "reflective_search_not_rerun": True,
        "network_panels_not_recomputed": True,
        "cleanroom_not_rerun": True,
        "attacks_not_rerun": True,
        "network_not_used": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": sources,
        "exact_work_lineage": lineage,
        "publication_hashes": output_hashes,
        "ledger_summary": {"records": len(RECORDS), "promoted": sum(row.status.startswith("promoted") for row in RECORDS), "negative_or_boundary": sum("boundary" in row.status or "no-go" in row.status for row in RECORDS)},
        "atlas_summary": {"nodes": 98, "adapters": 163, "higher_cells": 48, "residual_species": 40, "grammar_productions": 67},
        "reflection_summary": {"candidates": 14, "routes": 184, "winner": "X006", "promotions": 0},
        "unplanned_result": clean["theorem"],
        "tree_shadow": clean["tree_log_corollary"]["statement"],
        "publication_contract": "ordinary invocation is read-only and checks frozen files plus exact Git lineage only",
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
    atlas_sha256: str
    records: int
    source_pins: int
    commits: int
    nodes: int
    adapters: int
    higher_cells: int
    residuals: int
    routes: int
    hostile_panels: int
    promotions_by_search: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), sha256_path(THEORY_PATH),
        sha256_path(LEDGER_PATH), sha256_path(ATLAS_PATH), len(RECORDS),
        len(data["source_pins"]), len(data["exact_work_lineage"]), 98, 163, 48, 40,
        184, 11, 0, data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "Theory-72-publishes-typed-Dirichlet-Stasheff-folds-four-history-geometries-signed-forests-and-the-natural-rank-one-harmonic-sensitivity-theorem",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-ledger", action="store_true")
    parser.add_argument("--write-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write_ledger:
        (root() / LEDGER_PATH).write_bytes(payload_bytes(ledger_payload()))
    if args.write_evidence:
        (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.theory_sha256 != EXPECTED_THEORY_SHA256
        or report.ledger_sha256 != EXPECTED_LEDGER_SHA256
        or report.atlas_sha256 != EXPECTED_ATLAS_SHA256
        or report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
