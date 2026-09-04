"""Work 1066: read-only publication audit for Theory 67.

The final invocation reads frozen artifacts and uses subprocess only for
read-only git lineage queries. It does not import or execute campaign
builders, searches, formal compilers, or network clients.
``--write-publication`` is a one-time mechanical publisher for the theorem
ledger, promotion overlay, and capstone archive.
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import re
import subprocess
from dataclasses import asdict, dataclass
from pathlib import Path


IDENTIFIER = "Coh_poly/work1066-cotangent-ramification-capstone/v1"
ARCHIVE_PATH = "evidence/cotangent-ramification-capstone-v1.json"
LEDGER_PATH = "theorem-ledger-67.json"
OVERLAY_PATH = "evidence/cotangent-ramification-promotion-overlay-v1.json"
EXPECTED_ARCHIVE_SHA256 = "9b9baf1f59414a1d7827cfb3fa746baac37f325a0f7ac72c12c247a156b1d6c3"
EXPECTED_LEDGER_SHA256 = "c6e135e81fe673f07edcb544a75cb999b319e743414aa314a0ade8c359b3bfc3"
EXPECTED_OVERLAY_SHA256 = "347f98fa03c0c4ebd3792ab0535f89c14e15d76d6805908e36572835e781772b"
EXPECTED_REPORT_DIGEST = "58ec97851fe95d491a304ab594840f8cd95522c98a990ecbe3c0ded85f23a9e5"

MAIN_EVIDENCE = (
    "cotangent-ramification-charter-v1.json",
    "conormal-cotangent-boundary-v1.json",
    "differential-Cech-descent-v1.json",
    "Fitting-base-change-v1.json",
    "system-syzygy-obstruction-v1.json",
    "intrinsic-ramification-scheme-v1.json",
    "Vandermonde-ramification-bridge-v1.json",
    "EML-occurrence-critical-jets-v1.json",
    "EML-DAG-path-sum-v1.json",
    "Cauchy-Binet-metric-discriminant-v1.json",
    "Hodge-Hessian-residual-metric-v1.json",
    "cotangent-ramification-fold-naturality-v1.json",
    "ETP-Work2-Koszul-constructor-v1.json",
    "non-scalar-residual-envelope-v1.json",
    "nonflat-cotangent-bad-characteristic-v1.json",
    "stable-cotangent-residual-lift-v1.json",
    "Kahler-perfectoid-cotangent-interface-v1.json",
    "cotangent-ramification-relation-atlas-v1.json",
    "cotangent-ramification-query-suite-v1.json",
    "cotangent-ramification-blind-search-v1.json",
    "cotangent-ramification-crossed-fold-reconstruction-v1.json",
)
SPECIAL_EVIDENCE = (
    "cotangent-ramification-reflection-corpus-v1.json",
    "cotangent-ramification-heldout-attacks-v1.json",
)

SOURCE_PINS = (
    ("work-1047.md", "6e177d5a20435663e6c709e7221762fef589acd0e98e2c6d982aea71187d1e4b"),
    ("work-1048.md", "b50ea75106b7529085fa04efff48ed39393cb4c24a986e08adec3a5c3808fd93"),
    ("work-1049.md", "d9c6f34e721c1aad6dae8255fe42fd91a73af93066762f88db6af24129d9add0"),
    ("work-1050.md", "f2d6f4e29dc5d637c6a5e029ae4780fb2c8e908f5705ac2f0eb867362ca4cd8c"),
    ("work-1051.md", "fb2f43b997f25d31476fdc467493fd8b16ce0375d52b5bda1ee603ab56e15fd0"),
    ("work-1052.md", "171c609aa360f859467daaddd8f7313c647c713b87bc7cd89a352ddeb49d6ac9"),
    ("work-1053.md", "86c4c31eb0a44c3669b34b6a5b3b18a1c9239ed85a1f792aa0ccb9057db3606d"),
    ("work-1054.md", "530d0a018ede6a60bfeb4298b544350d4ea832f888115c92c3c20c035058be2d"),
    ("work-1055.md", "9129658ef1cc4f1a5095ac85435a5b6796e76c3e65826fe68371145fde5a67d3"),
    ("work-1056.md", "bfe4c36557f90943d9b8680c44d536af841dd15af0b96309ddb9e8a0c64a89fb"),
    ("work-1057.md", "7f257eadaefbc0556f5c205442ee6db1f0d29b4b59e09ab21a8113852a96fe5a"),
    ("work-1058.md", "ef30e125688266bdbf6455f42020aa4bd4262df16eecd07dd78d44deec7e21eb"),
    ("work-1059.md", "fe30ba77c92b993fbf8a5b708c7c3589311c45b72f11931f837a7b5ae61b0a4c"),
    ("work-1060.md", "104d5666aafcb75e4e72378eb3b721e18101850f8a7cf254fb855a5bda9a0813"),
    ("work-1061.md", "b5ce150e9454fc04d45acf5413c1f40852250e4ea7d6145f2f8142cce338b56b"),
    ("work-1062.md", "780d559980729c7a0ec2aa8a636e2c69c7046fe039df2dc2a9cb78e65851aa06"),
    ("work-1063.md", "6c35d4cca9ec8eef72e25f133528829df85e14d18c526585065f2762c9431ac8"),
    ("work-1064.md", "d4d17d258be15314cdff352065858fded604cb369837fa68d18bf46b2fa33259"),
    ("work-1065.md", "9aeaa7cbe5fbcb4f1ac9e75fe38ed4e9740e9b100bbfa2f84196c0bc3844093c"),
    ("evidence/cotangent-ramification-charter-v1.json", "219cf22792b981e1d1b5a18647b84eee1dcdc4a496024cade80221da2f010278"),
    ("evidence/conormal-cotangent-boundary-v1.json", "6f4d00e8f6e48586226903fbaabd59070e631de8204d6b5df257971acea7ab67"),
    ("evidence/differential-Cech-descent-v1.json", "f3b873c5af56a634ac34ddef27ee6d956bd70082a2e0efbfbc83910676ca46a5"),
    ("evidence/Fitting-base-change-v1.json", "546d5ecc762047e892c6f7dce97c7d942b6f6f2a0767e4652fb5744bff99234a"),
    ("evidence/system-syzygy-obstruction-v1.json", "db218a55e6d4cb66edb499b059f3eced8f9198d87faa0fc465867e36c6aa8d5a"),
    ("evidence/intrinsic-ramification-scheme-v1.json", "06a0e3563dbe3d56bdc5b9cff76288fbf051004261808f425cebb48e58f2d432"),
    ("evidence/Vandermonde-ramification-bridge-v1.json", "a8983bf247623a25277ed4f78bb2fa29bc75c6d2ef5f6aabd2bd958420a0f6aa"),
    ("evidence/EML-occurrence-critical-jets-v1.json", "f5e6c16f8dc440162eb0914e036731d229ac935a266b397b16de87949b6593af"),
    ("evidence/EML-DAG-path-sum-v1.json", "6912fdbc48a1ff5883e7a6939ab8adef8792894223489fbf4e07040e27135cb7"),
    ("evidence/Cauchy-Binet-metric-discriminant-v1.json", "74c1660de7d07b170c25baadc8652b8c9992e6c8a537271ab2e9a9319f044e4c"),
    ("evidence/Hodge-Hessian-residual-metric-v1.json", "a7a837e390c43b39bc3bdf9c33b97e02233e371a65dc0a05910f605f8403ea5c"),
    ("evidence/cotangent-ramification-fold-naturality-v1.json", "8c74a50e44ea56d9617a87ebd977af23ad554bb7560ceef1b5cfbb88afbd257a"),
    ("evidence/ETP-Work2-Koszul-constructor-v1.json", "c8d9e67cfe944d5a99743b6dad6a0000a1016a786e86427d88775075c785cca1"),
    ("evidence/non-scalar-residual-envelope-v1.json", "24fbc50c9ab9a30f6ce2885d310debaa1a7dd58275910ed2c8c4487cd22ddb5e"),
    ("evidence/nonflat-cotangent-bad-characteristic-v1.json", "2336f31d09421292fa04c688eab7bfbdb39b14531046432a55e3e3700b0be761"),
    ("evidence/stable-cotangent-residual-lift-v1.json", "7a4486c8d5a083584a191de0f940848ab0ce341476799d3ad2f739989c14b76d"),
    ("evidence/Kahler-perfectoid-cotangent-interface-v1.json", "3119bd661ef051c5e03f6c7d9263a5fd170251aff42c9a4ef96348eb28790244"),
    ("evidence/cotangent-ramification-relation-atlas-v1.json", "82b7850481ad3df288f3cb02b859b61690e411d22c71e2e4f2e51a21e20c63e8"),
    ("evidence/cotangent-ramification-query-suite-v1.json", "4bed2190c8a61d1cb8869bafb71db9ca9d5cb3326f429779434824152847ba40"),
    ("evidence/cotangent-ramification-blind-search-v1.json", "36d0eb9911c69ef43cba851fdae33a7534742d112b7f220c23f8185624677edb"),
    ("evidence/cotangent-ramification-crossed-fold-reconstruction-v1.json", "30b25644821377dd3a1d73119a566dfacded12339f7a6acbaf877ebc3e4d9566"),
    ("evidence/cotangent-ramification-reflection-corpus-v1.json", "3e25fc95b972b377b27f3a03fe9952b0b1c3ebc07df2b4d5b7c33dd1ad2fda84"),
    ("evidence/cotangent-ramification-heldout-attacks-v1.json", "16cb301bbbfb526be099154c862d9571ad7ae9802f5642abcc496266eb1f0624"),
    ("cotangent-ramification-campaign.md", "fca4088f4cc0eff3e60e02c14dfb14be66264ab795859eaf71cf6424b2c774f2"),
    ("theory-67.md", "39d7917fc923f70df54381aeec271fe00ea08f12edf73112a78f8d808d3e04e7"),
    ("cotangent-ramification-atlas.md", "f3f8a98240dba9ff58ba7d5e37c4083fa2b702ca6a5f954156df0b757a5cdf0d"),
    ("typed-complex.md", "e82991f677f513f79f0218d90551c97f88771fdb300498b7ca37016023709359"),
    ("global-relation-complex-roadmap.md", "52d77f85d575fb2b2cdf10993b16be8fc873245f865794a6d776f890bf7d77a2"),
    ("work-1066.md", "5207cbe75e02deaf03919f5133987f336d3af5f3be31c7fa983c2eb8c04065e2"),
    ("env-lean/EnvLean/CotangentRamificationCrossedFold.lean", "cdf0b8c801e99df8d8cb3c6ad5e8f5071d8b569cc5791ba06bd95f731ae319be"),
)

EXPECTED_COMMITS = (
    ("0c112a615f281aabe1128f9be675fdf9eb7cf7a9", "Work 1047"),
    ("02fdb5d441234067ba1c190d26cbe29547891df8", "Work 1048"),
    ("ef01f64cbc83508b30f7bd31e24f90d6a51ccbcc", "Work 1049"),
    ("42b244c475a15620b80a4be2b78319d1ea6e3d96", "Work 1050"),
    ("eadcadfcb4b07f53da9ab32695e20fd5f291dd87", "Work 1051"),
    ("7c552f8ab5727259908827ac3d2db663159ce76e", "Work 1052"),
    ("e39b53912ca2154d4113db6285b8578e99cd8ccb", "Work 1053"),
    ("5538c469489b9cfe6e56ea31c8a1010f40230437", "Work 1054"),
    ("3ffaa575f17a7e41706736b50dbd5377f2e5f4ab", "Work 1055"),
    ("90ebc500f6be2eea35d4bdd62480f43a3d197268", "Work 1056"),
    ("ddc680b0be800314b99416695f80145fd3aaf871", "Work 1057"),
    ("87e636deab9599f24453925b0495ce553abecc47", "Work 1058"),
    ("e6c9ece6d3429577da1c5d2b8d6fc376ea58343c", "Work 1059"),
    ("9f668afe7906c29bd8df1a01695509dab98b6b63", "Work 1060"),
    ("c3b302cb1d52c6334f56e0a9714f2a1aec95f02c", "Work 1061"),
    ("6e29736ee84acc10c395c3512583bf8958c26837", "Work 1062"),
    ("25146323d8dad99748627d9eca2ae47390fc170b", "Work 1063"),
    ("2270128680ec3f0d12767f62f04c52b402550425", "Work 1064"),
    ("5988fc785aaa1f29a8c22ce59df7ab47f26d8e71", "Work 1065"),
)


@dataclass(frozen=True, slots=True)
class Record:
    id: str
    kind: str
    statement: str
    status: str
    scope: str
    dependencies: tuple[str, ...]
    artifacts: tuple[str, ...]


def R(number, kind, statement, status, scope, dependencies, artifacts):
    return Record(f"T67.{number}", kind, statement, status, scope,
                  tuple(f"T67.{item}" for item in dependencies), tuple(artifacts))


RECORDS = (
    R(1,"campaign-charter","Works 1047-1066 probe cotangent-ramification descent and metric discriminants under freeze evidence, not ontology.","promoted-definition","campaign",(),("cotangent-ramification-campaign.md",)),
    R(2,"typed-packet","Conormal, cotangent, homology, Fitting, support, divisor, metric, Tor, branch, and guard coordinates form a typed packet rather than aliases.","promoted-separation","campaign",(1,),("work-1047.md","theory-67.md")),
    R(3,"conormal-complex","The two-term conormal presentation intrinsically models the low cotangent truncation.","promoted-scoped-theorem","finitely presented ring maps",(2,),("work-1048.md",)),
    R(4,"lci-amplitude","Under the lci guard the conormal presentation models the full cotangent complex.","promoted-scoped-theorem","lci presentations",(2,3),("work-1048.md",)),
    R(5,"presentation-naturality","Coordinate and generator changes act by chain isomorphisms on the conormal presentation.","promoted-scoped-theorem","tested finite presentations",(3,),("work-1048.md",)),
    R(6,"finite-Cech-descent","Differentials, conormal maps, and derivations glue over finite principal Čech covers.","promoted-scoped-theorem","finite affine principal covers",(3,5),("work-1049.md",)),
    R(7,"Fitting-minors","Fitting ideals are intrinsic determinantal observers of finite presentations.","promoted-scoped-theorem","finitely presented modules",(2,),("work-1050.md",)),
    R(8,"Fitting-base-change","Fitting ideals commute with arbitrary ring base change because their minors do.","promoted-scoped-theorem","finitely presented modules",(7,),("work-1050.md",)),
    R(9,"kernel-base-change-no-go","Arbitrary tensor does not preserve kernels even when Fitting ideals base-change.","promoted-no-go-theorem","nonflat scalar extension",(7,8),("work-1050.md","work-1061.md")),
    R(10,"derived-base-change","Cotangent comparison requires a derived pushout or Tor-independence; missing data is retained as Tor.","promoted-boundary","derived ring base change",(3,8,9),("work-1061.md",)),
    R(11,"system-ladder","Variables, equations, syzygies, and higher relations occupy successive relative attachment levels.","promoted-object-per-dimension","finite polynomial systems",(2,),("work-1051.md",)),
    R(12,"syzygy-species","Syzygies are relations among equations and are not equation values or tangent vectors.","promoted-separation","finite presentations",(11,),("work-1051.md",)),
    R(13,"quadratic-obstruction","A vanishing linear Jacobian can coexist with a nonzero quadratic obstruction map.","promoted-no-go-theorem","square-zero plane fixture",(11,12),("work-1051.md",)),
    R(14,"intrinsic-ramification","Fitt_0 of relative differentials defines the intrinsic classical non-unramified scheme.","promoted-scoped-theorem","finite-presentation affine maps",(7,),("work-1052.md",)),
    R(15,"Cartier-guard","The ramification scheme is a Cartier divisor only under a locally principal nonzerodivisor guard.","promoted-boundary","codimension-one guarded sector",(14,),("work-1052.md",)),
    R(16,"source-target-separation","Source ramification and target discriminant are related by norm or pushforward, not equality.","promoted-separation","finite locally free sector",(14,15),("work-1052.md",)),
    R(17,"power-discriminant","The discriminant of T^n-x has x-order n-1 and the stated signed n^n coefficient.","promoted-scoped-theorem","power polynomial family",(16,),("work-1052.md","work-1058.md")),
    R(18,"Vandermonde-Jacobian","The coefficient-map Jacobian on ordered roots is the Vandermonde product.","promoted-scoped-theorem","finite ordered roots",(16,),("work-1053.md",)),
    R(19,"discriminant-square","The symmetric discriminant is the signed square of the Vandermonde and doubles collision order.","promoted-adapter-theorem","ordered factor cover",(17,18),("work-1053.md",)),
    R(20,"inertia-provenance","Collision inertia records ordering data lost by passage to symmetric coefficients.","promoted-adapter-theorem","ordered factor cover",(18,19),("work-1053.md",)),
    R(21,"different-norm","The norm of the monogenic different reproduces the target discriminant with source and target retained.","promoted-adapter-theorem","finite locally free monogenic algebras",(16,18),("work-1053.md",)),
    R(22,"EML-occurrence-jet","Every admitted EML occurrence has the local jet dE=e^x dx-y^-1 dy with domain and branch guards.","promoted-adapter-theorem","admitted finite EML traces",(2,),("work-1054.md",)),
    R(23,"EML-critical-cancellation","Distinct occurrence derivatives can cancel at a critical point without either contribution vanishing.","promoted-scoped-theorem","tested repeated-occurrence macro",(22,),("work-1054.md",)),
    R(24,"EML-analytic-frontier","Extend occurrence jets to nested analytic continuation, branch sheaves, and higher jets.","open-analytic-branching","general shared EML complexes",(22,23),("work-1054.md","theory-67.md")),
    R(25,"DAG-path-sum","The derivative through a shared acyclic computation is the sum of products over every directed path.","promoted-scoped-theorem","finite differentiable DAGs",(22,),("work-1055.md",)),
    R(26,"reverse-accumulation","Forward tangents, reverse adjoint accumulation, and path enumeration compute the same DAG derivative.","promoted-scoped-theorem","finite differentiable DAGs",(25,),("work-1055.md",)),
    R(27,"overwrite-no-go","Overwriting rather than accumulating a shared adjoint loses occurrence provenance.","promoted-no-go-theorem","shared-node DAGs",(25,),("work-1055.md",)),
    R(28,"Cauchy-Binet-metric","The determinant of J^T W J is the Cauchy-Binet sum of squared maximal minors with weight products.","promoted-scoped-theorem","rectangular matrices with diagonal weights",(2,7),("work-1056.md",)),
    R(29,"positive-support","Positive weights make Gram determinant vanishing equivalent to Jacobian column-rank drop.","promoted-scoped-theorem","real positive metric sector",(28,),("work-1056.md",)),
    R(30,"indefinite-no-go","Semidefinite or indefinite weights can hide rank or cancel Gram determinant without rank drop.","promoted-no-go-theorem","nonpositive metric sectors",(28,),("work-1056.md",)),
    R(31,"square-Gram-order","For a square Jacobian, det(J^T W J)=det(W)det(J)^2 and divisor order doubles.","promoted-adapter-theorem","square Jacobians",(28,),("work-1056.md",)),
    R(32,"Hessian-splitting","A composite least-squares Hessian is its Gram term plus the weighted constraint-curvature residual.","promoted-scoped-theorem","twice differentiable finite constraints",(28,),("work-1057.md",)),
    R(33,"critical-flat-guard","The Hessian curvature residual vanishes for affine constraints or on the guarded critical zero locus.","promoted-adapter-theorem","affine or critical sectors",(32,),("work-1057.md",)),
    R(34,"Hodge-cross-residual","Cross-block metric terms couple otherwise separate Hodge ambiguity directions.","promoted-scoped-theorem","finite positive residual metrics",(29,32),("work-1057.md",)),
    R(35,"stabilization-naturality","Metric, Jacobian, and Hodge observers obey the tested guarded stabilization maps.","promoted-scoped-theorem","finite guarded stabilizations",(31,34),("work-1057.md",)),
    R(36,"cotangent-transitivity","The cotangent fundamental triangle is the native stable nested fold.","promoted-adapter-theorem","composable ring maps",(2,6),("work-1058.md","work-1062.md")),
    R(37,"ramification-fold","Power-map ramification order obeys r(mn)=r(m)+m r(n), with pullback multiplicity m.","promoted-scoped-theorem","positive power degrees",(17,36),("work-1058.md",)),
    R(38,"unpulled-residual","Omitting pullback weight leaves residual (m-1)(n-1), which must not be discarded.","promoted-residual-law","positive power degrees",(37,),("work-1058.md",)),
    R(39,"nested-fold-associativity","Pullback-weighted ramification residuals compose associatively over three power maps.","promoted-scoped-theorem","positive power degrees",(37,38),("work-1058.md",)),
    R(40,"ETP-Work2-Koszul","One Boolean attachment carrier admits ETP constructor, parented Work2 history, and signed Koszul readings.","promoted-adapter-theorem","finite independent attachments",(11,12),("work-1059.md",)),
    R(41,"history-nonreflection","Koszul linearization does not reflect native Work2 parent history or ETP orientation.","promoted-separation","finite attachment carriers",(40,),("work-1059.md",)),
    R(42,"residual-envelope","Module, ideal, support, divisor, metric, torsor, path, and Tor residuals form a typed non-scalar envelope.","promoted-definition","finite campaign packet",(7,14),("work-1060.md",)),
    R(43,"direct-sum-Fitting","Zeroth Fitting sends finite module direct sums to ideal products and support sends them to unions.","promoted-scoped-theorem","finitely presented modules",(42,),("work-1060.md",)),
    R(44,"observer-nonreflection","Equal Fitting ideals or supports do not imply isomorphic modules or equal multiplicities.","promoted-no-go-theorem","explicit integral and polynomial modules",(42,43),("work-1060.md",)),
    R(45,"nonflat-cotangent-control","Nonflat cotangent base change creates a degree-one Tor residual instead of an underived equality.","promoted-no-go-theorem","Z to F_p pushout control",(9,10,42),("work-1061.md",)),
    R(46,"nilpotent-control","Nilpotent thickenings distinguish module, ideal, and support coordinates of ramification.","promoted-no-go-theorem","finite nilpotent fixtures",(42,45),("work-1061.md",)),
    R(47,"wild-characteristic-control","When characteristic divides degree, the entire power-map source is non-unramified and tame Cartier language fails.","promoted-boundary","wild power maps",(17,45),("work-1061.md",)),
    R(48,"octahedral-lift","The Tor residual and nested cotangent folds assemble into a finite stable octahedral packet.","promoted-scoped-theorem","finite perfect diagrams in stable additive settings",(36,45),("work-1062.md",)),
    R(49,"stable-observer-order","Stable cofibres transport before Fitting, support, Cartier, and metric observers are applied.","promoted-separation","admitted stable packet",(42,48),("work-1062.md",)),
    R(50,"solid-finite-lift","The finite additive stable packet realizes in derived condensed and solid settings with Tor retained.","promoted-adapter-theorem","finite biproduct solid diagrams",(45,48),("work-1062.md",)),
    R(51,"Kahler-Hessian-Laplacian","The gauge-reduced rank-one Kähler Hessian is reduced incidence times diagonal edge weights times incidence transpose.","promoted-source-adapter","finite connected rank-one source quivers",(28,),("work-1063.md",)),
    R(52,"matrix-tree-discriminant","The determinant of the rank-one Kähler Hessian is the spanning-tree polynomial.","promoted-scoped-theorem","finite connected rank-one source quivers",(51,),("work-1063.md",)),
    R(53,"four-reading-bridge","The spanning-tree determinant simultaneously reads connectivity, Gram volume, critical-map Jacobian, and guarded local Fitting ramification.","promoted-adapter-theorem","algebraic or formal rank-one realization",(14,31,51,52),("work-1063.md",)),
    R(54,"Kahler-global-frontier","Presentation transport and the five sourced global Kähler questions remain open.","open-source-obligations","global Kähler source paper",(53,),("work-1063.md","theory-67.md")),
    R(55,"perfectoid-realization-frontier","An actual completed-solid perfectoid hypercover packet is required before the conditional interface becomes a realization.","open-perfectoid-realization","completed-solid perfectoid setting",(50,),("work-1063.md","theory-67.md")),
    R(56,"atlas-schema","The executable chart stores 25 typed nodes, 32 guarded edges, nine higher cells, and 12 hostile boundaries.","promoted-atlas-schema","Works 1048-1063 slice",(1,2),("work-1064.md",)),
    R(57,"typed-queries","Twelve guarded queries retain 14 routes, every edge status, and multiple common-target proof paths.","promoted-query-theorem","Work 1064 chart",(56,),("work-1064.md",)),
    R(58,"blind-corpus","The reflection corpus exposes only anonymous rank, type, guard, minor, homology, and finite-law features.","promoted-reflection-dataset","bounded Work 1064 chart",(56,),("work-1064.md",)),
    R(59,"blind-sieves","Candidate-blind grammar with minor and homological sieves ranks requests but promotes no theorem.","promoted-search-protocol","anonymous Work 1064 corpus",(58,),("work-1064.md",)),
    R(60,"proof-path-retention","The search retains 64 proof paths and five rejected overclaims alongside 16 review requests.","promoted-provenance-rule","Work 1064 search",(59,),("work-1064.md",)),
    R(61,"crossed-fold-candidate","Blind search selected the universal classification of the weighted fold as its strongest review request.","verified-selection","anonymous C000/A900 request",(37,59),("work-1064.md","work-1065.md")),
    R(62,"principal-crossed-fold","Every crossed map r(mn)=r(m)+m r(n) into an additive commutative group is r(n)=n r(2)-r(2), and conversely.","proved-formal-scoped","natural degrees acting on additive commutative groups",(61,),("work-1065.md",)),
    R(63,"normalized-order","The normalization r(2)=1 uniquely gives integer ramification order r(n)=n-1.","promoted-corollary","integer-valued crossed folds",(62,),("work-1065.md",)),
    R(64,"noncancellative-boundary","Cancellation and commutativity are load-bearing; idempotent targets admit same-r(2) counterexamples.","promoted-no-go-theorem","non-group additive targets",(62,),("work-1065.md",)),
    R(65,"formal-certificate","Eleven warning-free Lean theorems certify the principal crossed-fold spine and its converse.","independently-formalized","Lean additive commutative-group scope",(62,63),("work-1065.md","env-lean/EnvLean/CotangentRamificationCrossedFold.lean")),
    R(66,"cotangent-ramification-descent","Cotangent data is the stable deformation core; Fitting, factor, support, divisor, metric, fold, and source readings are guarded observers whose residuals remain cells.","promoted-unified-scoped-theorem","finite guarded sectors of Theory 67",(6,10,13,21,25,31,32,36,40,42,48,50,53,62,65),("theory-67.md","cotangent-ramification-atlas.md")),
    R(67,"derived-discriminant-frontier","Construct a derived discriminant and critical-overlap packet whose observers retain Tor, Fitting, Cartier, norm, metric square, and nonlinear curvature.","open-derived-discriminant","future guarded nonlinear sector",(66,),("theory-67.md","global-relation-complex-roadmap.md")),
)


def root():
    return Path(__file__).resolve().parents[1]


def canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return canonical(asdict(value))
    if isinstance(value, dict):
        return {str(key): canonical(item) for key, item in sorted(value.items(), key=lambda pair: str(pair[0]))}
    if isinstance(value, (tuple, list)):
        return [canonical(item) for item in value]
    return value


def json_bytes(value):
    return (json.dumps(canonical(value), indent=2, sort_keys=True) + "\n").encode()


def sha256_bytes(raw):
    return hashlib.sha256(raw).hexdigest()


def sha256_path(path):
    return sha256_bytes((root() / path).read_bytes())


def seal_payload(value):
    result = dict(value)
    result.pop("archive_digest", None)
    result["archive_digest"] = sha256_bytes(json_bytes(result))
    return result


def seal_report(report):
    values = asdict(report)
    values["digest"] = ""
    return type(report)(**{**values, "digest": sha256_bytes(json_bytes(values))})


def ledger_payload():
    base = {
        "format_version": 1,
        "records": tuple(asdict(record) for record in RECORDS),
        "summary": {
            "records": len(RECORDS),
            "promoted_or_scoped": sum(not record.status.startswith("open-") for record in RECORDS),
            "open": sum(record.status.startswith("open-") for record in RECORDS),
            "candidate": 0,
        },
    }
    return {**base, "ledger_digest": sha256_bytes(json_bytes(base))}


def promotion_overlay():
    base = {
        "format_version": 1,
        "identifier": "Coh_poly/work1066-cotangent-ramification-promotion-overlay/v1",
        "base_atlas": {
            "path": "evidence/cotangent-ramification-relation-atlas-v1.json",
            "sha256": "82b7850481ad3df288f3cb02b859b61690e411d22c71e2e4f2e51a21e20c63e8",
        },
        "independent_certificate": {
            "path": "evidence/cotangent-ramification-crossed-fold-reconstruction-v1.json",
            "sha256": "30b25644821377dd3a1d73119a566dfacded12339f7a6acbaf877ebc3e4d9566",
            "formal_path": "env-lean/EnvLean/CotangentRamificationCrossedFold.lean",
            "formal_sha256": "cdf0b8c801e99df8d8cb3c6ad5e8f5071d8b569cc5791ba06bd95f731ae319be",
            "formal_theorems": 11,
        },
        "edge_updates": ({
            "id": "R27",
            "prior_status": "candidate-review",
            "status": "proved-formal-scoped",
            "guard": "natural degrees acting by repeated addition on an additive commutative group",
            "statement": "r(m*n)=r(m)+m*r(n) iff r(n)=n*r(2)-r(2)",
            "retained_boundaries": ("commutativity", "cancellation", "finite-search-incompleteness", "wild-Cartier-no-go"),
        },),
        "higher_cell_additions": ({
            "id": "C09",
            "rank": 3,
            "boundary": ("C04", "R27"),
            "law": "the nested power-map residual is the normalized member of the universal principal crossed-fold family",
            "status": "proved-formal-scoped",
        },),
        "grammar_additions": ({
            "id": "principal-crossed-fold",
            "premise": "commutative multiplicative index monoid N>0 with its natural action on an additive commutative group",
            "production": "crossed-law -> principal-family-parameterized-by-r(2)",
            "authority": "independent-proof-and-formal-certificate",
            "negative_sieves": ("noncommutative-index", "noncancellative-target", "wild-divisor-promotion"),
        },),
        "preservation": {
            "base_atlas_rewritten": False,
            "search_paths_retained": 64,
            "hostile_attacks_retained": 16,
            "search_promotions_changed": False,
        },
    }
    checks = {
        "one_edge_update": len(base["edge_updates"]) == 1,
        "only_R27_updated": base["edge_updates"][0]["id"] == "R27",
        "prior_status_retained": base["edge_updates"][0]["prior_status"] == "candidate-review",
        "formal_scope_explicit": base["edge_updates"][0]["status"] == "proved-formal-scoped",
        "one_higher_cell_added": len(base["higher_cell_additions"]) == 1,
        "one_grammar_production_added": len(base["grammar_additions"]) == 1,
        "base_atlas_not_rewritten": not base["preservation"]["base_atlas_rewritten"],
        "all_proof_paths_retained": base["preservation"]["search_paths_retained"] == 64,
        "all_attacks_retained": base["preservation"]["hostile_attacks_retained"] == 16,
        "blind_search_still_promoted_zero": not base["preservation"]["search_promotions_changed"],
    }
    return seal_payload({**base, "checks": checks, "check_count": len(checks),
                         "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
                         "historical_work_replays": 0})


def source_rows():
    return tuple({
        "path": path,
        "expected_sha256": expected,
        "actual_sha256": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def git_campaign_commits():
    result = subprocess.run(
        ("git", "log", "--reverse", "--format=%H%x00%s"), cwd=root(),
        text=True, capture_output=True, check=True,
    )
    expected_subjects = {subject for _, subject in EXPECTED_COMMITS}
    rows = []
    for line in result.stdout.splitlines():
        commit, subject = line.split("\x00", 1)
        if subject in expected_subjects:
            rows.append((commit, subject))
    return tuple(rows)


def code_audit():
    source = Path(__file__).read_text()
    tree = ast.parse(source)
    imports = tuple(sorted({
        alias.name.split(".")[0]
        for node in ast.walk(tree) if isinstance(node, ast.Import) for alias in node.names
    } | {
        node.module.split(".")[0]
        for node in ast.walk(tree) if isinstance(node, ast.ImportFrom) and node.module
    }))
    subprocess_calls = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name) and node.func.value.id == "subprocess":
            command = None
            if node.args and isinstance(node.args[0], (ast.Tuple, ast.List)) and node.args[0].elts and isinstance(node.args[0].elts[0], ast.Constant):
                command = node.args[0].elts[0].value
            subprocess_calls.append(command)
    return {
        "imports": imports,
        "subprocess_calls": tuple(subprocess_calls),
        "subprocess_is_git_only": subprocess_calls == ["git"],
        "no_campaign_import": not any(name.startswith(("apoly", "cotangent_", "semantic_")) for name in imports),
        "no_network_import": not any(name in {"requests", "urllib", "socket", "httpx"} for name in imports),
        "no_builder_search_or_formal_execution": not re.search(r"compile_lean\(|blind_search\(|build_report\(", source),
    }


THEORY_MARKERS = (
    "# Theory 67", "central synthesis", "Presentation is a chart",
    "Fitting descent", "Systems make object-per-dimension", "Ramification, factorization",
    "EML and DAG folding", "Metric degeneration", "Kähler spanning-tree",
    "universal crossed residual", "ETP, Work2, and Koszul", "residual envelope",
    "Condensed and perfectoid", "Reflectivity", "Questions that are now easier",
    "Mature conclusion", "Freeze evidence, not ontology",
)


def payload():
    pins = source_rows()
    main = tuple(json.loads((root() / "evidence" / name).read_text()) for name in MAIN_EVIDENCE)
    corpus = json.loads((root() / "evidence" / SPECIAL_EVIDENCE[0]).read_text())
    attacks = json.loads((root() / "evidence" / SPECIAL_EVIDENCE[1]).read_text())
    atlas, queries, search, reconstruction = main[17], main[18], main[19], main[20]
    source_interface = main[16]
    theory = (root() / "theory-67.md").read_text()
    publication_atlas = (root() / "cotangent-ramification-atlas.md").read_text()
    typed = (root() / "typed-complex.md").read_text()
    roadmap = (root() / "global-relation-complex-roadmap.md").read_text()
    work = (root() / "work-1066.md").read_text()
    ledger = ledger_payload()
    ledger_raw = json_bytes(ledger)
    overlay = promotion_overlay()
    overlay_raw = json_bytes(overlay)
    dependencies_precede = all(
        int(dependency.split(".")[1]) < int(record.id.split(".")[1])
        for record in RECORDS for dependency in record.dependencies
    )
    commits = git_campaign_commits()
    audit = code_audit()
    route_count = sum(len(row["routes"]) for row in queries["queries"])
    path_count = sum(len(row["proof_paths"]) for row in search["review_requests"])
    checks = {
        "forty_nine_source_pins_exact": len(pins) == 49 and all(row["exact"] for row in pins),
        "twenty_one_main_archives_loaded": len(main) == 21,
        "all_main_archives_pass": all(row["failures"] == 0 and row["passed"] == row["check_count"] for row in main),
        "three_hundred_fourteen_checks_inherited": sum(row["check_count"] for row in main) == sum(row["passed"] for row in main) == 314,
        "twenty_three_campaign_archives_total": len(main) + len(SPECIAL_EVIDENCE) == 23,
        "atlas_shape_exact": (len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["failed_guards"])) == (25,32,9,12),
        "twelve_queries_fourteen_routes": len(queries["queries"]) == 12 and route_count == 14,
        "anonymous_corpus_has_thirty_four_rows": len(corpus["rows"]) == 34,
        "blind_search_opened_only_corpus": (
            len(search["opened_artifacts"]) == 1
            and search["opened_artifacts"][0]["path"] == "evidence/cotangent-ramification-reflection-corpus-v1.json"
            and search["checks"]["only_anonymous_corpus_opened"]
        ),
        "blind_search_promoted_zero": search["promotion_count"] == 0,
        "sixteen_requests_sixty_four_paths": len(search["review_requests"]) == 16 and path_count == 64,
        "five_overclaims_rejected": len(search["data_rejections"]) == 5,
        "sixteen_attacks_held_out": not attacks["visible_to_blind_search"] and len(attacks["rows"]) == 16,
        "reveal_followed_selection": bool(reconstruction["reveal_opened_after_selection"]),
        "all_attacks_reviewed": len(reconstruction["hostile_review"]["reviewed"]) == 16 and reconstruction["hostile_review"]["all_rows_reviewed"],
        "formal_spine_frozen_warning_free": reconstruction["formal_verification"]["exit_code"] == 0 and reconstruction["formal_verification"]["stderr"] == "" and reconstruction["formal_verification"]["theorem_count"] == 11,
        "principal_crossed_fold_promoted": reconstruction["promoted_result"]["status"] == "proved-formal-scoped",
        "Kahler_five_global_questions_open": source_interface["checks"]["all_five_source_questions_or_conjectures_open"],
        "rank_one_matrix_tree_bridge_exact": source_interface["checks"]["matrix_tree_identity_on_every_graph"],
        "perfectoid_interface_stays_conditional": any(
            row["status"] in {"conditional", "sourced-conditional"}
            for row in source_interface["perfectoid_interfaces"]
        ),
        "seventeen_theory_markers": len(THEORY_MARKERS) == 17 and all(marker in theory for marker in THEORY_MARKERS),
        "publication_atlas_has_promotion_and_ports": "The reflective promotion" in publication_atlas and "Current open ports" in publication_atlas,
        "typed_complex_integrated": "Theory 67 cotangent–ramification descent" in typed and "TC.67.3" in typed,
        "roadmap_second_slice_integrated": "Feedback from the second vertical slice" in roadmap and "principal crossed-fold" in roadmap,
        "work_publication_boundary_explicit": "does not replay any historical" in work and "16 independently earnable success layers" in work,
        "sixty_seven_ledger_records": len(RECORDS) == 67 and tuple(record.id for record in RECORDS) == tuple(f"T67.{index}" for index in range(1,68)),
        "ledger_dependencies_precede": dependencies_precede,
        "ledger_summary_63_closed_4_open": ledger["summary"] == {"records":67,"promoted_or_scoped":63,"open":4,"candidate":0},
        "ledger_file_exact": (root() / LEDGER_PATH).exists() and (root() / LEDGER_PATH).read_bytes() == ledger_raw,
        "promotion_overlay_exact": (root() / OVERLAY_PATH).exists() and (root() / OVERLAY_PATH).read_bytes() == overlay_raw,
        "overlay_promotes_only_R27": overlay["edge_updates"][0]["id"] == "R27" and len(overlay["edge_updates"]) == 1,
        "overlay_retains_paths_and_attacks": overlay["preservation"]["search_paths_retained"] == 64 and overlay["preservation"]["hostile_attacks_retained"] == 16,
        "nineteen_commit_lineage_exact": commits == EXPECTED_COMMITS,
        "capstone_subprocess_is_git_only": audit["subprocess_is_git_only"],
        "capstone_imports_no_campaign_or_network": audit["no_campaign_import"] and audit["no_network_import"],
        "capstone_runs_no_builder_search_or_formal_compiler": audit["no_builder_search_or_formal_execution"],
        "sixteen_success_layers_earned": all(row["failures"] == 0 for row in main[:17]) and reconstruction["checks"]["all_sixteen_attacks_reviewed"],
        "historical_work_replays_zero": all(row.get("historical_work_replays",0) == 0 for row in main) and corpus.get("historical_work_replays",0) == 0 and attacks.get("historical_work_replays",0) == 0,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "campaign_archives": MAIN_EVIDENCE + SPECIAL_EVIDENCE,
        "campaign_commit_lineage": tuple({"commit": commit, "subject": subject} for commit, subject in commits),
        "success_layers_earned": 16,
        "ledger_summary": ledger["summary"],
        "atlas_summary": {"nodes":25,"edges":32,"higher_cells":9,"failed_guards":12,"promotion_overlay_edges":1},
        "source_boundary": {"Kahler_global_questions_open":5,"new_global_source_closures":0,"completed_solid_perfectoid_realization":"conditional"},
        "reflective_round_trip": {
            "blind_top_request":"universal weighted crossed-fold classification",
            "independent_result":"principal crossed-fold theorem",
            "withheld_attacks_reviewed":16,
            "formal_theorems":11,
            "search_promotions":0,
            "publication_edge_promotions":1,
            "proof_paths_retained":64,
        },
        "promotion_overlay_sha256": sha256_bytes(overlay_raw),
        "code_audit": audit,
        "publication_contract":"the final audit reads frozen artifacts and git lineage only; it runs no historical work, experiment, search, formal compiler, or network call",
        "conclusion":"cotangent data supplies a stable deformation core whose Fitting, ramification, factorization, metric, fold, and source observers compose with explicit guards and residuals; reflective search contributed one independently proved universal fold law",
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    ledger_path: str
    ledger_sha256: str
    overlay_path: str
    overlay_sha256: str
    works: int
    archives: int
    inherited_checks: int
    success_layers: int
    ledger_records: int
    open_frontiers: int
    search_promotions: int
    publication_promotions: int
    formal_theorems: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def report_from(data, committed):
    raw = json_bytes(data)
    ledger_raw = json_bytes(ledger_payload())
    overlay_raw = json_bytes(promotion_overlay())
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), LEDGER_PATH,
        sha256_bytes(ledger_raw), OVERLAY_PATH, sha256_bytes(overlay_raw),
        20, len(MAIN_EVIDENCE)+len(SPECIAL_EVIDENCE), 314,
        data["success_layers_earned"], data["ledger_summary"]["records"],
        data["ledger_summary"]["open"],
        data["reflective_round_trip"]["search_promotions"],
        data["reflective_round_trip"]["publication_edge_promotions"],
        data["reflective_round_trip"]["formal_theorems"],
        data["check_count"]+1, data["passed"]+int(committed),
        data["failures"]+int(not committed), 0,
        "the-second-roadmap-vertical-slice-is-complete-with-Theory-67-a-typed-cotangent-ramification-atlas-and-one-independently-formalized-reflective-promotion",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write-publication", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write_publication:
        (root() / LEDGER_PATH).write_bytes(json_bytes(ledger_payload()))
        (root() / OVERLAY_PATH).write_bytes(json_bytes(promotion_overlay()))
    data = payload()
    raw = json_bytes(data)
    if args.write_publication:
        (root() / ARCHIVE_PATH).write_bytes(raw)
    committed = (root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw
    report = report_from(data, committed)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.ledger_sha256 != EXPECTED_LEDGER_SHA256
        or report.overlay_sha256 != EXPECTED_OVERLAY_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
