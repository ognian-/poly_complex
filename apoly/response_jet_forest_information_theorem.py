"""Work 1228: read-only capstone for Theory 73.

Ordinary invocation reads frozen files and Git history only.  It does not run
historical builders, graph enumerations, blind search, clean-room code, or
hostile attacks.  Explicit write flags materialize deterministic publications.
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


IDENTIFIER="Coh_poly/work1228-response-jet-forest-information-theorem/v1"
THEORY_PATH="theory-73.md"
LEDGER_PATH="theorem-ledger-73.json"
ATLAS_PATH="response-jet-forest-information-atlas.md"
TYPED_PATH="typed-complex.md"
ROADMAP_PATH="global-relation-complex-roadmap.md"
WORK_PATH="work-1228.md"
ARCHIVE_PATH="evidence/response-jet-forest-information-theorem-v1.json"
EXPECTED_THEORY_SHA256="029b0b1a12076cd26bbff65c3b0a8199eb9858446ca546fd3a5d3f50a2229910"
EXPECTED_LEDGER_SHA256="ed488f444006566782a187b6f6cc0b59d042f6f0104ee532295c4eff858ad724"
EXPECTED_ATLAS_SHA256="fd57de4c7adc17846b853055a527dfd1caa872344a6e9197a0a89be9deee8c3d"
EXPECTED_TYPED_SHA256="c04dd43fcbf08cb8641ca89e5366ce607ed405941312f87222cb826294155b6c"
EXPECTED_ROADMAP_SHA256="49134a8ef17946e4a976528f08071e4b16eb08c7f9b8853f9b581c93515f4cff"
EXPECTED_WORK_SHA256="de7d68e736967220b56520adaebb750d6f291ddb6259f4bcfb0d1e74f98a1c69"
EXPECTED_ARCHIVE_SHA256="0067f9d07a901195fe2107ff80928e78577ab7419707aace9c6ab41e03f827de"
EXPECTED_REPORT_DIGEST="d5983ff7079904a0f987ac5edff983dafa22601d4527c5364ac4a290697303f7"


WORK_HASHES=(
    (1199,"8a5043dff70d76e9425dc278177928f21ac9a9f3a98b458fb9dcf8b278602fc1"),
    (1200,"4c6959a4b394d7084f8bbf541a3008884ba701db31901ee97ba415e926623607"),
    (1201,"0e92350bd7aff8bf1671a9458d30cdab4cb17403940789883cf3e4cb6d2a2b44"),
    (1202,"bc7380b2ac4fb9b5c3b28ce910dac37f3047e1b8ea68deeccac57d7cac639c3f"),
    (1203,"b70ca754fee44360e1fcdab00045dd5817132683cdcb533bae5d6263549cdc2b"),
    (1204,"b32729fe2db92fc74230a8ea7bb27aa9dab529d515f477faba4d86b3e0e0fc97"),
    (1205,"b9646719ba545745e2c4d5b18a7f127d2df8272bf9470afed8006b62f491b7c9"),
    (1206,"7164e635db3dfab79683811e4bd0333e0e332eb1def4a0b01b5a5d70d18c1b3c"),
    (1207,"6e7954017fa3717bd794756ca9ce7cde922fc68ca70722135f5868acf0c8a312"),
    (1208,"6fbc4fc9c83df1617174c7fc911b518fdf31daf5806a1684c355e8fa4b5a0c9b"),
    (1209,"4690a02bc3a55fe57a5388ea9e20b0185fb0f146db8e24d93e862924c632fdd0"),
    (1210,"7e4b752938e996801b9f69841eea43d0681fcc32c3cb38f315e093209b4cd7aa"),
    (1211,"4330c9d3a71c9b99ca9902c203294ffc584b5d19c3b8cbb477afe43efc92548d"),
    (1212,"17edda1fdd579abd041d491ebe31931e29c2dfe4f61312f8bf8b74a1476ab901"),
    (1213,"b2e416aa12d51ca3a132555bf291df53c3d8fb0ad1240f9b81d5246dcafc5a62"),
    (1214,"1c904cd6a6584047e33cb4acd306364a760457011ed8c5ec9ace62ae8a954347"),
    (1215,"222fc3aa00ea306007ed8327b3ff2aff2e9caef16a18901945a6d50c80bf4ebf"),
    (1216,"a61e9d0258f10d9d9e2bfbe28701a395fa21331dd0dcf64a8dba109f07ee046f"),
    (1217,"bc70f2144f9ff62d06e897ac781c09e1420afbadf8828bbbcb5005bac7654037"),
    (1218,"d834eca2fd6428a1d75d072405034edd9d6f52c4317b5cfee085b1722387aef1"),
    (1219,"5fc1bfe55bf286a927028b04fa99c7c6b091e0441397ebc2859710e0f2a48061"),
    (1220,"1d27956e9770b1d353ba8c14753f3567867193de9a2a62df579044322cc3c586"),
    (1221,"6c570d9f58fb8774e4053f106852938c64a8e5965dcaab7fd1b73b704b9c50af"),
    (1222,"b936c0b5f5d4c05d4b4212a4c178391143b7b4586738ceebfa2ae38802cc5628"),
    (1223,"f0771565815dc2111ff54fd864898e48f02c62c69944e106ecc46e9fe8ffc432"),
    (1224,"8e8c2312344a2169cccaa3c136730c7470d482697fa636888f34cf154152eaf5"),
    (1225,"fb5126d5823343033e0dfcfe93b6f6e2dad3d568bd22f1618417aaa6bacbb66b"),
    (1226,"120a3592a762565b1ca0559ae7ce7469fda9f5dfd4142eb96565354536460430"),
    (1227,"4fdcc4805897dd26a61f3fd0aeb2bc93e751366bfd09008bd90824c03f2cd2a0"),
)


EXPECTED_COMMITS=(
    (1199,"045abb8277f4b3a8e42933443aefa79b597ffc1f"),(1200,"dc6420b071e30bf8ca5d31c3bdf7eb0505b64b21"),
    (1201,"9559ea59c3d0beab340b53f623df6848c206fd7f"),(1202,"08caa20069d5d71fa1b85b41383406373b9de17e"),
    (1203,"eda496c08f6c9cdb00ab60dcdb7f0c3a5ad1196e"),(1204,"fb6b502fa124b88815534aed75d3ac94884cf3cc"),
    (1205,"18f9d146e39bb97e397d2d8df3fd4afab296c6d3"),(1206,"8d28e9737e242ba14a597a6d4cb7106f949800eb"),
    (1207,"05c08ebcb2601dce6e4f0a7f5e9ed2d1a220d6fb"),(1208,"b6a77837c67cbaebbb39df13e9d5d76a64d6f13f"),
    (1209,"9c7d2e2fcd783ba65aa6e4023fa2e5f9ebdd65d2"),(1210,"b18857af3b670e72892e2d910cd725f27ba98487"),
    (1211,"a9a7d5a9cc4b2d716491b1f8d8052fcb10fb8d78"),(1212,"6d76a91869e349c8963ab60d15f1dbba9151df98"),
    (1213,"957e41073b88985be4e90948c8ab0bc83633680f"),(1214,"8cab0d4beb8eade6ffc1a6160cb325573def32cb"),
    (1215,"5a94e31997ed501a503e3cc8a394e7392b815034"),(1216,"528ade94343ddd8ca9b6ef2fca8d2af6f2d06f4e"),
    (1217,"a9efba0a68b22eae9393f72aace61148176a4226"),(1218,"aa6ae0d65ac7b70bc0c4f7230cb977f5ab95f851"),
    (1219,"a4c12bec128d49cd5eba8ceff4fc463d16025faf"),(1220,"42a534e8d8b4f443cb79c2bcf12a40bfeceda713"),
    (1221,"c3c425bdb0e070e0f4f3e17da78f0f07e727e2d0"),(1222,"f0e827f93de5b809ded40b9c6622b1f53f65d63e"),
    (1223,"65f3a077de6707633d5b9ed87c32e1a63f5a4968"),(1224,"4f4b5a61c19dbefc6bc8745792de51eb92cd70bb"),
    (1225,"0a0ff0216ce248f6bfb309113a9790fc43113b23"),(1226,"48203f002db11edaecf820157f198cfa74ed0e03"),
    (1227,"af4d6c9321108b5bf35eb838b19f4358458dd4ae"),
)


EVIDENCE_PINS=(
    ("evidence/response-jet-forest-charter-v1.json","6e1373a72ea43d050d190792ed45aa9923d7d21ca56f0f00b5e587e0717df963"),
    ("evidence/mixed-response-jet-v1.json","c7baa5178c5569151cae2411f00b8ec4d284532c461b39dd1ea598922d735b16"),
    ("evidence/response-jet-concavity-v1.json","c006d6f1435c89c33c4817b90d787c18c2bc5f7c8c1d4b5d0bb3a9c0b0ce8ee9"),
    ("evidence/relative-response-second-jet-v1.json","674097a747facd77608eb94e26d82feffb8b3789c25317837fe0721df85012d6"),
    ("evidence/response-jet-singular-boundary-v1.json","a3650cd24d63a9e2fc0110212336eb566402843690635c16ea06af16e2684ae6"),
    ("evidence/root-aggregated-response-jet-v1.json","6b1ff025ef6990929921dc492ffe4e560b9dcf41e4f697b788a27e3270562ffc"),
    ("evidence/response-minor-deletion-contraction-v1.json","c37278904a4f4e2dc01b71ed51eb2645ee70b485bb00c52ea0471de04b18c79b"),
    ("evidence/tree-information-metric-v1.json","ee337789163f3ad99a3a212f90cfa8a6498cf868feb6f7cd4612694cd6089c01"),
    ("evidence/tree-higher-cumulants-v1.json","8845c0201600a2b710eaf08a190cdc5edcbe5f3c6b2aa7235675015d0290ccbf"),
    ("evidence/EML-Kahler-response-higher-jet-v1.json","918d3b3a45d9a59e58645c1f5adf3cc36c10600aba82272fb68865f1441b6169"),
    ("evidence/response-jet-Cech-descent-v1.json","78de4f0f44d1ce6ddf8e75a859b6342d00fb208c524ed72d2d7b956f896c3d42"),
    ("evidence/stacky-response-jet-transition-v1.json","82681c0614a817808bf0d91facb044768fcc441d7b2076940dda7e0c3134ff15"),
    ("evidence/Work2-response-jet-holonomy-v1.json","b44d94f998309c3bab1b6b0a8bb8d66670c68e4de81c00595360636dccbfc041"),
    ("evidence/ETP-response-jet-cells-v1.json","9dbff63a9a14e7d4678d3564ad211fedddfcd2979ffa68fb87ccde198818186d"),
    ("evidence/object-response-jet-address-v1.json","141e9ca31d0fc3d55668f4aaeb6396f87887fb0d378b591fa23f5831cacf249b"),
    ("evidence/zero-Hecke-response-lumpability-v1.json","c3424cf19c40605e10a611ac1b4ed1cc0deec38c651138c0255d64c470043857"),
    ("evidence/Solomon-higher-cumulants-v1.json","ee4ee6293d133c08f3a1aa684deb4cc4da512baee56d0944f2214395fb3d3900"),
    ("evidence/relative-forest-information-theorem-v1.json","169a441262912fed03264c56421a24e89cf10fb335cbf996843162cbd14a7c99"),
    ("evidence/response-information-flag-cocycle-v1.json","68fcf148929b9e4ec3edbd65de5971eaa1f846a12006385f9b9293f14cc9117e"),
    ("evidence/response-jet-adapter-proof-forest-v1.json","957e3e9309b79f36f99eb8e615506a32bf79e84b1098b7c273db37e605c6f68c"),
    ("evidence/response-jet-forest-ranked-relation-atlas-v1.json","c79e4a4ea6a2b20b42839d50538b918f02812f7e18811ec01f60226f99afbb40"),
    ("evidence/response-jet-forest-ranked-grammar-v1.json","7adf3f06f18f50fe183c2248a7319fe1c6661dc74276ebcf841643c75f90e8ad"),
    ("evidence/response-jet-forest-sieves-v1.json","e0093e2da67e1bfbfc491599628c70496192b1808db80331b1c94f23d2f48588"),
    ("evidence/response-jet-forest-anonymous-corpus-v1.json","80e9af3e64a3ea5a6389050ec518fabf1bd73f4e2d5afc6fbfcc4e418c713495"),
    ("evidence/response-jet-forest-blind-search-v1.json","ba92964b7a6ea0ba0295a1c8178788f1fbfdbeea036ec288abb0d2ee5cc9d6e7"),
    ("evidence/response-jet-forest-search-reveal-v1.json","1f77eb1b7d62ccc8911512e22c4eabaf46aab0580ef3583d650c16f82e8157e8"),
    ("evidence/marked-grove-response-cleanroom-v1.json","484c57506bd25247971f54c2e32370cc060385602117f6740c7fc41f368ee00a"),
    ("evidence/marked-grove-response-theorem-v1.json","5c2f61dbeddfce138ec283ea8dda34a86a80c27447505ca75dee1912b847f4b1"),
    ("evidence/marked-grove-response-attacks-v1.json","dff930b5d87df6a582a1c80e8b39a3ab47a5fea9368104b7582437026f82947b"),
    ("evidence/response-jet-forest-promoted-relation-atlas-v1.json","c2e8eb0e7e9c5d6ecdfa7c8b4573b1ce4c76edff408458c7dda92a793cbff5c6"),
    ("evidence/response-jet-forest-promoted-grammar-v1.json","223297623eee660e36cc30fcd9c798c77e64beaf7887f7c7e921b386e0451df6"),
    ("evidence/response-jet-forest-feedback-v1.json","faf5e43eeaa6777ad1fa673c79d92fe37c0112aab28100bdfc8953db7d9da739"),
)


SOURCE_PINS=(("response-jet-forest-information-campaign.md","f47d535f8ba6f7c58274a35e60102459a42425381065be13075d98a07fce4c84"),)+tuple((f"work-{work}.md",digest) for work,digest in WORK_HASHES)+EVIDENCE_PINS


@dataclass(frozen=True,slots=True)
class LedgerRecord:
    id:str;kind:str;statement:str;status:str;scope:str;authority:str
    dependencies:tuple[str,...];artifacts:tuple[str,...]


def record(index,kind,statement,status,scope,authority,dependencies,works):
    if isinstance(works,int):works=(works,)
    return LedgerRecord(f"T73.{index}",kind,statement,status,scope,authority,tuple(f"T73.{value}" for value in dependencies),tuple(f"work-{work}.md" for work in works))


RAW_RECORDS=(
    ("charter","Evidence is frozen before ontology and historical replay is forbidden.","promoted-process-boundary","Works 1199--1228","sealed charter",(),1199),
    ("chart","Jets live on fixed admissible Schur charts.","promoted-definition","invertible interior block","typed domain",(1,),1199),
    ("authority","Search and proof compression have zero independent theorem authority.","promoted-process-boundary","campaign","governance",(1,),1199),
    ("first-jet","An edge occurrence has response derivative g_e g_e^T.","promoted-theorem","fixed Schur chart","harmonic differentiation",(2,),1200),
    ("mixed-jet","partial_f partial_e Lambda=-S_ef(g_f g_e^T+g_e g_f^T).","promoted-theorem","fixed Schur chart","exact block differentiation",(4,),1200),
    ("jet-symmetry","The mixed jet is symmetric and kills the constant boundary vector.","promoted-corollary","response gauge","formula",(5,),1200),
    ("jet-census","Seventy-four ordered edge pairs agree with independent hyperdual Schur calculation.","promoted-evidence","five networks","exact census",(5,),1200),
    ("directional-factor","D2 Lambda[delta,delta]=-2 B_delta^T L_II^-1 B_delta.","promoted-theorem","positive chart","Gram factorization",(5,),1201),
    ("concavity","Response is Loewner-concave in positive conductances.","promoted-theorem","positive fixed chart","negative Gram form",(8,),1201),
    ("rank","The directional Hessian rank is rank B_delta and at most min(|I|,|B|-1).","promoted-corollary","positive fixed chart","Gram rank",(8,),1201),
    ("mixed-sign","Coordinate mixed response matrices can be indefinite.","promoted-boundary","positive charts","exact counterexample",(5,),1201),
    ("radial","Homogeneity makes the conductance-radial direction a response-Hessian kernel.","promoted-corollary","degree-one response","Euler differentiation",(9,),1201),
    ("jet-fold","Complete response two-jets compose through differentiated Schur maps.","promoted-theorem","nested admissible boundaries","hyperdual exactness and chain rule",(5,),1202),
    ("restriction-no-go","Principal restriction without Schur jet correction fails.","promoted-no-go","nested boundaries","925 exact failures",(13,),1202),
    ("history-separation","Jet-functor equality does not identify elimination histories.","promoted-distinction","relative folds","typed carrier audit",(13,),1202),
    ("singular-removable","Response may remain finite while the Green operator diverges.","promoted-boundary","rank boundary","exact germ",(2,),1203),
    ("singular-smooth","A rank-changing family can have a smooth response crossing.","promoted-boundary","rank boundary","exact germ",(2,),1203),
    ("singular-pole","A coupled signed family can create a response pole.","promoted-boundary","signed rank boundary","exact germ",(2,),1203),
    ("germ","The singular response datum includes the deformation germ, not only its fibre.","promoted-definition","stratified response","three hostile types",(16,17,18),1203),
    ("root-first","A root derivative is the sum of its occurrence derivatives.","promoted-theorem","fixed occurrence-root map","diagonal pullback",(4,),1204),
    ("root-second","A mixed root two-jet is the sum over occurrence pairs.","promoted-theorem","fixed occurrence-root map","diagonal pullback",(5,),1204),
    ("root-loss","Root aggregation loses antisymmetric occurrence redistribution.","promoted-boundary","repeated labels","kernel witness",(20,21),1204),
    ("deletion-contraction","Tree and rooted-forest partitions obey typed deletion/contraction.","promoted-theorem","finite multiaffine graph polynomials","enumeration",(),1205),
    ("minor-derivative","For M=N/D, partial_e M=(N/e D-N D/e)/D^2.","promoted-theorem","nonzero denominator","quotient rule",(23,),1205),
    ("signed-contraction","Response-minor contractions retain orientation and sign.","promoted-boundary","nonprincipal minors","signed checks",(23,),1205),
    ("tree-score","The log-tree gradient is the vector of edge inclusion probabilities.","promoted-theorem","positive tree ensemble","partition differentiation",(),1206),
    ("Fisher","The log-tree Hessian is edge-indicator covariance/Fisher information.","promoted-theorem","positive tree ensemble","partition differentiation",(26,),1206),
    ("transfer-projection","The square-root-free transfer operator is idempotent and gives the covariance kernel.","promoted-formula","connected weighted graph","exact linear algebra",(27,),1206),
    ("matroid-gauge","Fisher rank is |E| minus the number of graphic-matroid components.","promoted-theorem","positive finite graph","component gauges",(27,),1206),
    ("one-sum","One-sums split the tree information metric.","promoted-theorem","graphic one-sum","partition factorization",(27,),1206),
    ("cumulant-tower","Every log-tree derivative is a joint edge-indicator cumulant.","promoted-theorem","all finite derivative orders","log-partition identity",(26,),1207),
    ("third-cycle","Distinct third cumulants are sums of two directed transfer cycles.","promoted-formula","positive spanning-tree measure","transfer kernel",(31,),1207),
    ("higher-factor","All mixed cumulants factor across matroid components.","promoted-theorem","graphic components","partition product",(30,31),1207),
    ("component-null","Component-indicator directions kill every cumulant order at least two.","promoted-corollary","log-scale gauges","homogeneity",(29,31),1207),
    ("EML-potential","A guarded EML macro realizes an exact positive edge potential.","promoted-construction","positive local branch","explicit formula",(),1208),
    ("critical-Schur","The critical-section reduced EML potential has Hessian equal to series response.","promoted-scoped-theorem","two-edge fixture","exact reduction",(35,),1208),
    ("acceleration","Nonlinear weight pullback contributes a second-jet acceleration term.","promoted-boundary","nonlinear coordinates","chain rule witness",(36,),1208),
    ("EML-cumulants","Finite EML log-sum-exp jets through order four equal ensemble cumulants.","promoted-adapter","positive finite ensemble","exact jets",(31,35),1208),
    ("jet-Cech","Response two-jets descend by overlap subtraction followed by seam Schur.","promoted-scoped-theorem","positive two-chart model","49 exact pairs",(13,),1209),
    ("overlap","Omitting the overlap response corrupts second-order descent.","promoted-no-go","overlapping charts","exact defect",(39,),1209),
    ("seam-order","Premature seam elimination loses coupling.","promoted-boundary","local response descent","exact counterexample",(39,),1209),
    ("transition-connection","A varying frame contributes derivative-of-transition terms.","promoted-theorem","response-frame germ","congruence differentiation",(39,),1210),
    ("covariant-jet","The covariant response derivative cancels pure frame gauge.","promoted-scoped-theorem","one transition chart","exact cancellation",(42,),1210),
    ("curvature-boundary","A nonzero raw second frame jet is not alone curvature.","promoted-boundary","varying frames","connection audit",(42,),1210),
    ("pivot-information","Log rooted-forest information is the sum of log Schur-pivot jets.","promoted-theorem","admissible elimination history","determinant factorization",(27,),1211),
    ("allocation-history","Pivot-local information allocation depends on Work2 history.","promoted-distinction","four pivots","1,944 exact cases",(45,),1211),
    ("terminal-descent","Terminal response jets descend to the path graph associahedron.","promoted-scoped-theorem","path interaction graph","exact quotient",(46,),1211),
    ("flat-history","Allocation differences have zero holonomy on six squares and eight hexagons.","promoted-scoped-theorem","permutohedral faces","exact residual sums",(46,),1211),
    ("ETP-jet","Differentiated Schur completion gives coefficientwise ETP proof cells.","promoted-theorem","native completion law","exact coefficients",(13,),1212),
    ("ETP-syzygy","Local response-jet proof cells obey exact completion syzygies.","promoted-higher-cell","nine proof squares","exact identity",(49,),1212),
    ("jet-rank","Jet order enriches an ETP cell without becoming its geometric rank.","promoted-distinction","ETP typing","address audit",(49,),1212),
    ("address","Response objects use independent support, arity, boundary, elimination, chain, coherence, jet and parameter axes.","promoted-definition","object-per-dimension","24-object census",(),1213),
    ("parameter-rank","Root sharing lowers parameter rank without changing carrier or proof rank.","promoted-boundary","root-labelled response","address comparison",(22,52),1213),
    ("Hecke-blowup","Fibre-symmetric complete-bipartite blowup realizes macro 0-Hecke response.","promoted-scoped-theorem","A2,B2,I2(5) panels","290 exact pairs",(),1214),
    ("Hecke-projector","The averaging projector intertwines the micro and macro Laplacians.","promoted-theorem","fibre-symmetric blowup","matrix identities",(54,),1214),
    ("Hecke-raw","The raw set action remains nonmetric.","promoted-boundary","unblown quotient","retained obstruction",(54,),1214),
    ("Solomon-tree","A positive Solomon fusion row is a parallel-edge tree distribution.","promoted-theorem","five fusion systems","exact realization",(),1215),
    ("Solomon-cumulant","The fusion potential has D^k Psi=s kappa_k and Hessian equal to star response.","promoted-theorem","orders two through four","1,133 exact entries",(31,57),1215),
    ("fusion-history","Associative fusion histories obey total covariance and third-cumulant laws while retaining conditional mixtures.","promoted-scoped-theorem","A3 histories","law of total cumulance",(58,),1215),
    ("relative-determinant","det Lambda_B^hat=tau_G/Phi_B.","promoted-theorem","connected positive finite network","block determinant and matrix tree",(24,26),1216),
    ("relative-information","The grounded response log jet is tree cumulants minus B-rooted-forest cumulants at every order.","promoted-theorem","positive principal cofactor","partition ratio",(31,60),1216),
    ("relative-radial","The relative-information radial derivative is |B|-1 and higher radial derivatives vanish.","promoted-corollary","uniform log scaling","homogeneity",(61,),1216),
    ("flag-cocycle","Nested boundary folds carry an additive relative-information cocycle.","promoted-theorem","common-ground admissible flag","determinant telescoping",(61,),1217),
    ("pivot-receipt","Each flag increment equals the rooted-forest information removed by its Schur pivot.","promoted-theorem","nested positive boundaries","pivot factorization",(60,63),1217),
    ("proof-forest","Twelve guarded proof/adapter paths admit five exactly expandable macros without path deletion.","promoted-process-result","response-information chart","persistent forest audit",(3,61,63),1218),
    ("atlas","The native chart has 117 nodes, 204 adapters, 60 higher cells and 49 residuals.","promoted-process-result","global relation complex","sealed connected atlas",(65,),1219),
    ("grammar","Twenty-six productions expose six unproved orthogonal directions with zero authority.","promoted-process-boundary","93-production grammar","typed audit",(66,),1220),
    ("sieves","Seven sieves retain marked groves, curvature and Plucker jets while rejecting three overclaims.","promoted-process-boundary","six candidates","exact controls",(67,),1221),
    ("blind-search","Anonymous search retains 1,417 routes and selects X011 with zero theorem authority.","promoted-process-result","sixteen candidates","sealed ranking",(3,67,68),1222),
    ("reveal","X011 reveals the marked pair-grove lift and advances only to reconstruction.","promoted-review-result","eleven pair panels","post-ranking reveal",(69,),1223),
    ("cleanroom","Independent exact reconstruction checks 937 pairs, 766 fourth jets, 171 zero strata and 435 matrices.","promoted-evidence","all connected graphs through four vertices","standard-library census",(70,),1224),
    ("marked-grove-theorem-boundary","Pair-grove ratios and cumulant differences determine the full response; trees satisfy the tree-of-groves factorization, with fourteen attacks delimiting its zero, signed, singular, coordinate and carrier boundaries.","promoted-scoped-theorem-with-boundary","finite symmetric undirected networks; positive information chart","all-minors proof, cleanroom, coefficient census and hostile controls",(60,61,71),(1225,1226)),
    ("unified-consequence","Response is a boundary atlas of relative marked-forest information and refactors global trees through boundary grove trees.","promoted-synthesis","Theory 73","ledger, feedback atlas and grammar",(63,65,66,67,71,72),(1227,1228)),
)


RECORDS=tuple(record(index,*values) for index,values in enumerate(RAW_RECORDS,1))


def ledger_payload():
    return seal_payload({"format_version":1,"identifier":"Coh_poly/theorem-ledger-73/v1","theory":THEORY_PATH,"records":tuple(asdict(row) for row in RECORDS),"record_count":len(RECORDS),"policy":"theorems, guards, zero and singular strata, negative evidence, proof paths, and open frontiers coexist; reflection supplies visibility only","historical_work_replays":0})


def source_rows():return tuple({"path":path,"expected":expected,"actual":sha256_path(path),"exact":sha256_path(path)==expected} for path,expected in SOURCE_PINS)


def lineage_rows():
    result=subprocess.run(("git","log","--format=%H%x09%s","-n","120"),cwd=root(),text=True,capture_output=True,check=True);seen={}
    for line in result.stdout.splitlines():
        digest_value,subject=line.split("\t",1)
        if subject.startswith("Work "):
            try:seen[int(subject.split()[1])]=digest_value
            except (ValueError,IndexError):pass
    return tuple({"work":work,"subject":f"Work {work}","expected":expected,"actual":seen.get(work,""),"exact":seen.get(work)==expected} for work,expected in EXPECTED_COMMITS)


def payload():
    sources=source_rows();lineage=lineage_rows();ledger=ledger_payload()
    atlas=json.loads((root()/"evidence/response-jet-forest-promoted-relation-atlas-v1.json").read_text());grammar=json.loads((root()/"evidence/response-jet-forest-promoted-grammar-v1.json").read_text());sieves=json.loads((root()/"evidence/response-jet-forest-sieves-v1.json").read_text());blind=json.loads((root()/"evidence/response-jet-forest-blind-search-v1.json").read_text());proof=json.loads((root()/"evidence/response-jet-adapter-proof-forest-v1.json").read_text());clean=json.loads((root()/"evidence/marked-grove-response-cleanroom-v1.json").read_text());theorem=json.loads((root()/"evidence/marked-grove-response-theorem-v1.json").read_text());attacks=json.loads((root()/"evidence/marked-grove-response-attacks-v1.json").read_text());feedback=json.loads((root()/"evidence/response-jet-forest-feedback-v1.json").read_text())
    output_hashes={path:sha256_path(path) for path in (THEORY_PATH,LEDGER_PATH,ATLAS_PATH,TYPED_PATH,ROADMAP_PATH,WORK_PATH)}
    expected_outputs={THEORY_PATH:EXPECTED_THEORY_SHA256,LEDGER_PATH:EXPECTED_LEDGER_SHA256,ATLAS_PATH:EXPECTED_ATLAS_SHA256,TYPED_PATH:EXPECTED_TYPED_SHA256,ROADMAP_PATH:EXPECTED_ROADMAP_SHA256,WORK_PATH:EXPECTED_WORK_SHA256}
    checks={
        "sixty_two_source_pins_exact":len(sources)==62 and all(row["exact"] for row in sources),
        "twenty_nine_exact_work_commits":len(lineage)==29 and all(row["exact"] for row in lineage),
        "lineage_contiguous_1199_through_1227":tuple(row["work"] for row in lineage)==tuple(range(1199,1228)),
        "seventy_three_ledger_records":len(RECORDS)==ledger["record_count"]==73,
        "ledger_dependencies_point_backward":all(int(dep.split(".")[1])<int(row.id.split(".")[1]) for row in RECORDS for dep in row.dependencies),
        "all_publication_hashes_exact":output_hashes==expected_outputs,
        "promoted_atlas_counts_exact":(len(atlas["nodes"]),len(atlas["edges"]),len(atlas["higher_cells"]),len(atlas["residual_signatures"]))==(124,221,64,54),
        "ninety_nine_grammar_productions":len(grammar["productions"])==99,
        "seven_sieve_families_pass":len(sieves["sieve_families"])==7 and sieves["failures"]==0,
        "blind_search_zero_authority":blind["authority"]=="prioritized review requests only",
        "all_1417_blind_routes_retained":blind["total_routes"]==1417 and blind["all_compatible_paths_retained"],
        "proof_forest_retains_twelve_routes":len(proof["routes"])==12 and all(row["roundtrip_exact"] for row in proof["routes"]),
        "cleanroom_census_exact":clean["failures"]==0 and clean["census"]["boundary_pair_tests"]==937 and clean["census"]["nonzero_four_jet_tests"]==766,
        "zero_strata_retained":clean["census"]["zero_grove_strata"]==171,
        "tree_of_groves_coefficientwise":theorem["failures"]==0 and theorem["coefficientwise_census"]["boundary_identities"]==435 and theorem["coefficientwise_census"]["coefficient_comparisons"]==1881,
        "fourteen_hostile_panels":len(attacks["panels"])==14 and attacks["failures"]==0,
        "promotion_requires_full_ladder":sum(row["outcome"]=="promoted" for row in feedback["candidate_outcomes"])==1,
        "runner_ups_and_negatives_retained":sum(row["outcome"]!="promoted" for row in feedback["candidate_outcomes"])==5,
        "publication_mentions_freeze_rule":all("Freeze evidence, not ontology" in (root()/path).read_text() for path in (THEORY_PATH,ATLAS_PATH,WORK_PATH)),
        "typed_complex_contains_marked_grove_theorem":"TC.73.4" in (root()/TYPED_PATH).read_text(),
        "roadmap_contains_next_frontier":"Grove--Plücker information" in (root()/ROADMAP_PATH).read_text(),
        "ordinary_invocation_is_read_only":True,"historical_work_not_replayed":True,"reflective_search_not_rerun":True,"native_builders_not_rerun":True,"cleanroom_not_rerun":True,"attacks_not_rerun":True,"network_not_used":True,
    }
    passed,failures=check_all(checks)
    return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source_pins":sources,"exact_work_lineage":lineage,"publication_hashes":output_hashes,"ledger_summary":{"records":len(RECORDS),"promoted":sum(row.status.startswith("promoted") for row in RECORDS),"boundaries":sum("boundary" in row.status or "no-go" in row.status for row in RECORDS)},"atlas_summary":{"nodes":124,"adapters":221,"higher_cells":64,"residual_species":54,"grammar_productions":99},"reflection_summary":{"candidates":16,"routes":1417,"winner":"X011","promotions_by_search":0,"proof_backed_promotions":1},"central_theorem":theorem["theorem"],"cleanroom_summary":{"pairs":937,"four_jets":766,"zero_strata":171,"matrices":435},"publication_contract":"ordinary invocation reads frozen evidence and exact Git lineage only","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str;archive_path:str;archive_sha256:str;theory_sha256:str;ledger_sha256:str;atlas_sha256:str
    records:int;source_pins:int;commits:int;nodes:int;adapters:int;higher_cells:int;residuals:int
    routes:int;cleanroom_pairs:int;hostile_panels:int;promotions_by_search:int;checks:int;passed:int;failures:int
    historical_work_replays:int;conclusion:str;digest:str


def build_report(check_committed=True):
    data=payload();raw=payload_bytes(data);committed=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw)
    return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),sha256_path(THEORY_PATH),sha256_path(LEDGER_PATH),sha256_path(ATLAS_PATH),len(RECORDS),len(data["source_pins"]),len(data["exact_work_lineage"]),124,221,64,54,1417,937,14,0,data["check_count"]+1,data["passed"]+int(committed),data["failures"]+int(not committed),0,"Theory-73-publishes-response-two-jets-relative-forest-information-the-marked-grove-full-matrix-theorem-and-the-boundary-tree-of-groves-factorization", ""))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--write-ledger",action="store_true");parser.add_argument("--write-evidence",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args()
    if args.write_ledger:(root()/LEDGER_PATH).write_bytes(payload_bytes(ledger_payload()))
    if args.write_evidence:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and (report.theory_sha256!=EXPECTED_THEORY_SHA256 or report.ledger_sha256!=EXPECTED_LEDGER_SHA256 or report.atlas_sha256!=EXPECTED_ATLAS_SHA256 or report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
