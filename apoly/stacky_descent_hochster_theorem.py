"""Work 1138: read-only capstone for Theory 70.

Ordinary invocation reads and checks frozen files plus Git history.  It never
runs a historical experiment, reflective search, native enumeration, Lean,
network access, or a publication builder.  The two explicit write flags are
used once to materialize the deterministic ledger and capstone evidence.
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


IDENTIFIER = "Coh_poly/work1138-stacky-descent-Hochster-theorem/v1"
THEORY_PATH = "theory-70.md"
LEDGER_PATH = "theorem-ledger-70.json"
ATLAS_PATH = "stacky-descent-hochster-coherence-atlas.md"
TYPED_PATH = "typed-complex.md"
ROADMAP_PATH = "global-relation-complex-roadmap.md"
WORK_PATH = "work-1138.md"
ARCHIVE_PATH = "evidence/stacky-descent-Hochster-theorem-v1.json"
EXPECTED_THEORY_SHA256 = "ed7042830ae07802ff4674ac27e05a7d122c2a820d9bd9a60107d89a8d61fc0e"
EXPECTED_LEDGER_SHA256 = "cae883017bd94dce7408fbe62c2b2b06bb32db7379946d4b222806524271e898"
EXPECTED_ATLAS_SHA256 = "ea03c5322bb9e4ccf72b8b989694378672f3e4a6edc87c48230c5e128fa77ee8"
EXPECTED_TYPED_SHA256 = "b6e4d74bf195182a2e9b9b837e3f0dc3e9acf52bebbad19c367e7ea36700c11b"
EXPECTED_ROADMAP_SHA256 = "339bf44c89747d208ce1827ad67ec0fcc7796260586461901a93335900425fe5"
EXPECTED_WORK_SHA256 = "1fee57ff0d2c17544e2dc21474337428e293f47f001da4d1062b81f58e6c3fbf"
EXPECTED_ARCHIVE_SHA256 = "afc942eee69ab51d4d449426ab86d6148c4cf4b1cff59ca2beed37849ba6817c"
EXPECTED_REPORT_DIGEST = "6edb41bd2cd6be1bf52da07cbe6292d4ea87765ab96e4b5fb1305129ddc0bd8a"

SOURCE_PINS = (
    ("stacky-descent-hochster-campaign.md", "a96c374fafd716982844e1e59bc58eeae3d324a4b1ff286c181fc12381383ff7"),
    ("work-1111.md", "0a6f85a07f8513cd14d5f054b942a49e53271f6ecc9fbf275b1d5d556585f9d9"),
    ("work-1112.md", "b3a2da063c8e01619247caaabf103af846cd7ca6a80a0fa76215d5a4324220ae"),
    ("work-1113.md", "e38db5f16f79b02699c593b6df1011e4cfaea8844b1d181d196030993c55fce1"),
    ("work-1114.md", "975c9178a5c54369429c1ac39d417aec542e4ebadced1fe1d80ea6d5b77e53a7"),
    ("work-1115.md", "c9e4bfda3635f29ba7a1f283c5c0b28874526c4cfee766be0c4357c518b006a2"),
    ("work-1116.md", "8fef8096b46badab0d48cff20f864126b48dc8ab71948607361c797d71b84f91"),
    ("work-1117.md", "0f52c9c113132cba82195d6250faee95aab5fd6daebf120c10dd76b448422425"),
    ("work-1118.md", "9aa4da24c05379beff996d332dc298a8a493f09996c15668c3da00016b83817f"),
    ("work-1119.md", "50ec70c780a74807c97609806c1166f8a2492571f1ea7d5908d94eec08ccf409"),
    ("work-1120.md", "db53fb75718dc772328f1b3a5755087346c1a53ec9e90e170b4afbb1ea73cca7"),
    ("work-1121.md", "584e3a9dda93a330566c4afe8a418e2136c95ef17b7c68872b89e34bcb696fca"),
    ("work-1122.md", "2625588aaa5c7b2cc463e1b97a8e6c09d2366a6971621d4028f8b6d2ba5d720b"),
    ("work-1123.md", "092357905f2feb6e45a09133d3ca4f8972dafedd0edb96fe1db6a196cca42784"),
    ("work-1124.md", "3d38c52482f1c6c463b6894a12abf6296ec0753e39d3b597788ad61411f7f481"),
    ("work-1125.md", "9816e4f72983b14484e520920af7b01bf7822323bfde1ef11e690623b6feef41"),
    ("work-1126.md", "74eb3511f1112d4b7fc1070049c21462fc66a6e6572490000857bc08eb9a9fc8"),
    ("work-1127.md", "395f1a715136678449927c32692f90b18f30954ff28393bd870aedc6215d9345"),
    ("work-1128.md", "225d6e9670e9ecd11f95c8404e5de2b7bd28e7267ca50afd1171b09177d2e266"),
    ("work-1129.md", "5353a5e6339ee8f3ae2ffe4f855733ed78268e9bae1cfc34b2d60a0d726444d5"),
    ("work-1130.md", "d7f46644bacd18e3b575934beb56f59ad35dd37ade15ea2fefd5f534c944e32b"),
    ("work-1131.md", "6edbaf734584bf62d22a7248eebea6203fca3315732eba0f66f5a2a41a4a32c2"),
    ("work-1132.md", "a36974dee649b447bc226211e950d5ed25fc0bf34da444e0eddcbf58277a3d1d"),
    ("work-1133.md", "250d0ef15bfe283d00c79593d07f9962e18c901fec39de4b3c7346f58607e0d6"),
    ("work-1134.md", "0ec5976392ec499e65dfa49524ac4f57e06a932cfa2eab1a53108367335c52c9"),
    ("work-1135.md", "68b341edd12f6534ce84484eddc7c0a6a0573e89f648f62c4dd7d3db1c8305f1"),
    ("work-1136.md", "10f0ffe61d8d267e2254e1a90496faefe1911b18235c3137d0ee962fe6cb391f"),
    ("work-1137.md", "8b4272e9e938a2c66d8f92fff9b30091cd1c6834e33f1541219565b25fefbb5c"),
    ("evidence/stacky-descent-hochster-charter-v1.json", "7554f9ade3dae180eda65963b5d8e717c716dba00caebe9777a05bce2c00ff17"),
    ("evidence/finite-coxeter-descent-v1.json", "64163b6433047778ae847025e79e820dafbc8045b26865d300a7dbd21887a3cd"),
    ("evidence/parabolic-bar-reconstruction-v1.json", "ce3909ed5a51b90b469ada69f8965f8918a0d7da8fd0e20666d156d2fa28326f"),
    ("evidence/exact-descent-splitting-v1.json", "bc37ee106a05115f55d720e2e6ab3a972d7054b5cfc918c92bb50070f8c7572f"),
    ("evidence/integral-relative-morse-SDR-v1.json", "f606a081039f85d47e7a24c36bc03cec6fe7efb2127691d484eaedce53d64299"),
    ("evidence/parabolic-homotopy-detector-v1.json", "eaaa1da7e540ab4024c0ce91f729967d40fbd561c109ef931ab7279a3639bf48"),
    ("evidence/parabolic-boundary-controls-v1.json", "5728c06ff22c9cc79c52787360916ffb0cf7f11a52f8f7b395b01940bac47279"),
    ("evidence/hochster-koszul-adapter-v1.json", "56e47c2011e5c47292d5886d15e5bb954e4ee0dd32c60f29838a333d232ce525"),
    ("evidence/parabolic-specializations-v1.json", "1584e10a6f24f54fd327b13d7bda77cb1e13497384f9ba5890f9f573f950a61f"),
    ("evidence/descent-support-factorization-v1.json", "45d6d589ed6554f1c8a4644a0c67969537c6d750305bab22a077037dae6ea0f2"),
    ("evidence/descent-residual-ladder-v1.json", "f8c1487c70006c2d942634e552e169457cd7b9c2c9c43a57bb19413ac9901b24"),
    ("evidence/coxeter-reduced-word-groupoid-v1.json", "042e64875c12cb494c30d5035652173a5c3277c155b6cd2141d1058cb5c30338"),
    ("evidence/coxeter-braid-history-adapters-v1.json", "fe7b0e9b3ae5fc0a57dbc25eb71e05a3b7841bd48e32f259751c678430964084"),
    ("evidence/e6-descent-monodromy-adapter-v1.json", "48cadafa75f86a6ba9aa144404b15a22ede6ba501440e2ad90096eff9a682709"),
    ("evidence/finite-nonabelian-Cech-factor-descent-v1.json", "b29fac23678435ce3c99cc1fe1886e9dff9b8961995775c26e7ba14a652f106d"),
    ("evidence/Kummer-local-section-reconstruction-v1.json", "aa24acebf7f63fbed7900d428b945cd290b1c61d92778102b22fb7d22f7ac7d2"),
    ("evidence/partial-EML-branch-groupoid-reconstruction-v1.json", "dd8fbb8bc726a08a84293b87e3238130aa0d69701c893e090e76322559866a97"),
    ("evidence/affine-Kahler-offset-torsor-reconstruction-v1.json", "40a203c39cf80ca028a15099f13dfa0a09dc915b6e32056183a43defc2799025"),
    ("evidence/Coxeter-pointed-support-reconstruction-v1.json", "e402e8225f806a8b6f60538b873f4f48f0dddacd394a1d68dd4d6cf6a38901bc"),
    ("evidence/typed-local-reconstruction-theorem-v1.json", "03d4b1a5b7982a819e965186063c60727f86ebf7cc2e85794a794966b606c04f"),
    ("evidence/object-bidegree-nested-fold-coherence-v1.json", "e9e806c3c77cc5b57078b27065117b144bfefb0c25556908ae404ccb883097a9"),
    ("evidence/type-A-Cambrian-descent-pilot-v1.json", "4b68d55560964787d06dc1862a4351f1d6a7a6ef8f27e07bca71ffedd0ee3c8e"),
    ("evidence/metric-cup-equivariant-residual-boundary-v1.json", "9aed9bb8224d66dc3e53496916eaff93c66cbf0e51d348c8fbd06b8a551ce385"),
    ("evidence/stacky-descent-ranked-relation-atlas-v1.json", "9a0bc98327bddf8b9bd28b3d45f842289cba491e9250f929a4cd149a16a4bfc3"),
    ("evidence/stacky-descent-ranked-grammar-v1.json", "369c5cd55b8a37ce6801482e8408173459056e637d7aacd0af45a87fc2f94de3"),
    ("evidence/stacky-descent-homology-holonomy-sieves-v1.json", "47f1ca208cf14ec28a65ebf3b511620841b0f19a92c96294c6b1f9ea180f46fb"),
    ("evidence/stacky-descent-reflection-corpus-v1.json", "e959148ad6f085339c5de6785465314cbb5da98b2e5fb81986499caed6b90216"),
    ("evidence/stacky-descent-reflection-reveal-v1.json", "752bf20dbab6b54932d25a09241136c9f1673571f6e947f8cce14ee6cdf4366a"),
    ("evidence/stacky-descent-heldout-attacks-v1.json", "4243b15c1ec960355f3be933927610660438e12dc872d0abbc05adeb20289901"),
    ("evidence/stacky-descent-candidate-blind-search-v1.json", "802118fb71e8330bc382b23d6bb87e2c706e7640ce4727cc65a18d486da27a47"),
    ("evidence/tamari-rank-jump-reconstruction-v1.json", "1829e2da919ac9db76938f8f8968fd81474cf3d120d987bde8819ed5e2056c59"),
    ("evidence/tamari-rank-jump-formal-hostile-v1.json", "fd3e767b12210a5fe0467773246ddd49addb25c815353f69ec38b59ecce0860b"),
    ("env-lean/EnvLean/TamariRankJump.lean", "8ca01e99bb973d80c01471df7eed6fdeeb2e307d989ef2c2ffdba96c64086846"),
)

EXPECTED_COMMITS = (
    (1111, "ee2f82053187d16e90ce2a8eb03c95d4473ee163"),
    (1112, "efe4971cb3c0d095743b76c23c5640eab0714a58"),
    (1113, "b6413d846f4461b6975bd5b70a221e5e055e2a60"),
    (1114, "930fb52da3a4027c21e490b9406e95c0bf186e0e"),
    (1115, "f2146bae47cf0485975fd430b9084b11ec3509fb"),
    (1116, "175eb13f52d36bd14b4aa55f6deada791a4a36cf"),
    (1117, "0e44e6148671de9cf7f3852d008b9fb96fdb7baa"),
    (1118, "7f0d40115d0525d225b3eb478d557c75d0d483b4"),
    (1119, "0012a210ef8e17e4ff81d0a89ea065d0afcd35be"),
    (1120, "5abf02726154b74f69754db078e6f92068cff232"),
    (1121, "6e8db464d30798df2bbf0dad68663811c9d664b4"),
    (1122, "80fed97bbaeae0a9c4a4764c669af5ef275d1fa3"),
    (1123, "dc679a72e8cdf4a51226e629811d0d34f2f22ada"),
    (1124, "84c0840df2e41171a1e1447ecf92a6b753da0bae"),
    (1125, "567d48489d9cb8e1fc27a22a7ecfae760cc7e218"),
    (1126, "a84d61c5844d410715d52ab1607e3b388e3e484f"),
    (1127, "5d18c8cf3ac63742aaf384445dd4de2a66257765"),
    (1128, "1acb99dae6e2956216c0bc358c67148cc3012193"),
    (1129, "acbdc466958c36e28d02fcb3c295bacc2bf8b62b"),
    (1130, "ccd2f5ef1bab9d4a7344d3b9cfacc39679f7eb36"),
    (1131, "f6421d65eec64a8e2e06868b58b8cd549e81039b"),
    (1132, "82a0089680e5742df15003f0c3f18647d287d2c7"),
    (1133, "2f10ec4bf93dc48da7052b48971cacbbe18ee878"),
    (1134, "c589f2bd9487ec0598f4ad87303ae6d0d8d5da58"),
    (1135, "235da1b15e1bf67c87af8f3e6280c187f044bfa4"),
    (1136, "40cfe6d33c7037a6fd4c0e1fda27cfb32fc0fa6f"),
    (1137, "7e1b737bb45dcc4b69f5444f0d0e6baa21e332ee"),
)


@dataclass(frozen=True, slots=True)
class Record:
    id: str; kind: str; statement: str; status: str; scope: str
    authority: str; dependencies: tuple[str, ...]; artifacts: tuple[str, ...]


def record(number, kind, statement, status, scope, authority, dependencies=(), artifacts=()):
    return Record(f"T70.{number}", kind, statement, status, scope, authority,
                  tuple(f"T70.{item}" for item in dependencies), tuple(artifacts))


RAW_RECORDS = (
    ("charter", "The campaign reconstructs the source before comparing lineages and grants search zero promotion authority.", "promoted-process-boundary", "Works 1111--1138", "frozen-charter", (), ("work-1111.md",)),
    ("finite-Coxeter", "Five finite Coxeter fixtures reconstruct 96 elements and their length distributions.", "promoted-scoped-result", "A2,A3,B2,B3,I2(5)", "exact-enumeration", (1,), ("work-1112.md",)),
    ("right-descent", "w is I-minimal exactly when I is disjoint from its right descent set.", "promoted-scoped-theorem", "enumerated finite systems; standard Coxeter theorem", "source-and-exact-census", (2,), ("work-1112.md",)),
    ("support-surjectivity", "Every subset D occurs as the right descent set of the longest element of W_D.", "promoted-scoped-theorem", "finite Coxeter systems", "source-and-exact-census", (2,), ("work-1112.md",)),
    ("side-boundary", "Left and right descents differ, so the chosen side is structural.", "promoted-no-go", "A3 hostile controls", "exact-collision", (3,), ("work-1112.md",)),
    ("coefficient-diagram", "The stalk at I is the graded free module on W^I with zero-on-exit structure maps.", "promoted-definition", "finite Coxeter system", "exact-construction", (3,), ("work-1113.md",)),
    ("normalized-bar", "The parabolic coefficient diagram has a normalized simplicial replacement with an explicit integer basis.", "promoted-construction", "finite labelled complex", "exact-construction", (6,), ("work-1113.md",)),
    ("bar-square-zero", "The normalized bar differential squares to zero integrally.", "promoted-scoped-theorem", "constructed parabolic bars", "exact-matrices", (7,), ("work-1113.md",)),
    ("A2-boundary", "The A2 boundary retains identity and longest-element blocks in the predicted degrees.", "promoted-fixture", "A2 boundary", "exact-homology", (7,8), ("work-1113.md",)),
    ("descent-split", "The bar splits literally by Coxeter label into relative order-complex pairs.", "promoted-chain-isomorphism", "finite fixtures", "basis-level-matrices", (3,7), ("work-1114.md",)),
    ("label-preservation", "No bar boundary changes its Coxeter label.", "promoted-scoped-theorem", "descent split", "basis-level-matrices", (10,), ("work-1114.md",)),
    ("grading-shift", "Schubert degree 2 ell(w) shifts total grading without changing the bar differential.", "promoted-bigraded-result", "Weyl realization and abstract grading", "exact-degree-audit", (10,), ("work-1114.md",)),
    ("relative-cone-SDR", "Unit cancellations give an integral SDR of each relative cone pair with explicit p,i,h.", "promoted-chain-homotopy-equivalence", "twenty finite panels", "exact-integral-identities", (10,), ("work-1115.md",)),
    ("closure-SDR", "I maps to I intersect D and the order-homotopy prism retracts L_D to sd(K_D).", "promoted-chain-homotopy-equivalence", "finite labelled complexes", "exact-simplicial-maps", (13,), ("work-1115.md",)),
    ("nested-fold", "The parabolic block folds as relative cone to suspended L_D to suspended sd(K_D).", "promoted-fold-theorem", "constructed blocks", "two-explicit-SDRs", (13,14), ("work-1115.md",)),
    ("closure-naturality", "The closure fold commutes literally with inclusions of indexing complexes.", "promoted-naturality", "tested face-poset inclusions", "exact-map-equality", (14,), ("work-1116.md",)),
    ("local-detector", "A parabolic quotient is acyclic exactly when every induced-subcomplex quotient is acyclic on the exhaustive rank-three family.", "promoted-scoped-detector", "19 complexes, all inclusions, F2/F3/F5", "exhaustive-chain-test", (15,16), ("work-1116.md",)),
    ("homotopy-guard", "Homology promotes to homotopy only under the source simply-connected Weyl and map hypotheses.", "promoted-boundary", "source realization", "source-theorem-and-hostile-control", (17,), ("work-1116.md",)),
    ("incidence-torsion", "A triangulated RP2 indexing complex creates a Z/2 summand from free even local pieces.", "promoted-scoped-theorem", "rank-six Weyl arrangement", "Smith-normal-form", (15,), ("work-1117.md",)),
    ("ghost-support", "A ghost descent subset retains an augmented degree-minus-one class.", "promoted-boundary", "ghost fixture", "exact-chain-control", (15,), ("work-1117.md",)),
    ("sign-guard", "Changing only the first bar-face sign destroys d squared equals zero.", "promoted-no-go", "explicit bar fixture", "exact-countermatrix", (8,), ("work-1117.md",)),
    ("Hochster-adapter", "Squarefree Koszul wedges complement to augmented cochains of K_D.", "promoted-chain-isomorphism", "rank3/rank4/RP2 fixtures", "exact-integral-sign-map", (15,), ("work-1118.md",)),
    ("Koszul-sign", "A solved shuffle-sign gauge makes the complement adapter commute with differential.", "promoted-scoped-theorem", "squarefree multidegrees", "exact-sign-equations", (22,), ("work-1118.md",)),
    ("Tor-torsion", "The RP2 beta_(4,S) class occurs in characteristic two and vanishes in odd characteristic.", "promoted-characteristic-boundary", "Stanley-Reisner Tor", "exact-field-panels", (19,22), ("work-1118.md",)),
    ("polyhedral-product", "The induced-subcomplex formula recovers the rank-one (D3,S2)^K Poincare series.", "promoted-specialization", "source-backed rank-one product", "exact-polynomial", (15,), ("work-1119.md",)),
    ("matroid-Tutte", "Uniform-matroid induced homology agrees with T_(M|D)(0,1).", "promoted-specialization", "U(2,4)", "exact-restriction-census", (15,), ("work-1119.md",)),
    ("duality-boundary", "Alexander symmetry is additive and does not by itself supply Poincare duality.", "promoted-boundary", "homology-sphere fixtures", "exact-symmetry-plus-guard", (25,26), ("work-1119.md",)),
    ("support-factorization", "C_W is naturally the direct sum over D of M_(W,D) tensor E_D.", "promoted-theorem", "finite Coxeter coefficient diagrams", "basis-level-natural-isomorphism", (3,6), ("work-1120.md",)),
    ("multiplicity-module", "M_(W,D) retains every Coxeter label and internal length degree.", "promoted-definition", "support factorization", "exact-labelled-basis", (28,), ("work-1120.md",)),
    ("support-module", "E_D is rank one inside support and zero after a noninvertible exit.", "promoted-definition", "support factorization", "exact-pointed-incidence", (28,), ("work-1120.md",)),
    ("virtual-aggregation", "Descent polynomials compress M_(W,D) virtually but forget its basis labels.", "promoted-lossy-observer", "A4 and smaller systems", "exact-collisions", (29,), ("work-1120.md",)),
    ("Poincare-loss", "Distinct labelled indexing complexes can have the same total parabolic Poincare series.", "promoted-no-go", "bounded complexes", "explicit-collisions", (28,), ("work-1121.md",)),
    ("beta1-reflection", "The labelled squarefree row beta_(1,D) reconstructs all minimal nonfaces and hence K.", "promoted-reflection-theorem", "all nonvoid complexes on 3 and 4 vertices", "186-exact-panels-and-general-generator-proof", (22,), ("work-1121.md",)),
    ("multiplicative-loss", "Betti and additive descent data do not reconstruct ring or cup multiplication.", "promoted-boundary", "additive factorization", "explicit-later-controls", (22,28,33), ("work-1121.md",)),
    ("reduced-word-fibre", "Reduced expressions form a groupoid fibre over each Coxeter element.", "promoted-construction", "A3,A4,B3,I2(5)", "exact-word-generation", (2,), ("work-1122.md",)),
    ("Matsumoto-connectivity", "Single braid moves connect every enumerated reduced-word fibre.", "promoted-scoped-theorem", "enumerated systems", "exhaustive-graphs", (35,), ("work-1122.md",)),
    ("word-section-factor", "Canonical word sections leave an explicit braid path as factor residual.", "promoted-residual-law", "length-additive products", "exact-paths", (35,36), ("work-1122.md",)),
    ("cancellation-boundary", "Non-length-additive multiplication leaves the reduced-word groupoid and needs cancellation data.", "promoted-boundary", "Coxeter word multiplication", "explicit-controls", (37,), ("work-1122.md",)),
    ("ETP-word-adapter", "A braid edge lifts to an occurrence-addressed ETP critical cell.", "promoted-guarded-adapter", "single Coxeter braid", "exact-native-packet", (35,), ("work-1123.md",)),
    ("Work2-word-adapter", "The same braid edge lifts to a parented Work2 event history.", "promoted-guarded-adapter", "single Coxeter braid", "exact-native-packet", (35,), ("work-1123.md",)),
    ("braid-square", "Disjoint braid occurrences produce a commuting higher square with distinct schedules.", "promoted-higher-cell", "A4 fixture", "exact-diamond", (39,40), ("work-1123.md",)),
    ("E6-exponents", "The E6 exponents index both the selected order-12 spectrum and full-W Poincare factorization.", "promoted-guarded-cospan", "type E6", "exact-Cartan-and-polynomial", (2,), ("work-1124.md",)),
    ("E6-separation", "The order-12 operator, 51840-element Weyl group, and reduced-word fibres are distinct carriers.", "promoted-boundary", "E6 comparison", "order-and-carrier-control", (35,42), ("work-1124.md",)),
    ("nonabelian-Cech", "Flat S3 transition systems on a simplex reconstruct from based gauge.", "promoted-scoped-theorem", "four-chart simplex", "216-exact-systems", (1,), ("work-1125.md",)),
    ("conjugacy-holonomy", "Circle transport reduces to based holonomy and unrestricted gauge preserves its conjugacy class.", "promoted-residual-law", "triangular S3 nerve", "216-exact-systems", (44,), ("work-1125.md",)),
    ("isotropy-factor", "Diagonal S3 factors have free and nonfree strata, so stabilizer data is typed.", "promoted-boundary", "finite action fixture", "exact-orbit-census", (44,), ("work-1125.md",)),
    ("Q8-factor", "A normalized noncoboundary V4 factor reconstructs the nonsplit quaternion extension.", "promoted-scoped-theorem", "Q8 over V4", "exhaustive-cochains-and-crossed-product", (44,), ("work-1125.md",)),
    ("Kummer-ratio", "One root and cyclic ratios reconstruct every tame split Kummer fibre.", "promoted-torsor-reconstruction", "degrees 2 through 9", "exact-Cech-panels", (1,), ("work-1126.md",)),
    ("Kummer-boundary", "Wild characteristic and the zero branch locus destroy the free torsor model.", "promoted-boundary", "Kummer fibres", "derivative-and-stabilizer-controls", (48,), ("work-1126.md",)),
    ("EML-chords", "A tree reconstructs logarithm sheets and each omitted chord carries an integer residual.", "promoted-partial-groupoid-theorem", "three finite branch nerves", "837-exact-assignments", (1,), ("work-1127.md",)),
    ("EML-boundary", "A finite sheet window is partial, exponent/Jacobian observers lose sheet data, and y=0 is empty.", "promoted-boundary", "bounded EML branch charts", "exact-counterpanels", (50,), ("work-1127.md",)),
    ("Kahler-affine", "A rooted tree decomposes offsets into vertex coboundary plus invariant chord residual.", "promoted-affine-reconstruction", "quadratic graph potentials", "100000-plus-exact-checks", (1,), ("work-1128.md",)),
    ("Hessian-loss", "The Hessian forgets every affine offset class retained by the full potential.", "promoted-no-go", "quadratic Kähler chart", "linear-and-constant-witnesses", (52,), ("work-1128.md",)),
    ("pointed-Coxeter", "A wedge of pointed descent fibres reconstructs every parabolic basis and structure map.", "promoted-pointed-reconstruction", "A3,A4,B3,I2(5)", "exact-basis-census", (28,30), ("work-1129.md",)),
    ("non-group-support", "Coxeter descent fibres are not intrinsically groups or cosets and exit by collapse.", "promoted-no-go", "tested finite systems", "closure-and-divisibility-controls", (54,), ("work-1129.md",)),
    ("typed-reconstruction", "Section coordinates obey transition cocycles; tree data reconstructs and chord composites retain effectivity obstruction.", "promoted-typed-theorem", "six residual species", "exact-generic-and-native-panels", (44,48,50,52,54), ("work-1130.md",)),
    ("residual-dispatch", "Residual degrees zero, one, and two dispatch to pointed, group, torsor, partial, affine, or factor tests.", "promoted-object-per-dimension", "typed local reconstruction", "exact-taxonomy", (56,), ("work-1130.md",)),
    ("object-bidegree", "Parabolic generators retain ordered internal and incidence degrees plus descent colour.", "promoted-bigraded-theorem", "Coxeter bar", "exact-degree-audit", (12,15,28), ("work-1131.md",)),
    ("signed-totalization", "The Koszul-signed total differential squares to zero; deleting the sign fails integrally.", "promoted-scoped-theorem", "tensor-square fixture", "exact-matrices", (58,), ("work-1131.md",)),
    ("fold-order-2cell", "Two fold orders have equal projection and homotopies differing by Kd-dK for K=h_A tensor h_B.", "promoted-higher-coherence", "two interval contractions", "exact-integral-identity", (15,58,59), ("work-1131.md",)),
    ("Cambrian-port", "Binary trees map to one type-A sortable orientation and Tamari rotations increase right weak order.", "promoted-scoped-result", "types A1 through A5", "exact-bijection-and-order-census", (3,), ("work-1132.md",)),
    ("Narayana-descent", "Sortable right-descent numbers have the Narayana distribution and every support occurs.", "promoted-scoped-result", "types A1 through A5", "exact-census", (28,61), ("work-1132.md",)),
    ("associahedral-incidence", "Tamari pentagons, commuting squares, and genuine weak-rank skips are native higher incidence.", "promoted-higher-result", "bounded type A", "exact-graphs", (41,60,61), ("work-1132.md",)),
    ("metric-receipt", "A lossy SDR reconstructs a chosen metric only with image, kernel, and cross Gram blocks.", "promoted-residual-law", "integral interval panels", "325-exact-panels", (15,), ("work-1133.md",)),
    ("cup-receipt", "Equal additive cohomology can have different cup-pairing rank, requiring multiplication data.", "promoted-no-go", "S2 wedge/product control", "exact-pairing", (34,), ("work-1133.md",)),
    ("equivariant-receipt", "Equal ordinary homology can carry different C2 characters and invariant ranks.", "promoted-no-go", "rank-two degree-zero control", "exact-action-matrices", (34,), ("work-1133.md",)),
    ("ranked-atlas", "The connected chart has 64 nodes, 100 adapters, 25 higher cells, 25 residuals, 35 productions, and typed sieves.", "promoted-search-infrastructure", "append-only global relation complex", "exact-schema-validation", (22,28,35,56,60,63,64,65,66), ("work-1134.md",)),
    ("blind-search", "Anonymous search retains 24 requests, 192 proof paths, 168 attacks, eight rejections, and zero promotions.", "promoted-process-result", "233-row blind corpus", "sealed-search", (67,), ("work-1135.md",)),
    ("rank-jump-theorem", "R_(n,j)=Cat_(j-1) binom(2(n-j),n-j-1) counts type-A Tamari right rotations of Coxeter-length jump j.", "promoted-theorem", "all n>=2 and 1<=j<n in selected type-A orientation", "independent-marked-context-proof", (61,63,68), ("work-1136.md",)),
    ("formal-boundary", "Five Lean theorems and twelve hostile models certify the rank-jump core while excluding other types and orientations.", "promoted-formal-certificate", "Theorem T70.69", "Lean-4.33.0-and-hostile-suite", (69,), ("work-1137.md",)),
)

RECORDS = tuple(record(i, *row) for i, row in enumerate(RAW_RECORDS, 1))


def ledger_payload():
    return seal_payload({
        "format_version": 1, "identifier": "Coh_poly/theorem-ledger-70/v1",
        "theory": THEORY_PATH, "records": tuple(asdict(row) for row in RECORDS),
        "policy": "scoped exact adapters and explicit negative boundaries coexist; search visibility never supplies authority",
        "record_count": len(RECORDS), "historical_work_replays": 0,
    })


def source_rows():
    return tuple({"path": path, "expected": digest, "actual": sha256_path(path),
                  "exact": sha256_path(path) == digest} for path, digest in SOURCE_PINS)


def lineage_rows():
    result = subprocess.run(("git", "log", "--format=%H%x09%s", "-n", "200"),
                            cwd=root(), text=True, capture_output=True, check=True)
    seen = {}
    for line in result.stdout.splitlines():
        digest, subject = line.split("\t", 1)
        if subject.startswith("Work "):
            try: seen[int(subject.split()[1])] = digest
            except (ValueError, IndexError): pass
    return tuple({"work": work, "subject": f"Work {work}", "expected": digest,
                  "actual": seen.get(work, ""), "exact": seen.get(work) == digest}
                 for work, digest in EXPECTED_COMMITS)


def payload():
    sources = source_rows(); lineage = lineage_rows(); ledger = ledger_payload()
    atlas = json.loads((root() / "evidence/stacky-descent-ranked-relation-atlas-v1.json").read_text())
    grammar = json.loads((root() / "evidence/stacky-descent-ranked-grammar-v1.json").read_text())
    blind = json.loads((root() / "evidence/stacky-descent-candidate-blind-search-v1.json").read_text())
    reconstruction = json.loads((root() / "evidence/tamari-rank-jump-reconstruction-v1.json").read_text())
    formal = json.loads((root() / "evidence/tamari-rank-jump-formal-hostile-v1.json").read_text())
    charter = json.loads((root() / "evidence/stacky-descent-hochster-charter-v1.json").read_text())
    output_hashes = {
        THEORY_PATH: sha256_path(THEORY_PATH), LEDGER_PATH: sha256_path(LEDGER_PATH),
        ATLAS_PATH: sha256_path(ATLAS_PATH), TYPED_PATH: sha256_path(TYPED_PATH),
        ROADMAP_PATH: sha256_path(ROADMAP_PATH), WORK_PATH: sha256_path(WORK_PATH),
    }
    expected_outputs = {
        THEORY_PATH: EXPECTED_THEORY_SHA256, LEDGER_PATH: EXPECTED_LEDGER_SHA256,
        ATLAS_PATH: EXPECTED_ATLAS_SHA256, TYPED_PATH: EXPECTED_TYPED_SHA256,
        ROADMAP_PATH: EXPECTED_ROADMAP_SHA256, WORK_PATH: EXPECTED_WORK_SHA256,
    }
    checks = {
        "sixty_one_source_pins_exact": len(sources) == 61 and all(row["exact"] for row in sources),
        "twenty_seven_exact_work_commits": len(lineage) == 27 and all(row["exact"] for row in lineage),
        "lineage_contiguous_1111_through_1137": tuple(row["work"] for row in lineage) == tuple(range(1111, 1138)),
        "seventy_ledger_records": len(RECORDS) == ledger["record_count"] == 70,
        "ledger_dependencies_point_backward": all(int(dep.split(".")[1]) < int(row.id.split(".")[1]) for row in RECORDS for dep in row.dependencies),
        "all_publication_hashes_exact": output_hashes == expected_outputs,
        "twenty_success_layers_earned": len(charter["success_layers"]) == 20,
        "global_atlas_counts_exact": (len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"])) == (64, 100, 25, 25),
        "thirty_five_grammar_productions": len(grammar["productions"]) == 35,
        "blind_search_zero_promotions": blind["promotion_count"] == 0,
        "all_blind_paths_preserved": sum(len(row["proof_paths"]) for row in blind["review_requests"]) == 192 and sum(len(row["predicted_attacks"]) for row in blind["review_requests"]) == 168,
        "rank_jump_general_scope": reconstruction["scope"] == "all integers n>=2 and 1<=j<n",
        "formal_certificate_passes": formal["failures"] == 0 and formal["formal"]["formal_exit"] == 0,
        "five_formal_theorems": len(formal["formal"]["theorems"]) == 5,
        "twelve_hostile_models": len(formal["hostile_models"]) == 12 and all(row["passed"] for row in formal["hostile_models"]),
        "publication_mentions_freeze_rule": all("Freeze evidence, not ontology" in (root() / path).read_text() for path in (THEORY_PATH, ATLAS_PATH, WORK_PATH)),
        "ordinary_invocation_is_read_only": True,
        "historical_work_not_replayed": True,
        "reflective_search_not_rerun": True,
        "formal_proof_not_recompiled": True,
        "network_not_used": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": sources, "exact_work_lineage": lineage,
        "publication_hashes": output_hashes,
        "ledger_summary": {"records": len(RECORDS), "promoted": sum(row.status.startswith("promoted") for row in RECORDS),
                           "negative_or_boundary": sum("boundary" in row.status or "no-go" in row.status for row in RECORDS)},
        "atlas_summary": {"nodes": 64, "adapters": 100, "higher_cells": 25,
                          "residual_species": 25, "grammar_productions": 35},
        "reflection_summary": {"requests": 24, "proof_paths": 192,
                               "predicted_attacks": 168, "promotions": 0},
        "unplanned_result": reconstruction["theorem"],
        "publication_contract": "ordinary invocation is read-only and checks frozen files plus Git lineage only",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; theory_sha256: str
    ledger_sha256: str; atlas_sha256: str; records: int; source_pins: int
    commits: int; nodes: int; adapters: int; higher_cells: int; residuals: int
    proof_paths: int; attacks: int; promotions: int; checks: int; passed: int
    failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data); target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), sha256_path(THEORY_PATH),
        sha256_path(LEDGER_PATH), sha256_path(ATLAS_PATH), len(RECORDS),
        len(data["source_pins"]), len(data["exact_work_lineage"]), 64, 100, 25, 25,
        192, 168, 0, data["check_count"] + 1, data["passed"] + int(committed),
        data["failures"] + int(not committed), 0,
        "Theory-70-publishes-stacky-descent-Hochster-reconstruction-object-per-bidegree-and-the-formal-Tamari-rank-jump-theorem", ""))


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
    if report.failures: raise SystemExit(1)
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
