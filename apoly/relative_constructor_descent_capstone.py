"""Work 1046: read-only publication audit for Theory 66.

The final invocation reads frozen artifacts and uses subprocess only for
read-only git lineage queries.  It does not import or execute builders,
searches, formal compilers, or network clients.  ``--write-publication`` is a
one-time mechanical publisher for the ledger and this capstone archive.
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


IDENTIFIER = "Coh_poly/work1046-relative-constructor-descent-capstone/v1"
ARCHIVE_PATH = "evidence/relative-constructor-descent-capstone-v1.json"
LEDGER_PATH = "theorem-ledger-66.json"
EXPECTED_ARCHIVE_SHA256 = "a24381f08c63e195801cd88ac34415816018186122ee0f495f4bb8cd1335e4cc"
EXPECTED_LEDGER_SHA256 = "44627413a8d5a8a997957089a694b1b419d79bc06ce5715dda2f225817f02fc8"
EXPECTED_REPORT_DIGEST = "4b2c3726efbddeed5a2151abbde47cd91ecab798ca55b5ff171427e2281dab17"

MAIN_EVIDENCE = (
    "relative-constructor-descent-charter-v1.json",
    "cellular-chain-cosheaf-v1.json",
    "two-chart-constructor-descent-v1.json",
    "Cech-cellular-totalization-v1.json",
    "derived-filler-groupoid-v1.json",
    "nonlinear-relative-flux-descent-v1.json",
    "ETP-constructor-descent-v1.json",
    "Work2-polygraphic-overlap-v1.json",
    "Hodge-filler-selector-v1.json",
    "Hodge-selector-controls-v1.json",
    "EML-branch-Cech-axis-v1.json",
    "operadic-factorization-descent-v1.json",
    "stable-solid-cellular-lift-v1.json",
    "Kahler-solid-source-interface-audit-v1.json",
    "relative-descent-relation-atlas-v1.json",
    "relative-descent-atlas-queries-v1.json",
    "relative-descent-blind-search-v1.json",
    "relative-residual-envelope-reconstruction-v1.json",
)
SPECIAL_EVIDENCE = (
    "relative-descent-reflection-corpus-v1.json",
    "relative-descent-reflection-attacks-v1.json",
)

SOURCE_PINS = (
    ("work-1027.md", "f7a7a5080e6a2919df07330ffc05c6f8784fd5044d8272df40c91b563d09248f"),
    ("work-1028.md", "a8ab76709903ec36d705495789ddc3439792ad2f5acf21a131f23d6153bf0a8f"),
    ("work-1029.md", "6c83d85c515b40450532747674f0ab0583aa26f137ecf6c4a2144bdcf192043c"),
    ("work-1030.md", "c8cb9c297d8fb2d005526e8594db379802dca5dc8bc6cce409ed1d24d4fc0b2e"),
    ("work-1031.md", "66d4304a2c9d37c33096e7b9a3738c147cc168e3ac064bbea5a1c7893c9f7d89"),
    ("work-1032.md", "f3aad768bbde5045f44262265e50c9f848c2b211457fb2ea6665bbe3f15163f7"),
    ("work-1033.md", "2393b6acaaebf59f21b540682349b633508bf4bbb2c4ff0c12ce47e61909a1b2"),
    ("work-1034.md", "32514202543d4c52b08c28fa24cc13819cb16a7fdd12eaf7491558f4dc23cf30"),
    ("work-1035.md", "26914e3c61617d187f55f54261489a34bf37a0694e8b8ebb2d76da11f4d637f0"),
    ("work-1036.md", "5af7b9de78f1769c8890d3c707a3b1c3b6430cc118533db95505654b69ee93d4"),
    ("work-1037.md", "b808dea426a6341e43dbfd10b39aadb3ec24f6198a68a9a69ffe7b5a8a83941e"),
    ("work-1038.md", "bf7d123cf904f188ee3d3c9c9fab0ae02e460c29ff8dcd6176d2da4f43b6dd52"),
    ("work-1039.md", "0178752de91fb41d47c96701e64e0fa21f8fd0752f2b75dd284050133613aaed"),
    ("work-1040.md", "5b4ab8856e294bd2930b3e3778c8e3a592374f82f9a15ba2826f2bae32196990"),
    ("work-1041.md", "f100071daeeef41313f2cf7f5435c2a7ca8135757701c3da1fc967e61ab352bb"),
    ("work-1042.md", "24f6c36854961bad928c47a03f65f88891bda8ce48fc3befa13146967b5af38e"),
    ("work-1043.md", "4bb183f9f3dbc23efc92cb4f0c7a87aaf591d8a37fb605a7435632a6671a6116"),
    ("work-1044.md", "70c0e396c20066668ee22301f0dd6d4ed385cc5b1871e168be26e89ee2dd857e"),
    ("work-1045.md", "d97149c2e0446b68f44a7241dedb821fde09b2be8f073a0244c9228310fee80d"),
    ("evidence/relative-constructor-descent-charter-v1.json", "1693f8fe296b2d96c3c53e3ba323b8386cc39cf086fff6170e17602633bcec0e"),
    ("evidence/cellular-chain-cosheaf-v1.json", "cb8345af983a9b77a2ed3bd4038b52efa3f06bbabcc71320caaa9f20fd18126c"),
    ("evidence/two-chart-constructor-descent-v1.json", "ffa60765385dfd6a1a2b584c32555cea0da6135ae173041b7a5f65a14bb3704a"),
    ("evidence/Cech-cellular-totalization-v1.json", "85c7674407df3209ce7e6d506466dabf805c04f9b1b7150380882fa3c01ad856"),
    ("evidence/derived-filler-groupoid-v1.json", "a8f3dea790a6bf0a85f758a2656df97ca074616672fa985cd0a94ef4e19b15ef"),
    ("evidence/nonlinear-relative-flux-descent-v1.json", "60c98d4362b6c4266ee3b4c312350942f9abe7066e015a8c6dafe48db13c97f7"),
    ("evidence/ETP-constructor-descent-v1.json", "dff6112e0037925635a25bdf3cec6d13f61a86ba296123be796cf66ed84529c4"),
    ("evidence/Work2-polygraphic-overlap-v1.json", "28875c214f7e5a8e3e6fd804963c4aa0e9342426474418adbdac9fc208977752"),
    ("evidence/Hodge-filler-selector-v1.json", "682df54aaf7372cbc095f8e3e9574eef85842e1fdf27ebe2239351aff64f27f1"),
    ("evidence/Hodge-selector-controls-v1.json", "8fa4706dd730429dbf804343f07304fae83dcf4a1ae84cd1302af40a5d770a6d"),
    ("evidence/EML-branch-Cech-axis-v1.json", "cb3ed7d366d4a3a2852c9fe58826beb302ea150d9fea3662339823452bd12a04"),
    ("evidence/operadic-factorization-descent-v1.json", "18300c676a5f944571025491e5cdee7115b3a054cc0f3a1b6b952e6163c5dcf7"),
    ("evidence/stable-solid-cellular-lift-v1.json", "8932b39f29cc4d2b0d17464ff2282ad62864e521c1383623230904067469db60"),
    ("evidence/Kahler-solid-source-interface-audit-v1.json", "cbe3fe7407c7fd493ccdd3432b93d5de76ed2c55b66771f3ad532304510f06bb"),
    ("evidence/relative-descent-relation-atlas-v1.json", "7e6ee02db29714c0ff11a16310080e9cbd9640251c75248e7a4eba6ae32dcad8"),
    ("evidence/relative-descent-atlas-queries-v1.json", "2a152a9993a247c0241dadde5d990f658cfbce6d18c232403a8214c5e2d4128d"),
    ("evidence/relative-descent-reflection-corpus-v1.json", "d03187e9de5f478d65df96669757a58436ca3fb3e63ab66a14b76331075aa9d6"),
    ("evidence/relative-descent-reflection-attacks-v1.json", "870e3778d0ac9285da725b35cbded58d90413c723b72c404d8ba0dc86c6ec001"),
    ("evidence/relative-descent-blind-search-v1.json", "c6563d62920851e81feb66923a2b24871c911ff5cc804d8406d0a186202a7f49"),
    ("evidence/relative-residual-envelope-reconstruction-v1.json", "faaefcefe22b63cb3a3a5df76d14ea286c9e4fc9a99785f87913e0de109cfd8f"),
    ("relative-constructor-descent-campaign.md", "18b73bf88435a117135eec2feff4cb2a4ea1dd65dfbe9726d1762e0c5343f93d"),
    ("theory-66.md", "45e50cfbae0e6e19940e1faf65a63fec98b6d9f13a587a9eccb2c6661bac5cc4"),
    ("relative-constructor-descent-atlas.md", "7c07f549dd9165696aa84e450f2f8222238c684a6c23166f8cd706a9fc3dd051"),
    ("typed-complex.md", "209aed0b2a067529baa755826850948c3385384e7b281667b71b66eb93fb0e3c"),
    ("global-relation-complex-roadmap.md", "2a42677bede9b8921fbe7c52cf2f9177da898609a1c4503087fa9f49abb7d573"),
    ("work-1046.md", "187a329e7481894c6a399fd1081d34cc74c6a384964e473a2b2db60c581b2105"),
    ("env-lean/EnvLean/RelativeResidualEnvelope.lean", "9e80830b85df0c3286440b762d2cf00979e09b6201f371b018c6f36fecff4e95"),
)

EXPECTED_COMMITS = (
    ("28d8781a9614c6ab443885e770ed78b3cec05a2f", "Work 1027"),
    ("56482d6bdf5404ec347f438a3d3f82d89bc6247b", "Work 1028"),
    ("45494a18e4f3c750788cc0f47682fabbe3f6fc44", "Work 1029"),
    ("a9bc3ea6ed5fb490601a8b5394eb0966d6f9ec4b", "Work 1030"),
    ("32ba342fe43cf76bdf238e64a6b3f5378a119832", "Work 1031"),
    ("d058a9f29728488b3252e565372d96f35dd08159", "Work 1032"),
    ("4d65a0c59223e5e2f65ccb2e7e5afe48cc823ca3", "Work 1033"),
    ("97f0f253b13065a8644555d104a75b56c9775480", "Work 1034"),
    ("4c8c3cb13dee13dc4a448fc95c197c710355e4f7", "Work 1035"),
    ("174a49733718d018f5c4e5edac9fda3d24c8ab8b", "Work 1036"),
    ("ea11b7f1fe5a35ed35562ba09d50f647b7eef93e", "Work 1037"),
    ("927c03a4a5db55023294d4d89c4ffe659fd2b702", "Work 1038"),
    ("3445ba8705a769345584605b91b6d367d2bdddb7", "Work 1039"),
    ("fab07dc1647079f3ad6190bbc979f4e6d9d3ab46", "Work 1040"),
    ("361bc3430a46af04252206d918a2b81a649fd1b6", "Work 1041"),
    ("39180ce44ebb9f291975f204d42b80bb567feed1", "Work 1042"),
    ("82a914650984e2c5bc5ef277a6a7db5c54a50fe7", "Work 1043"),
    ("93b5ef90e68485cf0a4d39e8198eaca3cc88faf1", "Work 1044"),
    ("5c2b694d5ca1713ff1cf8b550fdfdceca2b2c915", "Work 1045"),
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
    return Record(f"T66.{number}", kind, statement, status, scope,
                  tuple(f"T66.{item}" for item in dependencies), tuple(artifacts))


RECORDS = (
    R(1,"campaign-charter","Works 1027-1046 test relative constructor descent and an executable atlas under freeze evidence, not ontology.","promoted-definition","campaign",(),("relative-constructor-descent-campaign.md",)),
    R(2,"variance-discipline","Chains are covariant, local laws contravariant, fillers affine, and metric or branch data remain separately typed.","promoted-separation","all campaign adapters",(1,),("work-1027.md","theory-66.md")),
    R(3,"cellular-cosheaf","Cellular chains on finite subcomplexes form a covariant cosheaf with signed extension maps.","promoted-scoped-theorem","finite oriented complexes",(2,),("work-1028.md",)),
    R(4,"cover-augmentation","The finite cover Čech chain row augments onto the global cellular chain group.","promoted-scoped-theorem","finite subcomplex covers",(3,),("work-1028.md",)),
    R(5,"two-chart-exactness","A two-chart cellular cover gives the exact signed Mayer-Vietoris constructor sequence.","promoted-scoped-theorem","two subcomplexes",(3,4),("work-1029.md",)),
    R(6,"local-filler-existence","Compatible local boundaries with an overlap correction assemble a global filler when the total obstruction vanishes.","promoted-scoped-theorem","two-chart finite chains",(5,),("work-1029.md",)),
    R(7,"filler-ambiguity","Two fillers of one boundary differ by a cycle; equality of totals is not a descent datum.","promoted-scoped-theorem","finite chain complexes",(6,),("work-1029.md",)),
    R(8,"Cech-cellular-total","The full finite Čech-cellular double complex totalizes with the signed differential.","promoted-scoped-theorem","finite subcomplex covers",(3,),("work-1030.md",)),
    R(9,"Koszul-sign","The sign (-1)^p makes Čech and cellular cross terms cancel; unsigned controls fail.","promoted-scoped-theorem","integral totalization",(8,),("work-1030.md",)),
    R(10,"triple-overlap","Triple and higher nonempty intersections are required terms of the totalization.","promoted-scoped-theorem","covers of size at least three",(8,9),("work-1030.md",)),
    R(11,"split-augmentation","The least-chart extra degeneracy contracts the augmented cover direction.","promoted-scoped-theorem","finite cellular covers",(8,10),("work-1030.md",)),
    R(12,"derived-filler-object","Fillers, their differences, and coherences form successive relative degrees in the derived filler object.","promoted-scoped-theorem","finite chain fixtures",(7,8),("work-1031.md",)),
    R(13,"filler-torsor","Every nonempty filler fibre is a torsor under the cycle group.","promoted-scoped-theorem","abelian chain complexes",(12,),("work-1031.md",)),
    R(14,"duplicate-filler-H2","Duplicate same-boundary fillers suspend their difference to a higher homology class.","promoted-scoped-theorem","finite duplicate-filler complexes",(12,13),("work-1031.md",)),
    R(15,"filler-coherence","A difference-boundary coherence cell kills the duplicate-filler residual without erasing provenance.","promoted-scoped-theorem","declared finite coherence",(14,),("work-1031.md",)),
    R(16,"nonlinear-law-sheaf","Fixed nonlinear edge-law assignments glue uniquely from compatible finite chart restrictions.","promoted-scoped-theorem","finite graph covers",(2,),("work-1032.md",)),
    R(17,"signed-divergence","Signed Čech inclusion-exclusion of local current divergence equals global divergence.","promoted-scoped-theorem","five finite graph covers",(8,16),("work-1032.md",)),
    R(18,"relative-flux","Local critical residual is exposed boundary flux and its signed cancellation is the global equation.","promoted-adapter-theorem","finite oriented graph covers",(17,),("work-1032.md",)),
    R(19,"chartwise-harmonic-no-go","Global balance does not require or imply zero residual on every cut chart.","promoted-no-go-theorem","finite graph covers with cut edges",(18,),("work-1032.md",)),
    R(20,"nonlinear-triple-overlap","Pure vertex triple overlaps can be required by prescribed-source assembly even when bare currents do not see them.","promoted-scoped-theorem","tested theta panels",(10,17),("work-1032.md",)),
    R(21,"ETP-independent-cube","Independent contextual ETP witnesses on one parent glue to the directed Boolean attachment cube.","promoted-scoped-theorem","finite prefix-incomparable occurrence families",(2,),("work-1033.md",)),
    R(22,"ETP-Peiffer","Every independent witness pair supplies a structural Peiffer square and higher cubical faces cohere.","promoted-scoped-theorem","independent contextual ETP",(21,),("work-1033.md",)),
    R(23,"ETP-admission","Common parent, context, signature, occurrence incomparability, and orientation are necessary admission guards.","promoted-admission-rule","ETP constructor descent",(21,),("work-1033.md",)),
    R(24,"dependency-ideal-complex","Order ideals of a finite parented dependency poset form the states of a directed cubical complex.","promoted-scoped-theorem","finite dependency posets",(2,),("work-1034.md",)),
    R(25,"schedule-connectivity","Maximal schedules are connected by adjacent swaps of incomparable enabled events and fold to one occurrence poset.","promoted-scoped-theorem","finite dependency posets",(24,),("work-1034.md",)),
    R(26,"critical-overlap-frontier","Construct common-reduct ETP cells and native histories for overlapping rather than independent events.","open-critical-overlap","general critical pairs",(22,25),("work-1034.md",)),
    R(27,"Work2-shadow","The native Work2 simplex maps degreewise to a polygraphic shadow but parent history is not reflected by that shadow.","promoted-separation","Work 264 fixture",(24,25),("work-1034.md",)),
    R(28,"Hodge-selector","A metric positive on cycle directions gives the unique least-norm representative in every real filler torsor.","promoted-scoped-theorem","finite Q/R complexes",(13,),("work-1035.md",)),
    R(29,"selector-boundary-independence","The Hodge representative depends only on the filler class and is orthogonal to all ambiguity cycles.","promoted-scoped-theorem","positive cycle Gram",(28,),("work-1035.md",)),
    R(30,"integral-selector-frontier","Find a canonical integral natural selector or a complete obstruction theory; the symmetric interval already forbids the naive one.","open-integral-selection","integral filler torsors",(28,),("work-1036.md",)),
    R(31,"cycle-positivity-boundary","Positivity is required on cycle directions; ambient singularity may be harmless and ambient nondegeneracy insufficient.","promoted-scoped-theorem","finite metric controls",(28,),("work-1036.md",)),
    R(32,"torsion-control","Rationalization can erase integral torsion and create a selector unavailable over Z.","promoted-no-go-theorem","finite integral complexes",(30,31),("work-1036.md",)),
    R(33,"denominator-strata","Prime divisors of the Gram denominator are exactly the tested modular projector failure strata.","promoted-scoped-theorem","finite rational Gram panels",(31,),("work-1036.md",)),
    R(34,"metric-naturality","Isometric transport preserves Hodge selection; non-isometric maps require transport of the metric.","promoted-scoped-theorem","finite chain isomorphisms",(28,31),("work-1036.md",)),
    R(35,"EML-deck-torsor","A fixed admissible occurrence-labelled EML trace has branch torsor Z^Occ.","promoted-scoped-theorem","fixed finite EML traces",(2,),("work-1037.md",)),
    R(36,"EML-Cech-class","EML branch transitions define a Čech H1 class and a global branch exists exactly when it vanishes.","promoted-scoped-theorem","finite analytic cover combinatorics",(8,35),("work-1037.md",)),
    R(37,"EML-sharing-residual","Tree-to-DAG sharing diagonally identifies repeated occurrence coordinates and leaves a cokernel residual.","promoted-adapter-theorem","tested repeated EML subtrees",(35,),("work-1037.md",)),
    R(38,"EML-analytic-frontier","Construct nested analytic continuation, domains, and monodromy beyond a fixed admissible trace.","open-analytic-branching","general EML complexes",(36,37),("work-1037.md",)),
    R(39,"operadic-grafting","Binary-tree grafting is structural for every binary operation independently of associativity.","promoted-scoped-theorem","finite ordered binary trees",(2,),("work-1038.md",)),
    R(40,"associahedral-incidence","For associative evaluation all Catalan trees have one endpoint and rotation incidence has rank Catalan-1.","promoted-adapter-theorem","finite Catalan families",(39,),("work-1038.md",)),
    R(41,"associahedral-coherence","Square and pentagon rotation loops provide coherent parenthesization fillers.","promoted-scoped-theorem","finite associahedral paths",(40,),("work-1038.md",)),
    R(42,"collar-residual","A nonassociative collar law exposes an even divisibility residual rather than false coherence.","promoted-no-go-theorem","tested affine magma collar",(39,40),("work-1038.md",)),
    R(43,"Weiss-frontier","Relate the finite ordered locally constant shadow to genuine Weiss descent and external factorization algebras.","open-factorization-descent","external factorization setting",(39,41),("work-1038.md",)),
    R(44,"stable-additive-lift","The finite cellular Čech resolution coefficients any object of a stable additive category.","promoted-scoped-theorem","finite biproduct stable categories",(11,),("work-1039.md",)),
    R(45,"cofiber-commutation","The signed three-axis totalization commutes with an admitted coefficient cofiber and retains it.","promoted-scoped-theorem","finite stable diagrams",(9,44),("work-1039.md",)),
    R(46,"solid-realization","The additive theorem realizes in Ch(Ab), D(Ab), D(Cond(Ab)), and D(Solid).","promoted-adapter-theorem","finite additive diagrams",(44,45),("work-1039.md",)),
    R(47,"perfectoid-realization-frontier","Supply an actual perfectoid v-hypercover and the complete seven-item completed-solid realization packet.","open-perfectoid-realization","completed-solid perfectoid setting",(46,),("work-1040.md",)),
    R(48,"Kahler-relative-flux","The native rank-one Kähler critical equation on a finite subquiver cover is signed relative-flux cancellation.","promoted-adapter-theorem","fixed rank-one source quiver laws",(18,),("work-1040.md",)),
    R(49,"Kahler-chartwise-control","Rank-one source global criticality need not be chartwise criticality.","promoted-no-go-theorem","finite subquiver covers",(19,48),("work-1040.md",)),
    R(50,"Kahler-global-frontier","All 29 global Kähler source obligations remain open despite the bounded adapters.","open-source-obligations","five source interfaces",(48,49),("work-1040.md",)),
    R(51,"atlas-object-schema","The executable chart stores species, variance, coefficient, relative rank, authority, and provenance on object cells.","promoted-atlas-schema","Works 1028-1040 slice",(1,2),("work-1041.md",)),
    R(52,"atlas-relation-schema","Relation cells retain endpoints, guards and residuals; higher cells compare routes without deleting them.","promoted-atlas-schema","minimal additive chart",(51,),("work-1041.md",)),
    R(53,"open-horns","Critical overlap, integral Hodge, EML analytic, Weiss, perfectoid, and Kähler horns are first-class atlas entries.","promoted-atlas-schema","minimal additive chart",(26,30,38,43,47,50,52),("work-1041.md",)),
    R(54,"typed-route-query","Atlas routes compose only at equal endpoints and return all guards and residuals.","promoted-query-theorem","Work 1041 chart",(52,),("work-1042.md",)),
    R(55,"route-coherence-query","Equal endpoints do not certify equality; a higher comparison cell is required.","promoted-query-theorem","Work 1041 chart",(52,54),("work-1042.md",)),
    R(56,"authority-floor","Composite route authority is its minimum edge authority, so source targets do not promote candidate adapters.","promoted-authority-firewall","all typed atlas routes",(54,),("work-1042.md",)),
    R(57,"separating-observer-query","Species, variance, coefficient, guards, and residuals supply first separating observers for common-target routes.","promoted-query-theorem","Work 1041 chart",(54,),("work-1042.md",)),
    R(58,"blind-corpus","An opaque node/arrow/face/gap corpus is separated from 12 semantic attacks and contains no authority labels.","promoted-reflection-dataset","Work 1043 bounded chart",(51,52),("work-1043.md",)),
    R(59,"blind-grammar","Four blind productions rank common-target fibres, parallel paths, feature neighbours, and open boundaries.","promoted-search-protocol","anonymous Work 1043 corpus",(58,),("work-1044.md",)),
    R(60,"homological-sieve","Failure of mod-2 boundary closure rejects a proposed comparison cheaply; passing closure only requests review.","promoted-search-sieve","anonymous incidence corpus",(59,),("work-1044.md",)),
    R(61,"zero-search-promotion","Blind search retains all candidates and promotes zero mathematical claims.","verified-authority-firewall","Work 1044 search",(56,59,60),("work-1044.md",)),
    R(62,"residual-biproduct","Finite independently typed abelian residuals admit a product envelope with jointly separating projections and coordinatewise vanishing.","promoted-scoped-theorem","finite additive residual families",(57,59,61),("work-1045.md",)),
    R(63,"residual-homology-splitting","Componentwise direct-sum differentials square to zero and homology is the direct sum of component homologies.","promoted-scoped-theorem","finite Q-chain complexes",(44,62),("work-1045.md",)),
    R(64,"block-Hodge-splitting","A positive block-diagonal residual metric makes Hodge selection componentwise; cross-block terms couple it.","promoted-scoped-theorem","finite rational positive block metrics",(28,62),("work-1045.md",)),
    R(65,"residual-envelope-frontier","Extend the residual envelope to derived, nonabelian, infinite, and sheaf-valued products without erasing native fibres.","open-residual-envelope","beyond finite additive biproducts",(62,63,64),("work-1045.md","theory-66.md")),
    R(66,"relative-constructor-descent","Local constructors glue through signed incidence while ambiguity, provenance, metric choice, and coefficient defects remain in transverse typed residual fibres.","promoted-unified-scoped-theorem","the finite guarded sectors of Theory 66",(11,15,18,22,25,28,36,40,45,48,52,54,62,63,64),("theory-66.md","relative-constructor-descent-atlas.md")),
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
    result = dict(value); result.pop("archive_digest", None)
    result["archive_digest"] = sha256_bytes(json_bytes(result))
    return result


def seal_report(report):
    values = asdict(report); values["digest"] = ""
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


def source_rows():
    return tuple({
        "path": path, "expected_sha256": expected,
        "actual_sha256": sha256_path(path), "exact": sha256_path(path) == expected,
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
    source = Path(__file__).read_text(); tree = ast.parse(source)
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
        "no_campaign_import": not any(name.startswith(("apoly", "relative_", "semantic_")) for name in imports),
        "no_network_import": not any(name in {"requests", "urllib", "socket", "httpx"} for name in imports),
        "no_builder_search_or_formal_execution": not re.search(r"compile_lean\(|blind_search\(|build_report\(", source),
    }


THEORY_MARKERS = (
    "# Theory 66", "constructor descent theorem", "Čech--cellular",
    "filler space", "relative flux", "directed cube", "least-norm filler",
    "branch torsor", "parenthesization ambiguity", "stable additive category",
    "Relative object-per-dimension", "Fold becomes descent", "ETP and Work2",
    "Metric geometry selects", "Kähler consequence", "Condensed and perfectoid",
    "Residual-biproduct theorem", "Previously awkward questions", "all 15",
    "Freeze evidence, not ontology",
)


def payload():
    pins = source_rows()
    main = tuple(json.loads((root() / "evidence" / name).read_text()) for name in MAIN_EVIDENCE)
    corpus = json.loads((root() / "evidence" / SPECIAL_EVIDENCE[0]).read_text())
    attacks_source = json.loads((root() / "evidence" / SPECIAL_EVIDENCE[1]).read_text())
    atlas = main[14]; queries = main[15]; search = main[16]; reconstruction = main[17]
    source_audit = main[13]; stable = main[12]
    theory = (root() / "theory-66.md").read_text()
    publication_atlas = (root() / "relative-constructor-descent-atlas.md").read_text()
    typed = (root() / "typed-complex.md").read_text()
    roadmap = (root() / "global-relation-complex-roadmap.md").read_text()
    ledger = ledger_payload(); ledger_raw = json_bytes(ledger)
    dependencies_precede = all(
        int(dependency.split(".")[1]) < int(record.id.split(".")[1])
        for record in RECORDS for dependency in record.dependencies
    )
    audit = code_audit(); commits = git_campaign_commits()
    checks = {
        "forty_six_source_pins_exact": len(pins) == 46 and all(row["exact"] for row in pins),
        "eighteen_main_archives_loaded": len(main) == 18,
        "all_main_archives_pass": all(row["failures"] == 0 and row["passed"] == row["check_count"] for row in main),
        "two_hundred_seventy_five_checks_inherited": sum(row["check_count"] for row in main) == sum(row["passed"] for row in main) == 275,
        "twenty_campaign_archives_total": len(main) + 2 == 20,
        "anonymous_corpus_shape_exact": (len(corpus["nodes"]), len(corpus["arrows"]), len(corpus["faces"]), len(corpus["gaps"])) == (25,23,9,6),
        "twelve_attacks_were_sealed": attacks_source["sealed_from_search"] and len(attacks_source["attacks"]) == 12,
        "blind_search_opened_only_corpus": search["opened_artifacts"] == ["evidence/relative-descent-reflection-corpus-v1.json"],
        "blind_search_promoted_zero": all(row["status"] in {"review-request","known-structural","sieve-rejected"} for row in search["candidates"]),
        "independent_reconstruction_caught_attacks": len(reconstruction["withheld_attack_review"]) == 12 and all(row["caught"] for row in reconstruction["withheld_attack_review"]),
        "formal_spine_frozen_warning_free": reconstruction["formal"]["compile"]["exit_code"] == 0 and reconstruction["formal"]["compile"]["stderr"] == "" and len(reconstruction["formal"]["theorems"]) == 11,
        "atlas_shape_exact": (len(atlas["objects"]),len(atlas["relations"]),len(atlas["coherences"]),len(atlas["open_horns"])) == (25,23,9,6),
        "typed_queries_pass": queries["failures"] == 0 and queries["checks"]["queries_do_not_promote"],
        "Kahler_boundary_exact": sum(row["global_obligations"] for row in source_audit["Kahler_interfaces"]) == 29 and len(source_audit["new_global_source_closures"]) == 0,
        "solid_boundary_exact": stable["checks"]["finite_DSolid_lift_actual"] if "finite_DSolid_lift_actual" in stable["checks"] else source_audit["checks"]["finite_DSolid_lift_actual"],
        "perfectoid_packet_stays_seven": len(source_audit["solid_realization_packet"]) == 7,
        "twenty_theory_markers": len(THEORY_MARKERS) == 20 and all(marker in theory for marker in THEORY_MARKERS),
        "publication_atlas_has_envelope_and_ports": "Residual-envelope production" in publication_atlas and "Current open ports" in publication_atlas,
        "typed_complex_integrated": "Theory 66 relative constructor descent" in typed and "R_{\\rm joint}" in typed,
        "roadmap_feedback_integrated": "Feedback from the first vertical slice" in roadmap and "homological sieve" in roadmap,
        "sixty_six_ledger_records": len(RECORDS) == 66 and tuple(record.id for record in RECORDS) == tuple(f"T66.{index}" for index in range(1,67)),
        "ledger_dependencies_precede": dependencies_precede,
        "ledger_summary_59_closed_7_open": ledger["summary"] == {"records":66,"promoted_or_scoped":59,"open":7,"candidate":0},
        "ledger_file_exact": (root() / LEDGER_PATH).exists() and (root() / LEDGER_PATH).read_bytes() == ledger_raw,
        "ledger_hash_frozen": sha256_bytes(ledger_raw) == EXPECTED_LEDGER_SHA256,
        "nineteen_commit_lineage_exact": commits == EXPECTED_COMMITS,
        "capstone_subprocess_is_git_only": audit["subprocess_is_git_only"],
        "capstone_imports_no_campaign_or_network": audit["no_campaign_import"] and audit["no_network_import"],
        "capstone_runs_no_builder_search_or_formal_compiler": audit["no_builder_search_or_formal_execution"],
        "fifteen_success_layers_earned": all((
            main[1]["failures"] == 0, main[2]["failures"] == 0, main[3]["failures"] == 0,
            main[4]["failures"] == 0, main[5]["failures"] == 0, main[6]["failures"] == 0,
            main[7]["failures"] == 0, main[8]["failures"] == 0, main[9]["failures"] == 0,
            main[10]["failures"] == 0, main[12]["failures"] == 0, main[13]["failures"] == 0,
            main[14]["failures"] == 0 and main[15]["failures"] == 0,
            main[16]["failures"] == 0, main[17]["checks"]["residual_envelope_not_stipulated_by_charter"],
        )),
        "historical_work_replays_zero": all(row.get("historical_work_replays",0) == 0 for row in main),
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "campaign_archives": MAIN_EVIDENCE + SPECIAL_EVIDENCE,
        "campaign_commit_lineage": tuple({"commit": commit, "subject": subject} for commit,subject in commits),
        "success_layers_earned": 15,
        "ledger_summary": ledger["summary"],
        "atlas_summary": {"objects":25,"relations":23,"higher_cells":9,"open_horns":6},
        "source_boundary": {"Kahler_global_obligations_open":29,"new_global_source_closures":0,"completed_solid_realization_gates":7},
        "reflective_round_trip": {
            "blind_top_request":"four-input separating product envelope",
            "independent_result":"finite residual-biproduct theorem",
            "withheld_attacks_caught":12,
            "formal_theorems":11,
            "search_promotions":0,
        },
        "code_audit": audit,
        "publication_contract": "this final audit reads frozen artifacts and git lineage only; it runs no historical work, experiment, search, formal compiler, or network call",
        "conclusion": "relative constructor descent supplies an additive local-to-global spine with typed nonlinear ports and transverse residual fibres; reflective search can enlarge that spine when independent proof remains the authority",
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
    works: int
    archives: int
    inherited_checks: int
    success_layers: int
    ledger_records: int
    open_frontiers: int
    search_promotions: int
    formal_theorems: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def report_from(data, committed):
    raw = json_bytes(data); ledger_raw = json_bytes(ledger_payload())
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), LEDGER_PATH, sha256_bytes(ledger_raw),
        20, len(MAIN_EVIDENCE)+len(SPECIAL_EVIDENCE), 275, data["success_layers_earned"],
        data["ledger_summary"]["records"], data["ledger_summary"]["open"],
        data["reflective_round_trip"]["search_promotions"], data["reflective_round_trip"]["formal_theorems"],
        data["check_count"]+1, data["passed"]+int(committed), data["failures"]+int(not committed), 0,
        "the-first-roadmap-vertical-slice-is-complete-with-a-scoped-unified-theorem-executable-atlas-reflective-discovery-round-trip-and-explicit-open-source-boundaries",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-publication", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_publication:
        (root() / LEDGER_PATH).write_bytes(json_bytes(ledger_payload()))
    data = payload(); raw = json_bytes(data)
    if args.write_publication:
        (root() / ARCHIVE_PATH).write_bytes(raw)
    committed = (root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw
    report = report_from(data, committed); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.ledger_sha256 != EXPECTED_LEDGER_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
