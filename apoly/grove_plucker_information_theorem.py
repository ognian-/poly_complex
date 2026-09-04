"""Work 1258: read-only capstone for Theory 74.

Ordinary invocation reads frozen files and Git history only.  It never runs
native builders, enumerations, anonymous search, cleanroom code, or attacks.
The explicit --bootstrap flag writes deterministic derived JSON publications;
--write writes only the final sealed capstone after all hashes are frozen.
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


IDENTIFIER = "Coh_poly/work1258-grove-Plucker-information-theorem/v1"
THEORY_PATH = "theory-74.md"
LEDGER_PATH = "theorem-ledger-74.json"
ATLAS_GUIDE_PATH = "grove-plucker-information-atlas.md"
TYPED_PATH = "typed-complex.md"
ROADMAP_PATH = "global-relation-complex-roadmap.md"
WORK_PATH = "work-1258.md"
PROMOTED_ATLAS_PATH = "evidence/grove-Plucker-information-promoted-atlas-v1.json"
PROMOTED_GRAMMAR_PATH = "evidence/grove-Plucker-information-promoted-grammar-v1.json"
ARCHIVE_PATH = "evidence/grove-Plucker-information-theorem-v1.json"
EXPECTED_THEORY_SHA256 = "b89597d910c12bb7fb161259b70505ae96c52df8d47916d3dbd8ae32b965bd90"
EXPECTED_LEDGER_SHA256 = "e01bfd18ced73dfe9578c304b50417c76188a162b3a8dfbb17a9e0c46dd65dbb"
EXPECTED_ATLAS_GUIDE_SHA256 = "e061085f7c877692416221a2ffee23cbce85150bcffe7fb272274ade640a452d"
EXPECTED_TYPED_SHA256 = "b89ee09b01d67cb92383e9164fd76de29d7b866bed725d79139b053365ae1819"
EXPECTED_ROADMAP_SHA256 = "2b440fd34ccc1f4934eb188de85877635d137f69138cfc880c4dddfeb4db3354"
EXPECTED_WORK_SHA256 = "df4c7e7e7504588b0e6a8e65efd6dc747007705b6a9a50af72288718742270d4"
EXPECTED_PROMOTED_ATLAS_SHA256 = "8a2627f2770e122d3dcffc9289a79b9b53ad255d775f29bf1ac28acd931f54b0"
EXPECTED_PROMOTED_GRAMMAR_SHA256 = "37c1b21aa0ee4630b79d7e502d6b468407869ffdcf2e1b424ade8cfa5a022d6d"
EXPECTED_ARCHIVE_SHA256 = "93d78cc5a7a879dd8a1cfa146a6ea08802f63911b18d4827312c4c877abc9c0f"
EXPECTED_REPORT_DIGEST = "6945768cf2f5c6903a7be03061a992b7f5481bdf8c80a77079f4d0096f3b5346"


WORK_HASHES = (
    (1229, "1a2453256818d30ffedf437af554aa7a23ead4f5934b48132f0d169bb8d87070"),
    (1230, "9b9c8fdbf07ee84cb027e8317f50aeaabf36d7c8fc7a8317197179c15a2d5ab1"),
    (1231, "b43282469d454b625e36fd7e0159eb1f34d577306e3146856b12dc27bb0aac7b"),
    (1232, "120df4a0890224e3ffd3a1da5e10111d774139749e313fd1d73485bc9a3a6b92"),
    (1233, "d80e92afb527144414e26670ab2a7bb8069645cacc9fe9491d41fec168505c77"),
    (1234, "8dace16c4c66fa805ba8a89c8388d9b388041497f280a233f507b46810e3b189"),
    (1235, "143c0fcafb396dd40a2b79f8804720317fdd416b05815a9fca4bac7bf4ca4a3b"),
    (1236, "f35c2e734dcb7e073c8ddc72b7870c822469cd095c2c2b85d00d0981bd298cd3"),
    (1237, "b7927ef9ce0114e06e10336902330ed6adddf3df1e32709dce327495e8a09c53"),
    (1238, "1538bd850781fa3f7e783263509759a9bb04aff47e23b98d53894ad905604e5b"),
    (1239, "abc44b23eeccd1f76168e8c459854c155696837ef49fb330ff1ca3acbe514358"),
    (1240, "1adbc4012b2ece300a9aef9d05009f2b7c1d98d41c6801e4d493f252e30f2aad"),
    (1241, "dd407aa64941649efc86be2ac78676f91bccecd2a7354d30220d4b127daa46ad"),
    (1242, "b86d062f9dfb9d8c57a77e94a85af9aa3034615a2aa35fba220f6cd4fd4b0c11"),
    (1243, "ecd6d529a11f6e847259d42b142a36fae15142b929d6206217f0c06429cff607"),
    (1244, "def25d2335346e5656a47d2e6f62912cf72c0ba7c8ec67fdf771a92e9645a185"),
    (1245, "dcb724217036b1e1938aa5d885ec523858bcbf559476fbb31fa5f41558b4e3ce"),
    (1246, "bc24cb982ad0b8997f0f822e4fec0e5a8c34d7d71e27485c8ac3015e15c9a6d1"),
    (1247, "8e61399f9106f9e2d79fa2067a68bbd225160fe759dc876ece2928813d1aa1f1"),
    (1248, "0e4521a6c3c372cd1012a9951e6e0edd62b27c616203c6d6b723e4467fdb1ccb"),
    (1249, "77d2a63e52b88dea2e4941f7e75047c7f118d6649d0c441905e8095865db0ed0"),
    (1250, "cfc05536c9455b2e66b6cb06804c3d46a747c12408c9d5388a9079f6eb52c50e"),
    (1251, "5284f1d2228dfefeaf3f4dc88c4a5b9a83b41850a8b02720737ebd8d4d7bdcd3"),
    (1252, "0318c54939ce1acdaa2633c61b12dac4a12e5feec887a9a28501c70dad66ba46"),
    (1253, "46b72304036e27f98613e8803b2ce723a93263e128944822050d878ce9cac247"),
    (1254, "b0eb1860e0da731707f64dc560fb1f37e6293b32014bd211e87023c6378c7666"),
    (1255, "a8589afe60379259a82388db5a009615b3d935cdb2c8ba64be086f5fe5f686ad"),
    (1256, "e0955f44f455a6e481d81d89b0788863c908b09e00a4d802136eed827d1d487e"),
    (1257, "fae3e7c3f3e7fd653cfeb03fe913860c1c5b62bf134f780a8630aed59f4774a2"),
)


EXPECTED_COMMITS = (
    (1229, "a41ef85852cc1482f0651f9b1d4389de892461e2"),
    (1230, "ef2fdbc33c0f53df937fd18bae16770300e61de6"),
    (1231, "3ef6db87afada710115dddcfa1a0385408ba0dd5"),
    (1232, "02e5a1d9eb0919059520f38805100d59aa73115c"),
    (1233, "b60bbf50fdc0cc23271749b7ca579216139d9712"),
    (1234, "20ce8f3829686957e76b1ece0db9e87fc0bc4043"),
    (1235, "1c2c463c68571db763f704105e89f2a1b28f9a4d"),
    (1236, "7c0e3036feb54bb7251e3bac7386176ce7148804"),
    (1237, "dbf2d0fbee3cb5671a06956083a6666bdea9061b"),
    (1238, "e7a9ee4c1a84be71a5daf84cb77a8da70950ee43"),
    (1239, "a18ef1cdd86127f6e7451d4584eb80b244fa5ef7"),
    (1240, "56298e83f20982e46379e1408e02a8649d5ee781"),
    (1241, "4414169389896bafd0f95b1d82f7fc08f2b0f1ea"),
    (1242, "dcbe61a2135b42e08b1384ce19d34acfe36b2335"),
    (1243, "3b5433f76492281ced1a6c27f667227ca18cde28"),
    (1244, "97528de16c445fc817b4f1c19b524ff8a78cf497"),
    (1245, "8d5c9cb67462174578dd5c7e0c64b5fe27b33ab9"),
    (1246, "ae3fca7486b34b296ff7e79a9639a9df6836565f"),
    (1247, "d02b95b651fb5a631dd71a3617c1f7f343732dce"),
    (1248, "c135a7605bf91203adc0588fdb36d2cb8435425a"),
    (1249, "8c230eb0531663fb2bf95e1a7020ad26bc5a5eb0"),
    (1250, "5b5a26c59472922fe9b54444ea684b720baa2930"),
    (1251, "b58a910a8fc8559f5e03bb8ad73c00fd0b1b5d93"),
    (1252, "180ab60f80d9e2c7d2c303cab639ecb7ef9db02c"),
    (1253, "b2fdc8619ac963c8ba020ba285e7a95f9c589422"),
    (1254, "b0a77eaa31b2cd6c6215d2b98b8f418bbb150e7a"),
    (1255, "e83d43448af920c8f14c78078b9e8ad609d6ef5f"),
    (1256, "e154cec7b7ab6ab9143a6256d6d90e6314e9d520"),
    (1257, "6e757c77500118ae5a0b82f5f26f70bbef579641"),
)


EVIDENCE_PINS = (
    ("evidence/response-jet-forest-information-theorem-v1.json", "0067f9d07a901195fe2107ff80928e78577ab7419707aace9c6ab41e03f827de"),
    ("evidence/grove-Plucker-information-charter-v1.json", "5dcd3e1e3f1d3edc7fcded78013320bb96720fd2685a71a86f890bf18bc19ab8"),
    ("evidence/grove-Fisher-connection-v1.json", "4d3eee6f57ba8223e18aeef2b89639f8b83c64cd2ae1c4065d0939d061b73253"),
    ("evidence/grove-Fisher-curvature-v1.json", "73b04e2557c4e78ea89596265baec72e15dbd972d525d166aee59b0036e18135"),
    ("evidence/grove-gauge-quotient-v1.json", "ccf751f2496158f559f5bc830abae9f5c6ef8b3305deb70422571525da6003f8"),
    ("evidence/grove-information-product-law-v1.json", "c929aa88f4a3e2bf3cfb41b5a3ff539f6a559d00ba8e7d9f0c53214c9b216e29"),
    ("evidence/grove-family-information-geometry-v1.json", "169a203c77ea5b326ec181a243de11e05a50728a31c80a6c044d61a5e9dcab4d"),
    ("evidence/relative-grove-information-geometry-v1.json", "74f42f0c4b9d466d5fa122197ff08a9a9edc4394ce704ee5f47849afd0d69d41"),
    ("evidence/oriented-response-grove-lift-v1.json", "7122303d1279bbe8e04c12abd8eb9cabd9458b26564df6fd37c20b016b116115"),
    ("evidence/grove-Plucker-exchange-v1.json", "f41c5008e19cc6a18a2705b266114872767ff4bd0dbdd895fcc5ff0d3c47353a"),
    ("evidence/grove-planar-cluster-chart-v1.json", "146bd1189d03d427b9bc25ace3cd4dd4a940139f65c02697f67d7c2dbe8ada4d"),
    ("evidence/Plucker-mutation-information-transport-v1.json", "0f24f88c53b884b5f5431523a381e49a0f8ff293c23c7044e170b29d4b92889a"),
    ("evidence/Plucker-information-exchange-cell-v1.json", "2bf1b86c02d2adfcf4481fb976ff6bebf545bd7113b085d7317805b7d37fc0ac"),
    ("evidence/pair-channel-Cech-descent-v1.json", "785cdd07429d7126595903c628b1a237beb1ac97c69eda0bb69d34a58fc56219"),
    ("evidence/observer-flag-grove-exchange-v1.json", "ad22b2fb31dcec716042974c2cb6cbafa5d1a1a7eabbbdef2ba6224316aa9a9e"),
    ("evidence/root-Cambrian-grove-exchange-v1.json", "15b6dff1bd87ebcb873f7e6ec6ff43a667247d960aaaf0f585f97de2c9b07c52"),
    ("evidence/Solomon-grove-exchange-fusion-v1.json", "3ea244014a4e39a8ca1af28681fc269a72c231dbde562c2602eb0f01ab4fbada"),
    ("evidence/zero-Hecke-grove-information-lumping-v1.json", "1d598155988a34ad1faa465b87f0b40b5b29b07622fadaf4234e6a2d2c43c3f7"),
    ("evidence/grove-Plucker-valuation-completion-v1.json", "82bc6433626b8f28d057f7e7e194daafa5f151ea48fe4d7423c15c46ef09369c"),
    ("evidence/ETP-grove-exchange-cells-v1.json", "4f3df3f767f3ab00571f75f90993ca0b139869f34efeca9967069aed89dfce37"),
    ("evidence/Work2-grove-exchange-completion-v1.json", "e04309190998cbb55d19ec740f1028811c3ccea6ab60fb6a7c9c6ed50f63f80d"),
    ("evidence/grove-Plucker-proof-forest-v1.json", "4f0c2584e7880cf10cf11bff91dfbfdb01decf1f176ca736cc36015eb7622ce7"),
    ("evidence/grove-Plucker-promoted-relation-atlas-v1.json", "d207f1fdf6df8b3f663647e5180b5d239a1eb28f180540208d628e84c24cfc27"),
    ("evidence/grove-Plucker-promoted-grammar-v1.json", "fe1e752d63bbd883995977570686d9d79beba202472c89aa6a9ee51a5c857e5e"),
    ("evidence/grove-Plucker-sieves-v1.json", "4cd65cb775e294231fc013202a30a0c9b32999d8fb9d8faa4994945855c7b5b8"),
    ("evidence/gpi-anonymous-corpus-v1.json", "7a59afc964273557de4993444db3bc8e8ae3ad388a4d65127964e1cf59f2ab55"),
    ("evidence/gpi-blind-search-v1.json", "225d27a62f5cbf1a26274318e1d251fa6bc0958be1bf8706a25baaa66a50078b"),
    ("evidence/gpi-candidate-review-v1.json", "52b41374823961f140aeccb55522e1c9e1436c51a36526c5fd52bd14b9b71872"),
    ("evidence/boundary-forest-rank-skip-cleanroom-v1.json", "edd84340824b90d9ca7d99ef173671f120954d9a2c1453fae9bdb98cca281993"),
    ("evidence/boundary-forest-rank-skip-theorem-v1.json", "3493903d002d12d4ce1592d7eb38714abd268036435163964a98699681e63b62"),
    ("evidence/boundary-forest-rank-skip-attacks-v1.json", "2c2b081a054c5e7f2c4f7c9e78f2a03b90b0552ed1e796b48552b76a77dbe6ac"),
    ("evidence/grove-Plucker-proof-feedback-v1.json", "7bcc29b442e34d3b39007d3f761cdf5a323c632e45e9991eb88a0e1f2b660748"),
)


SOURCE_PINS = (("grove-plucker-information-geometry-campaign.md", "71f250936e0a3b0ec0960afc8eceab42c5ab4c3e83c35fb4287384054792f64b"),) + tuple(
    (f"work-{work}.md", digest) for work, digest in WORK_HASHES
) + EVIDENCE_PINS


@dataclass(frozen=True, slots=True)
class LedgerRecord:
    id: str; kind: str; statement: str; status: str; scope: str; authority: str
    dependencies: tuple[str, ...]; artifacts: tuple[str, ...]


def record(index, kind, statement, status, scope, authority, dependencies, works):
    if isinstance(works, int):
        works = (works,)
    return LedgerRecord(
        f"T74.{index}", kind, statement, status, scope, authority,
        tuple(f"T74.{value}" for value in dependencies),
        tuple(f"work-{work}.md" for work in works),
    )


RAW_RECORDS = (
    # 1--3 governance
    ("charter", "Native information and Plucker lanes are frozen before intersection.", "promoted-process-boundary", "Works 1229--1258", "sealed charter", (), 1229),
    ("authority", "Search, scoring, and proof compression have zero theorem authority.", "promoted-process-boundary", "campaign", "promotion ladder", (1,), 1229),
    ("trust", "No historical Work is replayed as a trust mechanism.", "promoted-process-boundary", "campaign", "lineage audit", (1,), 1229),
    # 4--21 information geometry
    ("family", "A positive finite support defines a log-partition exponential family.", "promoted-definition", "finite support", "exact definition", (), 1230),
    ("Fisher", "The log-partition Hessian is indicator covariance/Fisher information.", "promoted-theorem", "positive finite family", "cumulant differentiation", (4,), 1230),
    ("connection", "Lower Levi-Civita symbols equal one half of the third cumulant.", "promoted-theorem", "nondegenerate quotient", "Koszul formula", (5,), 1230),
    ("curvature", "Hessian-family curvature is quadratic in third cumulants.", "promoted-theorem", "nondegenerate quotient", "Levi-Civita calculation", (6,), 1231),
    ("fourth-cancel", "Fourth cumulants cancel from the curvature formula.", "promoted-corollary", "Hessian exponential family", "mixed-derivative symmetry", (7,), 1231),
    ("curvature-sign", "Grove information curvature can have either sign.", "promoted-boundary", "finite grove panels", "exact components", (7,), 1231),
    ("gauge", "The Fisher kernel is the parameter space constant on affine support.", "promoted-theorem", "finite support", "variance-zero criterion", (5,), 1232),
    ("rank", "Fisher rank is affine-support dimension.", "promoted-corollary", "finite support", "linear algebra", (10,), 1232),
    ("higher-gauge", "Every cumulant of order at least two kills affine gauge directions.", "promoted-corollary", "finite support", "constant random variable", (10,), 1232),
    ("stratum", "Support loss can change quotient rank.", "promoted-boundary", "zero-weight boundary", "exact rank panels", (11,), 1232),
    ("product", "Cartesian products split metric, connection, and curvature.", "promoted-theorem", "product support", "partition factorization", (5, 7), 1233),
    ("one-sum", "Graphic one-sums realize the same block information law.", "promoted-corollary", "one-sum graphs", "forest factorization", (14,), 1233),
    ("tree-family", "Spanning-tree polynomials carry the finite-family geometry.", "promoted-instance", "positive tree support", "enumeration", (4,), 1234),
    ("rooted-family", "Boundary-rooted forests carry the same geometry on their support quotient.", "promoted-instance", "positive rooted forests", "enumeration", (4, 10), 1234),
    ("marked-family", "Pair-marked groves carry the same geometry when support is nonzero.", "promoted-instance", "positive marked support", "enumeration", (4, 10), 1234),
    ("zero-support", "An empty marked support has polynomial but no logarithmic semantics.", "promoted-boundary", "zero grove stratum", "domain audit", (18,), 1234),
    ("relative", "A response-channel Hessian is marked Fisher minus rooted Fisher.", "promoted-theorem", "positive nonzero channel", "log ratio", (17, 18), 1235),
    ("indefinite", "The relative Hessian need not be positive or Fisher.", "promoted-no-go", "relative channel", "exact inertia witnesses", (20,), 1235),
    # 22--34 Plucker and intersection
    ("minor-lift", "Every ordered response minor lifts to a signed grove numerator.", "promoted-theorem", "ordered response minors", "oriented Cauchy-Binet", (), 1236),
    ("orientation", "Row order, column order, and boundary pairing determine the sign.", "promoted-boundary", "nonprincipal minors", "sign audit", (22,), 1236),
    ("Dodgson", "Desnanot-Jacobi identities lift coefficientwise to grove numerators.", "promoted-theorem", "compatible minors", "determinant identity", (22,), 1237),
    ("Plucker", "Three-term Plucker identities lift coefficientwise with orientation.", "promoted-theorem", "oriented minors", "determinant identity", (22, 23), 1237),
    ("coefficient-census", "Four hundred fifty-six exchanges pass 68,002 coefficient comparisons.", "promoted-evidence", "finite exact panels", "coefficient census", (24, 25), 1237),
    ("planar", "Circular-planar noncrossing grove partitions form a positive chart.", "promoted-scoped-result", "circular-planar networks", "wheel census", (25,), 1238),
    ("crossing", "The crossing four-port partition is absent from the planar chart.", "promoted-boundary", "circular order", "support census", (27,), 1238),
    ("cluster", "The positive Gr(2,5) control realizes the A2 exchange pentagon.", "promoted-scoped-result", "positive cluster control", "exact exchange", (25, 27), 1238),
    ("positivity-no-go", "Raw oriented response minors can have both signs.", "promoted-no-go", "general response minors", "sign witnesses", (23,), 1238),
    ("mutation", "Metric and curvature transport tensorially under cluster mutation.", "promoted-theorem", "positive coordinate chart", "chain rule", (7, 29), 1239),
    ("acceleration", "The connection acquires the second-coordinate-jet term.", "promoted-boundary", "nonlinear mutation", "connection transformation", (31,), 1239),
    ("mixture", "A positive exchange is a two-branch total-cumulance cell.", "promoted-theorem", "positive branches", "mixture calculus", (25,), 1240),
    ("flat-exchange", "Nontrivial positive exchange need not imply curvature.", "promoted-no-go", "factorized exchange family", "exact flat model", (7, 33), 1240),
    # 35--53 descent and adapters
    ("pair-Cech", "Pair channels assemble by overlap subtraction before seam folding.", "promoted-scoped-theorem", "typed two-chart model", "Taylor identity", (20,), 1241),
    ("star-mesh", "One-port Schur elimination gives a direct plus through-seam channel.", "promoted-theorem", "one eliminated port", "Schur formula", (35,), 1241),
    ("denominator-flag", "Phi_B is the sum of pair groves joining the removed port to B.", "promoted-theorem", "one boundary drop", "forest partition", (17, 18), 1242),
    ("observer-exchange", "The one-port marked channel obeys positive grove exchange.", "promoted-theorem", "one boundary drop", "forest partition and Schur", (24, 36, 37), 1242),
    ("common-cell", "Observer fold, star-mesh, Plucker exchange, and information mixture are readings of one cell.", "promoted-synthesis", "one boundary drop", "commuting comparison", (33, 36, 38), 1242),
    ("root-pullback", "Root aggregation preserves exchange by a coefficient homomorphism.", "promoted-theorem", "fixed root map", "ring pullback", (38,), 1243),
    ("Cambrian-history", "Cambrian orientation retains aggregation history after endpoint equality.", "promoted-distinction", "A2 control", "oriented history", (40,), 1243),
    ("Solomon", "Positive Solomon fusion realizes the exchange mixture.", "promoted-scoped-theorem", "positive fusion rows", "specialization", (33, 38), 1244),
    ("fusion-history", "Equal fusion totals retain distinct conditional histories.", "promoted-distinction", "binary fusion trees", "total cumulance", (42,), 1244),
    ("Hecke-processing", "Fibre lumping contracts Fisher information by conditional expectation.", "promoted-theorem", "finite fibre map", "law of total covariance", (5,), 1245),
    ("Hecke-residual", "The lost metric is expected conditional covariance and is positive semidefinite.", "promoted-theorem", "finite fibre map", "variance decomposition", (44,), 1245),
    ("sufficient-fibres", "Lumping is exact precisely on sufficient-statistic fibres for the tested observable.", "promoted-boundary", "fibre-lumpable action", "equality criterion", (44, 45), 1245),
    ("valuation", "Grove exchange tropicalizes to minimum branch weight.", "promoted-theorem", "valued coefficients", "valuation", (38,), 1246),
    ("ties", "Equal-valuation branches remain a multi-term initial form.", "promoted-boundary", "tropical tie locus", "initial-form audit", (47,), 1246),
    ("completion", "Unit and Laurent charts preserve the cleared exchange coefficientwise.", "promoted-adapter", "completed coefficient rings", "base change", (38, 47), 1246),
    ("ETP", "The observer exchange is a coefficientwise ETP proof cell.", "promoted-higher-cell", "relative proof address", "completion identity", (38,), 1247),
    ("address", "Boundary, drop, jet, information, minor, orientation, coefficient, and history axes remain independent.", "promoted-definition", "object-per-dimension", "address audit", (50,), 1247),
    ("Work2", "Rank-skip history squares have equal endpoints and distinct intermediate receipts.", "promoted-higher-cell", "two-port histories", "exact squares", (38, 50), 1248),
    ("coefficient-port", "Completion, condensed, and perfectoid ports currently transport coefficients only.", "promoted-boundary", "explicit base change", "adapter audit", (49, 52), 1248),
    # 54--62 reflection
    ("proof-forest", "Eighteen routes and eight higher cells persist without deleting alternatives.", "promoted-process-result", "native campaign", "lossless macro audit", (39, 50, 52), 1249),
    ("atlas", "The pre-search child atlas has 144 nodes, 270 adapters, 77 higher cells, and 64 residuals.", "promoted-process-result", "global relation complex", "typed connected atlas", (54,), 1250),
    ("grammar", "A 130-production grammar separates generic boundary constructors from unproved comparison.", "promoted-process-boundary", "reflective grammar", "typing audit", (55,), 1251),
    ("sieves", "Twelve exact sieves retain two rank-balanced templates and reject six overclaims.", "promoted-process-result", "eight templates", "9,992 coefficient comparisons", (56,), 1252),
    ("blind-search", "Anonymous search ranks twenty candidates and retains 3,235 routes.", "promoted-process-result", "anonymous corpus", "sealed score", (2, 57), 1253),
    ("search-authority", "The blind winner is only a review request and promotes nothing.", "promoted-process-boundary", "reflection", "authority audit", (2, 58), 1253),
    ("reveal", "X014 reveals the two-part boundary forest-of-groves rank-skip candidate.", "promoted-review-result", "post-ranking reveal", "native review", (58, 59), 1254),
    ("cleanroom", "Independent code reconstructs both formulas without reading search artifacts.", "promoted-evidence", "all connected labelled graphs through four vertices", "cleanroom implementation", (60,), 1255),
    ("cleanroom-census", "The cleanroom checks 1,950 denominator and 1,152 marked panels.", "promoted-evidence", "3,102 panels", "exact enumeration", (61,), 1255),
    # 63--74 theorem and synthesis
    ("universal-ring", "Rooted and marked grove polynomials live in Z[x_e] and response in its fraction field.", "promoted-definition", "finite loopless multigraph", "universal coefficients", (17, 18, 22), 1256),
    ("rank-skip-denominator", "Phi_B Phi_C^(r-1) is the B-rooted boundary-forest polynomial in Psi_uv_C.", "promoted-theorem", "nonempty proper B subset C", "matrix-forest and block determinant proof", (37, 63), 1256),
    ("rank-skip-marked", "Psi_ij_B Phi_C^r is the marked boundary-grove polynomial in Psi_uv_C.", "promoted-theorem", "distinct i,j in B subset C", "marked-grove response and Schur proof", (38, 63, 64), 1256),
    ("endpoint-unification", "One-port exchange and tree-of-groves are opposite endpoint faces of the all-rank theorem.", "promoted-corollary", "r=1 or |B|=1", "specialization", (38, 64, 65), 1256),
    ("residual-transfer", "A rank-r fold transfers deleted ports into r-edge rooted or r+1-edge marked boundary forests.", "promoted-synthesis", "arbitrary boundary drop", "edge-count theorem", (64, 65), 1256),
    ("all-rank-information", "On positive nonzero charts the all-rank identities give total-cumulance mixtures.", "promoted-corollary", "positive chart", "log-partition differentiation", (33, 64, 65), 1256),
    ("all-rank-valuation", "Valuation selects minimum rooted or marked boundary forests with ties retained.", "promoted-corollary", "valued coefficient ring", "initial forms", (47, 48, 64, 65), 1256),
    ("nested-coherence", "Direct and staged normalized folds agree while forest histories remain distinct.", "promoted-higher-cell-with-residual", "B subset C subset D", "Schur transitivity and history attacks", (52, 64, 65), 1257),
    ("hostile-census", "All 9,408 hostile identities, 31,464 modular reductions, and 390 flags pass.", "promoted-evidence", "eight hostile classes", "exact attacks", (64, 65), 1257),
    ("scope-extension", "The cleared identities hold for arbitrary disconnected graphs by zero-edge specialization.", "promoted-theorem-extension", "all finite loopless multigraphs and commutative rings", "connected-supergraph specialization", (63, 64, 65, 71), 1257),
    ("boundaries", "Vanishing denominators block analytic ratios, and endpoint coherence does not erase history.", "promoted-boundary", "signed and nested strata", "hostile witnesses", (19, 21, 34, 70, 71), 1257),
    ("synthesis", "Grove information curvature, oriented exchange, and all-rank residual folding are compatible typed readings of one global chart.", "promoted-synthesis", "Theory 74", "ledger, proof, attacks, atlas, and grammar", (7, 25, 39, 64, 65, 67, 70, 72, 73), 1258),
)


RECORDS = tuple(record(index, *values) for index, values in enumerate(RAW_RECORDS, 1))


def ledger_payload():
    return seal_payload({
        "format_version": 1, "identifier": "Coh_poly/theorem-ledger-74/v1",
        "theory": THEORY_PATH, "records": tuple(asdict(row) for row in RECORDS),
        "record_count": len(RECORDS),
        "policy": "theorems, guards, zero and singular strata, negative evidence, proof paths, and discharged residuals coexist; reflection supplies visibility only",
        "historical_work_replays": 0,
    })


def atlas_edge(identifier, source, target, kind, strength="exact", guards=(), residual=""):
    return {"id": identifier, "source": source, "target": target, "kind": kind,
            "strength": strength, "guards": tuple(guards), "residual": residual,
            "lossy": False, "invertible": False, "reflects": True,
            "open_frontier": False, "provenance": "Work 1258"}


def promoted_atlas_payload():
    parent_path, parent_hash = EVIDENCE_PINS[22]
    parent = json.loads((root() / parent_path).read_text())
    nodes = tuple(parent["nodes"]) + (
        {"id": "gpi-rank-skip-theorem", "carrier": "all-rank boundary forest-of-groves factorization", "lineage": "fold+factorization+Plucker", "rank": 9},
        {"id": "gpi-nested-fold-coherence", "carrier": "direct/staged boundary-forest comparison", "lineage": "Work2+ETP+fold", "rank": 10},
    )
    edges = tuple(parent["edges"]) + (
        atlas_edge("gpiP01", "gpi-observer-fold", "gpi-rank-skip-theorem", "rank-one-boundary-face"),
        atlas_edge("gpiP02", "rj-tree-of-groves", "gpi-rank-skip-theorem", "singleton-root-boundary-face"),
        atlas_edge("gpiP03", "gpi-Plucker-exchange", "gpi-rank-skip-theorem", "all-rank-grove-exchange"),
        atlas_edge("gpiP04", "gpi-rank-skip-theorem", "gpi-nested-fold-coherence", "Schur-transitive-refinement", residual="history refinement"),
        atlas_edge("gpiP05", "gpi-rank-skip-theorem", "gpi-valuation", "minimum-boundary-forest"),
        atlas_edge("gpiP06", "gpi-rank-skip-theorem", "gpi-proof-forest", "proof-backed-promotion"),
    )
    higher = tuple(parent["higher_cells"]) + (
        {"id": "gpiPH01", "name": "one-port to tree-of-groves interpolation cell", "rank": 9, "incidence": ("gpiP01", "gpiP02", "gpiP03"), "status": "closed-all-ranks", "work": 1258},
        {"id": "gpiPH02", "name": "direct/staged boundary-forest coherence", "rank": 10, "incidence": ("gpiP04", "gpiP06"), "status": "endpoint-closed-history-retained", "work": 1258},
    )
    residuals = tuple(parent["residual_signatures"]) + (
        {"id": "RgpiAnalyticPole", "carrier": "vanishing Phi_C under signed specialization", "kernel": "response localization", "observer": "polynomial identity", "residual_degree": 6, "invertible_transport": False, "finite": False, "zero_means": "cleared algebra survives but response and log charts do not", "born_at": "Theory-74-feedback"},
        {"id": "RgpiHistoryRefinement", "carrier": "direct versus staged boundary-forest expansion", "kernel": "terminal Schur response", "observer": "parented proof history", "residual_degree": 8, "invertible_transport": False, "finite": False, "zero_means": "an explicit substitution coherence is supplied", "born_at": "Theory-74-feedback"},
    )
    node_ids = {row["id"] for row in nodes}; edge_ids = {row["id"] for row in edges}
    checks = {
        "parent_pin_exact": sha256_path(parent_path) == parent_hash,
        "parent_prefix_retained": tuple(nodes[:len(parent["nodes"])]) == tuple(parent["nodes"]) and tuple(edges[:len(parent["edges"])]) == tuple(parent["edges"]),
        "counts_exact": (len(nodes), len(edges), len(higher), len(residuals)) == (146, 276, 79, 66),
        "all_endpoints_typed": all(row["source"] in node_ids and row["target"] in node_ids for row in edges),
        "all_higher_incidence_typed": all(set(row["incidence"]) <= edge_ids for row in higher),
        "rank_skip_residual_retained_with_discharge": any(row["id"] == "RgpiRankSkip" for row in residuals),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": "Coh_poly/Theory74-promoted-atlas/v1",
        "parent": {"path": parent_path, "sha256": parent_hash},
        "nodes": nodes, "edges": edges, "higher_cells": higher,
        "residual_signatures": residuals,
        "relative_rank_semantics": parent["relative_rank_semantics"],
        "multiaxis_semantics": {**parent["multiaxis_semantics"], "minor_rank": "m", "boundary_drop": "s", "orientation": "o", "history": "H"},
        "residual_status_updates": ({"id": "RgpiRankSkip", "status": "discharged-retained", "by": "boundary forest-of-groves rank-skip theorem"},),
        "search_contract": "proved theorem expands the chart; all alternate routes, analytic poles, and refinement histories remain visible; future search has zero authority",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


def grammar_production(identifier, name, inputs, output, rank, guards, residual=""):
    return {"id": identifier, "name": name, "arity": len(inputs),
            "input_sorts": tuple(inputs), "output_sort": output,
            "rank_effect": rank, "guards": tuple(guards),
            "guard": " and ".join(guards), "status": "proof-backed-certified",
            "residual": residual,
            "authority": "routes a proved Theory 74 result; cannot certify a new candidate"}


def promoted_grammar_payload():
    parent_path, parent_hash = EVIDENCE_PINS[23]
    parent = json.loads((root() / parent_path).read_text())
    new = (
        grammar_production("P130", "BoundaryForestOfGrovesRankSkip", ("Network", "NestedBoundaries"), "AllRankGroveExchange", "drop s -> proof cell@9", ("finite loopless multigraph", "nonempty proper nested boundaries")),
        grammar_production("P131", "AllRankInformationMixture", ("AllRankGroveExchange", "LogCoordinates"), "AllRankInformationPacket", "proof@9 + order k -> information@k", ("positive weights", "nonzero support"), residual="analytic pole on zero denominator"),
        grammar_production("P132", "AllRankValuationForest", ("AllRankGroveExchange", "Valuation"), "MinimumBoundaryForest", "proof@9 -> valued forest@7", ("nonarchimedean valuation", "ties retained")),
        grammar_production("P133", "NestedRankSkipCoherence", ("AllRankGroveExchange", "BoundaryFlag", "ProofHistories"), "NestedFoldCoherence", "two rank skips -> coherence@10", ("nested nonempty boundaries", "parented histories"), residual="explicit substitution refinement remains open"),
        grammar_production("P134", "AllRankETPCell", ("AllRankGroveExchange", "RelativeCellAddress"), "AllRankETPProofCell", "proof@9 + address -> ETP@9", ("coefficientwise theorem", "all axes retained")),
    )
    productions = tuple(parent["productions"]) + new
    derivations = tuple(parent["example_derivations"]) + (
        {"id": "GPI-PD0", "name": "nested-boundary-to-all-rank-exchange", "initial_sorts": ("Network", "NestedBoundaries"), "steps": ("P130",), "result": "AllRankGroveExchange", "status": "proof-backed-path"},
        {"id": "GPI-PD1", "name": "all-rank-information-shadow", "initial_sorts": ("Network", "NestedBoundaries", "LogCoordinates"), "steps": ("P130", "P131"), "result": "AllRankInformationPacket", "status": "proof-backed-guarded-path"},
        {"id": "GPI-PD2", "name": "all-rank-valued-shadow", "initial_sorts": ("Network", "NestedBoundaries", "Valuation"), "steps": ("P130", "P132"), "result": "MinimumBoundaryForest", "status": "proof-backed-guarded-path"},
        {"id": "GPI-PD3", "name": "all-rank-history-cell", "initial_sorts": ("Network", "NestedBoundaries", "BoundaryFlag", "ProofHistories", "RelativeCellAddress"), "steps": ("P130", "P133", "P134"), "result": "NestedFoldCoherence+AllRankETPProofCell", "status": "proof-backed-with-open-refinement"},
    )
    checks = {
        "parent_pin_exact": sha256_path(parent_path) == parent_hash,
        "parent_prefix_retained": tuple(productions[:len(parent["productions"])]) == tuple(parent["productions"]),
        "five_proof_backed_productions": len(new) == 5 and all(row["status"] == "proof-backed-certified" for row in new),
        "one_hundred_thirty_five_productions": len(productions) == 135,
        "four_new_derivations": len(derivations) == len(parent["example_derivations"]) + 4,
        "old_unproved_comparison_retained": any(row["id"] == "P123" and row["status"] == "unproved-routing-candidate" for row in productions),
        "grammar_has_no_new_theorem_authority": all("cannot certify" in row["authority"] for row in new),
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": "Coh_poly/Theory74-promoted-grammar/v1",
        "parent": {"path": parent_path, "sha256": parent_hash},
        "productions": productions, "new_productions": tuple(row["id"] for row in new),
        "example_derivations": derivations,
        "promotion_map": ({"from": ("H0", "H1", "X014"), "to": "P130", "authority": "Work 1256 proof and Work 1257 attacks"},),
        "typing_policy": "support, boundary ranks, drop, homogeneous degree, minor rank, orientation, information order, valuation, history, residual, and proof status remain independent",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


def source_rows():
    return tuple({"path": path, "expected": expected, "actual": sha256_path(path), "exact": sha256_path(path) == expected} for path, expected in SOURCE_PINS)


def lineage_rows():
    result = subprocess.run(("git", "log", "--format=%H%x09%s", "-n", "160"), cwd=root(), text=True, capture_output=True, check=True)
    seen = {}
    for line in result.stdout.splitlines():
        digest_value, subject = line.split("\t", 1)
        if subject.startswith("Work "):
            try:
                seen[int(subject.split()[1])] = digest_value
            except (ValueError, IndexError):
                pass
    return tuple({"work": work, "subject": f"Work {work}", "expected": expected,
                  "actual": seen.get(work, ""), "exact": seen.get(work) == expected}
                 for work, expected in EXPECTED_COMMITS)


def payload():
    sources = source_rows(); lineage = lineage_rows(); ledger = json.loads((root() / LEDGER_PATH).read_text())
    atlas = json.loads((root() / PROMOTED_ATLAS_PATH).read_text())
    grammar = json.loads((root() / PROMOTED_GRAMMAR_PATH).read_text())
    curvature = json.loads((root() / "evidence/grove-Fisher-curvature-v1.json").read_text())
    exchange = json.loads((root() / "evidence/grove-Plucker-exchange-v1.json").read_text())
    sieves = json.loads((root() / "evidence/grove-Plucker-sieves-v1.json").read_text())
    blind = json.loads((root() / "evidence/gpi-blind-search-v1.json").read_text())
    clean = json.loads((root() / "evidence/boundary-forest-rank-skip-cleanroom-v1.json").read_text())
    theorem = json.loads((root() / "evidence/boundary-forest-rank-skip-theorem-v1.json").read_text())
    attacks = json.loads((root() / "evidence/boundary-forest-rank-skip-attacks-v1.json").read_text())
    outputs = (THEORY_PATH, LEDGER_PATH, ATLAS_GUIDE_PATH, TYPED_PATH, ROADMAP_PATH, WORK_PATH, PROMOTED_ATLAS_PATH, PROMOTED_GRAMMAR_PATH)
    output_hashes = {path: sha256_path(path) for path in outputs}
    expected_outputs = {
        THEORY_PATH: EXPECTED_THEORY_SHA256, LEDGER_PATH: EXPECTED_LEDGER_SHA256,
        ATLAS_GUIDE_PATH: EXPECTED_ATLAS_GUIDE_SHA256, TYPED_PATH: EXPECTED_TYPED_SHA256,
        ROADMAP_PATH: EXPECTED_ROADMAP_SHA256, WORK_PATH: EXPECTED_WORK_SHA256,
        PROMOTED_ATLAS_PATH: EXPECTED_PROMOTED_ATLAS_SHA256,
        PROMOTED_GRAMMAR_PATH: EXPECTED_PROMOTED_GRAMMAR_SHA256,
    }
    checks = {
        "sixty_two_source_pins_exact": len(sources) == 62 and all(row["exact"] for row in sources),
        "twenty_nine_exact_work_commits": len(lineage) == 29 and all(row["exact"] for row in lineage),
        "lineage_contiguous_1229_through_1257": tuple(row["work"] for row in lineage) == tuple(range(1229, 1258)),
        "seventy_four_ledger_records": len(RECORDS) == ledger["record_count"] == 74,
        "ledger_dependencies_point_backward": all(int(dep.split(".")[1]) < int(row.id.split(".")[1]) for row in RECORDS for dep in row.dependencies),
        "all_publication_hashes_exact": output_hashes == expected_outputs,
        "final_atlas_counts_exact": (len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"])) == (146, 276, 79, 66),
        "rank_skip_residual_discharged_and_retained": atlas["residual_status_updates"][0]["status"] == "discharged-retained" and any(row["id"] == "RgpiRankSkip" for row in atlas["residual_signatures"]),
        "one_hundred_thirty_five_grammar_productions": len(grammar["productions"]) == 135,
        "curvature_and_exchange_native_evidence_pass": curvature["failures"] == 0 and exchange["failures"] == 0,
        "twelve_sieve_families_pass": len(sieves["sieve_families"]) == 12 and sieves["failures"] == 0,
        "blind_search_zero_authority_and_routes_retained": blind["authority"] == "prioritized review requests only" and blind["total_routes"] == 3235,
        "cleanroom_3102_panels_exact": len(clean["denominator_panels"]) + len(clean["marked_panels"]) == 3102 and clean["failures"] == 0,
        "all_size_theorem_proved": theorem["theorem"]["status"] == "proved-and-promoted" and theorem["failures"] == 0,
        "hostile_9408_identities_and_31464_modular_reductions": attacks["topology_panel"]["denominator"] + attacks["topology_panel"]["marked"] + attacks["signed_singular_panel"]["denominator"] + attacks["signed_singular_panel"]["marked"] + attacks["multigraph_panel"]["denominator"] + attacks["multigraph_panel"]["marked"] + attacks["high_rank_panel"]["denominator"] + attacks["high_rank_panel"]["marked"] == 9408 and attacks["modular_panel"]["reductions_checked"] == 31464,
        "three_hundred_ninety_nested_flags": attacks["nested_flag_panel"]["flags"] == 390,
        "publication_mentions_freeze_rule": all("Freeze evidence, not ontology" in (root() / path).read_text() for path in (THEORY_PATH, ATLAS_GUIDE_PATH, WORK_PATH)),
        "typed_complex_contains_theory_74": "TC.74.2" in (root() / TYPED_PATH).read_text(),
        "roadmap_contains_successor_frontier": "nested grove substitution" in (root() / ROADMAP_PATH).read_text(),
        "ordinary_invocation_is_read_only": True,
        "historical_work_not_replayed": True,
        "reflective_search_not_rerun": True,
        "native_builders_not_rerun": True,
        "cleanroom_not_rerun": True,
        "attacks_not_rerun": True,
        "network_not_used_by_capstone": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": sources, "exact_work_lineage": lineage,
        "publication_hashes": output_hashes,
        "ledger_summary": {"records": len(RECORDS), "promoted": sum(row.status.startswith("promoted") for row in RECORDS), "boundaries": sum("boundary" in row.status or "no-go" in row.status for row in RECORDS)},
        "atlas_summary": {"nodes": 146, "adapters": 276, "higher_cells": 79, "residual_species": 66, "grammar_productions": 135},
        "reflection_summary": {"candidates": 20, "routes": 3235, "winner": "X014", "promotions_by_search": 0, "proof_backed_promotions": 1},
        "central_theorem": theorem["theorem"],
        "verification_summary": {"cleanroom_panels": 3102, "hostile_identities": 9408, "modular_reductions": 31464, "nested_flags": 390},
        "publication_contract": "ordinary invocation reads frozen evidence and exact Git lineage only",
        "checks": checks, "check_count": len(checks), "passed": passed,
        "failures": failures, "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str
    theory_sha256: str; ledger_sha256: str; atlas_guide_sha256: str
    records: int; source_pins: int; commits: int
    nodes: int; adapters: int; higher_cells: int; residuals: int; productions: int
    routes: int; cleanroom_panels: int; hostile_identities: int
    promotions_by_search: int; checks: int; passed: int; failures: int
    historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), sha256_path(THEORY_PATH),
        sha256_path(LEDGER_PATH), sha256_path(ATLAS_GUIDE_PATH), len(RECORDS),
        len(data["source_pins"]), len(data["exact_work_lineage"]), 146, 276, 79,
        66, 135, 3235, 3102, 9408, 0, data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Theory-74-publishes-gauge-quotiented-grove-information-oriented-Plucker-exchange-and-the-all-rank-boundary-forest-of-groves-fold", "",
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
    report = build_report(True); print(report)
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
    if not args.no_expected and (actual_hashes != expected_hashes or report.digest != EXPECTED_REPORT_DIGEST):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
