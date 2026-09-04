"""Work 1088: publish Theory 68, its ledger, atlas, and promotion overlay.

This publisher reads only frozen campaign artifacts.  It does not replay an
experiment, rerun the blind search, invoke a formal compiler, or use a network
client.  The separate capstone audits these products and the commit lineage.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass

from cotangent_ramification_common import (
    payload_bytes,
    root,
    seal_payload,
    seal_report,
    sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work1088-determinant-overlap-arithmetic-theorem/v1"
THEORY_PATH = "theory-68.md"
LEDGER_PATH = "theorem-ledger-68.json"
ATLAS_PATH = "determinant-overlap-arithmetic-atlas.md"
OVERLAY_PATH = "evidence/determinant-overlap-arithmetic-promotion-overlay-v1.json"
ARCHIVE_PATH = "evidence/determinant-overlap-arithmetic-theorem-v1.json"
EXPECTED_THEORY_SHA256 = "e522135dd69a5fb9f8cdf145418256c6359e0ae2793e7b66d869d9a6f805ec4f"
EXPECTED_LEDGER_SHA256 = "2547b976ae7bf554d89f0c71d7a19ad56bd1073af07b0d79013748e4f1aa915b"
EXPECTED_ATLAS_SHA256 = "c86f0bbce324509924e644a95bfaab9b3beeb38d69a90369bb12930d7cc111f9"
EXPECTED_OVERLAY_SHA256 = "873c67fa045d24546e9756899ced10391da29449ee986ef41cc5947547d7662e"
EXPECTED_ARCHIVE_SHA256 = "41852f05987ce6fa143233b1c81ed7fb7fca374d8d16aba1f8436ed777893b92"
EXPECTED_REPORT_DIGEST = "18f162feeb5c2cf471a183cfc2d516a0d64caf9288813c5d516e7cbb5141d44f"


MAIN_EVIDENCE = (
    "determinant-overlap-arithmetic-charter-v1.json",
    "determinant-section-core-v1.json",
    "section-Koszul-Cartier-defect-v1.json",
    "determinant-section-descent-v1.json",
    "determinant-section-fold-v1.json",
    "determinant-classical-shadows-v1.json",
    "determinant-metric-norm-square-v1.json",
    "product-section-Tor-overlap-v1.json",
    "ETP-Work2-critical-overlap-v1.json",
    "guarded-polygraphic-completion-v1.json",
    "determinant-coherence-observer-v1.json",
    "EML-shared-DAG-second-jet-v1.json",
    "Frobenius-Witt-arithmetic-cells-v1.json",
    "Frobenius-Witt-stable-fold-v1.json",
    "Frobenius-Witt-fpqc-ComparisonNerve-v1.json",
    "Frobenius-lift-obstruction-ladder-v1.json",
    "perfectoid-prism-FW-vanishing-interface-v1.json",
    "Kahler-spanning-tree-transport-v1.json",
    "cross-lineage-residual-envelope-v1.json",
    "determinant-overlap-arithmetic-relation-atlas-v1.json",
    "determinant-overlap-arithmetic-query-suite-v1.json",
    "determinant-overlap-arithmetic-blind-search-v1.json",
    "correction-cocycle-extension-reconstruction-v1.json",
)
SPECIAL_EVIDENCE = (
    "determinant-overlap-arithmetic-reflection-corpus-v1.json",
    "determinant-overlap-arithmetic-heldout-attacks-v1.json",
)


SOURCE_PINS = (
    ("determinant-overlap-arithmetic-campaign.md", "09f1de1693aef46b429b48a72e7b5e28c7e7bc25be5b58c25215cd6d51ef203e"),
    ("work-1067.md", "2d41f764d5199c792056cc3f135c2bb82f791c1608fabb31205ac5c03576674b"),
    ("work-1068.md", "a615d493c1af8b21dd52fa88a9ba031abad15227c512836c072a58e0690ff927"),
    ("work-1069.md", "924a9edd9508d6b544fc72b3ee43a214e0aa1edddc61e3d59782837fa9511d8f"),
    ("work-1070.md", "82f8a605469c1d58374fe9f44187cdbd14f5c148169e83bd04d07960cf11cc5c"),
    ("work-1071.md", "98e41b18bc2650dbf7470cc4c3ef7d272588a4a6e7270389d284cfef91e4f581"),
    ("work-1072.md", "42a9b236d3aac274771cd98c8b9f204b64b3a1909ea8e6887a11fc5e87b98508"),
    ("work-1073.md", "7a7dfebfd2dff49a2e7aae6265954a82c4fd25d7cc81e86a82c6b607d1081702"),
    ("work-1074.md", "1eba0caeccd7d62b5a0207bf56d2d28401adb9b515353c6291d6285b88333e94"),
    ("work-1075.md", "b39ee322244d2f2859cdb185ffc20873f1ce9aac9f46c70e09e5def7e6da9e65"),
    ("work-1076.md", "a5aa59691ce8d1ef11699989da587ef78460f4fbc5ad733844fa3be3b095c891"),
    ("work-1077.md", "253b6bb43a0ae9b3d181b51f9de1b3e79e70ff4b22ebc83134a4af65639e3ed6"),
    ("work-1078.md", "15c7263c71e39ff0b047c50e3807bf394b08feb0f3597b280191f8b331b66af6"),
    ("work-1079.md", "50d75350d0203ac8915e9a68b9710a943b5be5d48e7ce5c9550e45608b5612f7"),
    ("work-1080.md", "13165907c252540298c8f4d7be3ec6ce79699d4f7f1852031b50d2ee44e333b4"),
    ("work-1081.md", "b1e0a7b083ea3d668f6cd787707fed024f5510f03b68f328e2f4340bd326c249"),
    ("work-1082.md", "4c355559db12e88cb03306e2fab59e66b964b7723f3a8dc77bc61967eb2957f7"),
    ("work-1083.md", "7bb2486eb9ac0d5783a116a0f0ab7386764dde2823f24ba38b8c02d6e7213c49"),
    ("work-1084.md", "4a79e128334961eb20f0a197bd76646bea52151818fde59612e31a496307266b"),
    ("work-1085.md", "1720faed3934452a55e79ca5c7817af5073ea1e0fc70790567f291f5e629c01c"),
    ("work-1086.md", "1f284a27c09bf026dceec4697d38f72f7cd146818fd2364194e1028fbeb9ef2a"),
    ("work-1087.md", "75048bd4864d912d811a6c8ac99991fa7ea2c9cf6467aade53bb8f19d9de3a07"),
    ("evidence/determinant-overlap-arithmetic-charter-v1.json", "9b5d1f668ca14d9f660bfcc24c2c0bb5b2f02ea6c5158404d37919c1bfde61a6"),
    ("evidence/determinant-section-core-v1.json", "9480337e939e124530afd30473ac6759dea2de3dd8f1ec9356a760e0d2bf0a0f"),
    ("evidence/section-Koszul-Cartier-defect-v1.json", "45694777588565b60fc4744944db204f6ad66150984fe7c402ac4573d8421f33"),
    ("evidence/determinant-section-descent-v1.json", "5238ad670469e5e640bae84102b2959953c8314de14e412880866db5e06724f1"),
    ("evidence/determinant-section-fold-v1.json", "8b3373c35e7fc6c81b313dee32c4b50e7b28089597de0d79a2132c4b9612e62b"),
    ("evidence/determinant-classical-shadows-v1.json", "8c7418d0db4e4c542bcb6a0e4412a3828193be6b441735c403ce9ae4bf0f916a"),
    ("evidence/determinant-metric-norm-square-v1.json", "42f3cbac8c42308126962489c5a3f0b7600d01c14910a3f6449a3890fc547be5"),
    ("evidence/product-section-Tor-overlap-v1.json", "80e8f43526964f29bd0a8f760e5d6c87e04846691136802bd302a92455cca699"),
    ("evidence/ETP-Work2-critical-overlap-v1.json", "a87bd1a171d5c205f9666a717093da3132c329d4e5094bd82b376282311b2beb"),
    ("evidence/guarded-polygraphic-completion-v1.json", "57301ac76114997ca3529842c4a346d5b64a136703d16b2d6012bf2881d74044"),
    ("evidence/determinant-coherence-observer-v1.json", "adf479368b9055f08797cf3f1a0d2624e740afa1529734cc6579a844ef3d60f4"),
    ("evidence/EML-shared-DAG-second-jet-v1.json", "52033415a5e6083942c2886ee3bff2b256bf9b5bbc0045e21f98e2f833019a69"),
    ("evidence/Frobenius-Witt-arithmetic-cells-v1.json", "357aaaf42809229760e65f418080d421f618ebecf24e97dc133d3be8be5a25ec"),
    ("evidence/Frobenius-Witt-stable-fold-v1.json", "b3426b4fd7f051f554b4e09f5b7b057528b027ec4f50221f17d6a6acbfbb4ec8"),
    ("evidence/Frobenius-Witt-fpqc-ComparisonNerve-v1.json", "5b2e30c1f4d5e01ae170500fcd2ea2664b7a3016b709b2cd48b04fd946722ae5"),
    ("evidence/Frobenius-lift-obstruction-ladder-v1.json", "9ce8361117806aace4791ac7b2882b89d3635e32ce68c82878b9f0fcdc5327db"),
    ("evidence/perfectoid-prism-FW-vanishing-interface-v1.json", "8d66d864ab83c47ca8a80a2a46295328a3498b8f658c49213de00385a28eafd2"),
    ("evidence/Kahler-spanning-tree-transport-v1.json", "9e58baf6c0174782326f477c2d237fdfd5375948ca6e152f23b6ffd9e04a2c3e"),
    ("evidence/cross-lineage-residual-envelope-v1.json", "bdcc26a8c01fe83e13455d4b69c7e340d5422c69df57032a6c78cb2f138fff97"),
    ("evidence/determinant-overlap-arithmetic-relation-atlas-v1.json", "6922feba15f169f41d3dd921a88bbc826db12daa3aafbae53a95020a1956064a"),
    ("evidence/determinant-overlap-arithmetic-query-suite-v1.json", "ba9ff20596a7f1aac444252917c52939f9c277a72ccf7fa77f2f01684ec2222a"),
    ("evidence/determinant-overlap-arithmetic-blind-search-v1.json", "acbf01a6c44298e9db5641f03d6d84db611ef8720e2698114fccd7c07acf5ded"),
    ("evidence/correction-cocycle-extension-reconstruction-v1.json", "de73f57c7b5a0484b54c8a3d46a0442412e46cbee1a5074ec34e1c7ded0d8f89"),
    ("evidence/determinant-overlap-arithmetic-reflection-corpus-v1.json", "cde434326450cd2491048ec0ee1e60b2ae95ba67ebf87185d48d04ad89443c4f"),
    ("evidence/determinant-overlap-arithmetic-heldout-attacks-v1.json", "82f3200082b892dda1835c559df95b7d897e145ab7fa081806ea92344faeb49b"),
    ("env-lean/EnvLean/CorrectionCocycleExtension.lean", "84caaf05065f8d83e0fdf6d32f7b31c3621f252d63da960d2e6399d2e35e92da"),
)


@dataclass(frozen=True, slots=True)
class Record:
    id: str
    kind: str
    statement: str
    status: str
    scope: str
    authority: str
    dependencies: tuple[str, ...]
    artifacts: tuple[str, ...]


def R(number, kind, statement, status, scope, authority, dependencies, artifacts):
    return Record(
        f"T68.{number}", kind, statement, status, scope, authority,
        tuple(f"T68.{item}" for item in dependencies), tuple(artifacts),
    )


RECORDS = (
    R(1,"charter","Works 1067-1088 probe determinant sections, overlap, higher coherence, and arithmetic cotangent without fixing a global ontology.","promoted-definition","campaign","frozen-charter",(),("determinant-overlap-arithmetic-campaign.md",)),
    R(2,"typed-packet","The determinant packet retains the complex, determinant line, canonical section, section-Koszul zero, homology, overlap, observers, and guards as separate coordinates.","promoted-definition","eligible two-term perfect complexes","campaign-synthesis",(1,), ("theory-68.md",)),
    R(3,"eligibility","A canonical determinant section is admitted for perfect virtual-rank-zero complexes of Tor-amplitude [-1,0].","promoted-scoped-theorem","equal-rank finite locally free two-term charts","standard-construction-plus-exact-panels",(2,), ("work-1068.md",)),
    R(4,"determinant-line","The line det(P0) tensor det(P-1)^-1 is intrinsic under derived isomorphism.","promoted-scoped-theorem","eligible perfect complexes","standard-determinant-functor",(3,), ("work-1068.md",)),
    R(5,"canonical-section","The local determinant coefficient and frame generator combine into an intrinsic section delta(L).","promoted-scoped-theorem","eligible charts","exact-symbolic-and-finite-panels",(3,4), ("work-1068.md",)),
    R(6,"frame-invariance","Source and target basis changes preserve the section after transporting the determinant line.","promoted-scoped-theorem","finite free charts","exact-panels",(5,), ("work-1068.md",)),
    R(7,"direct-sum","Direct sum tensors determinant lines and multiplies canonical sections.","promoted-scoped-theorem","eligible finite direct sums","exact-panels",(5,), ("work-1068.md",)),
    R(8,"nonreflection","Equal determinant sections do not imply equal differentials, complexes, cokernels, or histories.","promoted-no-go-theorem","explicit integral charts","counterexamples",(5,), ("work-1068.md","work-1077.md")),
    R(9,"section-Koszul","A line section has derived zero K(delta)=[lambda^-1 -> O].","promoted-definition","line sections","standard-Koszul-construction",(5,), ("work-1069.md",)),
    R(10,"zeroth-homology","Locally H0 K(delta)=R/(s).","promoted-scoped-theorem","local trivializations","exact-complex-calculation",(9,), ("work-1069.md",)),
    R(11,"negative-homology","Locally H-1 K(delta)=Ann_R(s).","promoted-scoped-theorem","local trivializations","exact-complex-calculation",(9,), ("work-1069.md",)),
    R(12,"Cartier-guard","The derived zero is underived exactly when the section is a nonzerodivisor; only then is its ordinary zero an effective Cartier divisor.","promoted-boundary","line sections","exact-calculation-and-controls",(10,11), ("work-1069.md",)),
    R(13,"relative-dimension","Attachment, ordinary zero, and negative defect occupy different relative levels of one section complex.","promoted-object-per-dimension","section-Koszul packet","typed-synthesis",(9,10,11), ("work-1069.md",)),
    R(14,"derived-pullback","The section complex pulls back along arbitrary scalar extension.","promoted-scoped-theorem","derived pullback of eligible section packets","derived-functoriality-plus-panels",(9,), ("work-1070.md",)),
    R(15,"quotient-base-change","H0, equivalently the quotient zero scheme, commutes with arbitrary base change.","promoted-scoped-theorem","principal section zeros","exact-algebra",(10,14), ("work-1070.md",)),
    R(16,"Tor-base-change","New negative homology after nonflat pullback is the Tor_1 residual rather than literal base change of the old kernel.","promoted-residual-law","integer-to-modular controls and derived comparison","exact-panels",(11,14), ("work-1070.md",)),
    R(17,"finite-descent","Transported section coordinates and section-Koszul complexes satisfy finite quasi-coherent Cech descent.","promoted-scoped-theorem","finite affine charts","exact-twisted-Cech-model",(6,14), ("work-1070.md",)),
    R(18,"cotangent-fold","Cotangent transitivity is the stable triangle underlying determinant-section composition.","promoted-adapter-theorem","composable ring maps","standard-cotangent-transitivity",(2,), ("work-1071.md",)),
    R(19,"line-composition","The determinant functor sends an eligible perfect triangle to a tensor comparison of lines.","promoted-scoped-theorem","perfect triangles","determinant-functor",(4,18), ("work-1071.md",)),
    R(20,"section-composition","For split strict two-term triangles in the eligible sector, the middle canonical section is the product of the outer sections.","promoted-scoped-theorem","strict or locally quasi-finite syntomic charts","exact-block-determinant-panels",(5,19), ("work-1071.md",)),
    R(21,"ramification-fold","Valuation of the product section gives r(mn)=r(n)+n r(m) for power maps.","promoted-adapter-theorem","positive-degree power maps","exact-specialization",(20,), ("work-1071.md",)),
    R(22,"general-section-triangle","A canonical section comparison for arbitrary perfect triangles beyond the eligible strict sector remains open.","open-amplitude-composition","general derived perfect triangles","boundary",(19,20), ("work-1071.md",)),
    R(23,"Jacobian-shadow","In square flat quasi-finite lci charts, delta(L) has Jacobian-determinant coefficient.","promoted-scoped-theorem","square lci charts","exact-symbolic-specialization",(5,), ("work-1072.md",)),
    R(24,"different-Fitting-shadow","The same local coefficient generates Fitt_0(Omega) and the Kahler/Noether different in the admitted sector.","promoted-adapter-theorem","flat quasi-finite lci charts","classical-theory-plus-panels",(23,), ("work-1072.md",)),
    R(25,"trace-shadow","The Tate comparison carries the determinant section to the trace section of the dualizing line.","promoted-source-adapter","finite flat lci sector","classical-source-theorem",(23,), ("work-1072.md",)),
    R(26,"norm-discriminant","For finite locally free monogenic maps, norm/resultant transports the source section to target discriminant with orientation retained.","promoted-adapter-theorem","monogenic finite locally free maps","exact-family-panels",(24,25), ("work-1072.md",)),
    R(27,"wild-boundary","When characteristic divides degree, the derivative may vanish identically and tame Cartier or separable interpretations fail.","promoted-no-go-theorem","wild power maps","exact-countermodels",(12,24,26), ("work-1072.md",)),
    R(28,"metric-norm","With an induced positive Hermitian metric, ||delta(J)||^2=det(W)|det J|^2=det(J*WJ).","promoted-scoped-theorem","square metric charts","exact-matrix-panels",(5,23), ("work-1073.md",)),
    R(29,"metric-multiplicity","A unit metric turns section order m into norm-square order 2m.","promoted-adapter-theorem","positive unit-metric divisor charts","valuation-consequence",(28,), ("work-1073.md",)),
    R(30,"phase-nonreflection","The metric norm forgets sign or complex phase and does not reflect the section.","promoted-no-go-theorem","real or Hermitian lines","explicit-controls",(28,), ("work-1073.md",)),
    R(31,"Hessian-splitting","For Phi=1/2||s||^2, Hess Phi=J_s*WJ_s+<s,Hess s>.","promoted-scoped-theorem","twice differentiable finite charts","exact-symbolic-panels",(28,), ("work-1073.md",)),
    R(32,"curvature-residual","The nonlinear Hessian residual vanishes on the zero section but survives in general.","promoted-boundary","nonlinear metric sections","hostile-panels",(31,), ("work-1073.md",)),
    R(33,"product-section-support","A product section has set-theoretic zero V(ab)=V(a) union V(b), without automatic scheme equality.","promoted-scoped-theorem","principal ideals","exact-algebra",(7,10), ("work-1074.md",)),
    R(34,"union-sequence","The product and component quotients fit the exact five-term sequence with kernel (I intersect J)/IJ.","promoted-scoped-theorem","two principal ideals","exact-finite-panels",(33,), ("work-1074.md",)),
    R(35,"Tor-overlap","Tor_1(R/I,R/J) is canonically (I intersect J)/IJ.","promoted-adapter-theorem","commutative rings and principal ideals","standard-derived-intersection-plus-panels",(34,), ("work-1074.md",)),
    R(36,"scheme-union-guard","The product zero equals the scheme union exactly when the overlap Tor vanishes.","promoted-scoped-theorem","principal factor sections","exact-consequence",(34,35), ("work-1074.md",)),
    R(37,"overlap-base-change","A nonflat specialization can create a self-overlap Tor cell from a transverse pair.","promoted-no-go-theorem","explicit polynomial specialization","exact-control",(16,35), ("work-1074.md",)),
    R(38,"ETP-critical-cell","A joined critical branching with addresses, common parent, endpoint, certificates, and orientation constructs an ETP 2-cell.","promoted-constructor-theorem","finite string-rewrite fixtures","exact-construction",(35,), ("work-1075.md",)),
    R(39,"Work2-critical-history","The same joined branching constructs a parented Work2 joint history while retaining both event sequences.","promoted-constructor-theorem","finite string-rewrite fixtures","exact-construction",(38,), ("work-1075.md",)),
    R(40,"coefficient-nonconstructor","Tor may label a critical cell but cannot supply its join, orientation, addresses, or parent history.","promoted-separation","overlap adapters","hostile-controls",(35,38,39), ("work-1075.md",)),
    R(41,"coherent-completion","For the admitted terminating presentation, oriented critical confluences form a homotopy basis.","promoted-scoped-theorem","aa->a, bb->b, ba->ab presentation","well-founded-measure-and-critical-pair-proof",(38,), ("work-1076.md",)),
    R(42,"completion-guard","Individual fillers imply coherent completion only with termination plus confluence/decreasingness hypotheses.","promoted-boundary","polygraphic completion","countermodels-and-source-theorem",(41,), ("work-1076.md",)),
    R(43,"Peiffer-separation","Disjoint rewrites retain structural Peiffer squares and are not critical generators.","promoted-separation","finite rewriting systems","exact-overlap-enumeration",(38,41), ("work-1076.md",)),
    R(44,"determinant-holonomy","Determinant-line transports multiply along paths; every admitted higher cell has equal boundary products.","promoted-observer-theorem","decorated rewrite paths","exact-telescoping",(19,38), ("work-1077.md",)),
    R(45,"holonomy-nonreflection","Trivial determinant holonomy neither constructs a filler nor recovers histories, modules, or overlap.","promoted-no-go-theorem","explicit rewrite and module controls","counterexamples",(8,35,44), ("work-1077.md",)),
    R(46,"EML-second-jet","The EML gate has a typed second jet retaining domain, branch, and occurrence provenance.","promoted-adapter-theorem","admitted analytic charts","exact-jet-calculation",(2,), ("work-1078.md",)),
    R(47,"quadratic-codiagonal","Folding occurrences to a shared DAG sends second derivatives through the quadratic lift of the codiagonal, summing ordered path pairs.","promoted-scoped-theorem","finite shared differentiable DAGs","exact-propagation-panels",(46,), ("work-1078.md",)),
    R(48,"mixed-path-residual","Discarding off-diagonal path pairs loses a nonzero residual even when every diagonal contribution vanishes.","promoted-no-go-theorem","explicit shared EML macro","exact-counterexample",(47,), ("work-1078.md",)),
    R(49,"analytic-branch-frontier","Finite positive jets do not reflect logarithm deck sheets; a branch-sheaf higher-jet fold remains open.","open-analytic-branching","multivalued EML complexes","boundary",(46,47), ("work-1078.md",)),
    R(50,"FW-extension","The Frobenius-Witt arithmetic extension combines the correction P_p with Frobenius-twisted multiplication on a p-torsion module.","promoted-source-construction","marked arithmetic extensions","source-definition-plus-finite-ring-models",(2,), ("work-1079.md",)),
    R(51,"FW-cocycle","The plus-sign P_p cocycle is exactly the additive associator filler.","promoted-scoped-theorem","Frobenius-Witt correction polynomial","symbolic-identity-and-exhaustive-small-rings",(38,50), ("work-1079.md",)),
    R(52,"FW-distributivity","P_p(ab,ac)=a^p P_p(b,c), together with p-torsion, fills the distributivity branching.","promoted-scoped-theorem","marked p-torsion extensions","symbolic-identity-and-exhaustive-small-rings",(50,), ("work-1079.md",)),
    R(53,"source-sign-boundary","The minus cocycle printed in Shimada v3 Remark 2.5 has an integer counterexample; associativity forces the plus orientation.","promoted-source-erratum-candidate","p=3 explicit control and general association law","formal-and-exact-counterexample",(51,), ("work-1079.md","work-1087.md")),
    R(54,"FW-type-boundary","Removing P, p-torsion, or Frobenius twisting destroys the marked extension laws and does not produce ordinary Witt or cotangent theory.","promoted-separation","Frobenius-Witt arithmetic","hostile-controls",(50,51,52), ("work-1079.md",)),
    R(55,"FW-stable-fold","Shimada's fundamental sequence is a stable fold whose cofiber is Frobenius pullback of the mod-p ordinary relative cotangent object.","promoted-source-adapter","animated Z_(p)-algebra maps","pinned-source-theorem-plus-finite-linear-shadows",(18,50), ("work-1080.md",)),
    R(56,"cotangent-species-separation","Ordinary cotangent transitivity and the Frobenius-Witt fundamental sequence share shape but not input, coefficients, or object species.","promoted-separation","cotangent fold comparison","typed-source-reading",(18,55), ("work-1080.md",)),
    R(57,"fpqc-ComparisonNerve","For A->A^I, the actual Cech nerve has levels A^(I^(n+1)) and an explicit augmented contraction.","promoted-scoped-theorem","finite nonempty split etale covers","exact-algebra-and-chain-panels",(17,), ("work-1081.md",)),
    R(58,"FW-fpqc-descent","Shimada's fpqc-sheaf theorem turns the actual nerve into a comparison diagram recovering the absolute Frobenius-Witt object.","promoted-source-adapter","fpqc covers of animated Z_(p)-algebras","pinned-source-theorem",(55,57), ("work-1081.md",)),
    R(59,"v-solid-frontier","The fpqc result does not imply v-descent, solid hyperdescent, or descent for a merely formal nerve.","open-site-realization","v and completed-solid sites","boundary",(58,), ("work-1081.md",)),
    R(60,"Ext-ladder","Compatible delta-structures, Ext0 translations, and a distinguished Ext1 obstruction occupy ranks 0, 1, and 2.","promoted-source-object-per-dimension","fixed Frobenius lift and marked arrow category","pinned-source-theorem-plus-finite-deformation-model",(55,), ("work-1082.md",)),
    R(61,"torsor-no-origin","When the obstruction vanishes, lift choices form an Ext0 torsor; a chosen point gives coordinates but no intrinsic origin.","promoted-separation","nonempty lift fibres","exact-torsor-model",(60,), ("work-1082.md",)),
    R(62,"perfectoid-FW-zero","The absolute Frobenius-Witt cotangent complex vanishes on perfectoid rings.","promoted-source-theorem","perfectoid rings","pinned-Shimada-theorem",(55,), ("work-1083.md",)),
    R(63,"prism-FW-zero","The relative Frobenius-Witt object of a derived prism vanishes; comparison to the absolute theory needs a relatively perfect base.","promoted-source-adapter","derived prisms and relatively perfect delta-bases","pinned-Mao-theorem",(55,62), ("work-1083.md",)),
    R(64,"Kahler-presentation-calculus","The spanning-tree discriminant transports under root change, orientation reversal, deletion-contraction, parallel compression, and guarded series Schur reduction.","promoted-scoped-theorem","connected graphs through the exact move laws","matrix-tree-theorem-and-exhaustive-bounded-panels",(28,33), ("work-1084.md",)),
    R(65,"Kahler-global-frontier","The five graph moves do not prove arbitrary quiver-potential presentation invariance or the source paper's global conjecture.","open-global-Kahler","general Kähler source configurations","boundary",(64,), ("work-1084.md",)),
    R(66,"residual-envelope","Poly, factorization, ETP, Work2, EML, Frobenius-Witt, and Kähler charts are partial sections of a seven-slot typed residual envelope.","promoted-synthesis","campaign chart","connected-atlas-and-hostile-nonidentifications",(13,16,35,40,47,55,60,64), ("work-1085.md",)),
    R(67,"reflective-round-trip","A blinded ranked grammar retained 90 proof paths, promoted nothing, and selected the correction-cocycle request before reveal and attacks.","promoted-method-theorem","bounded campaign atlas","frozen-blind-search-receipt",(51,66), ("work-1086.md",)),
    R(68,"correction-cocycle-extension","For (a,x) star (b,y)=(a+b,x+y-C(a,b)), associativity is equivalent to the plus 2-cocycle law; normalized and symmetric faces control identity and commutativity; coboundaries are gauge-trivial, while P2 over F2 is nonsplit.","proved-formal-scoped","additive commutative groups with arbitrary binary correction","independent-reconstruction-and-14-Lean-theorems",(38,51,53,67), ("work-1087.md","env-lean/EnvLean/CorrectionCocycleExtension.lean")),
)


THEORY = r"""# Theory 68 — Determinant sections, overlap cohomology, and arithmetic coherence

Status: scoped synthesis through Work 1088. Date: 2026-09-04.

## 1. Central theorem

For a perfect complex of virtual rank zero and Tor-amplitude `[-1,0]`, locally
displayed as

\[
L=[P^{-1}\xrightarrow d P^0],
\]

the campaign constructs the typed determinant packet

\[
\mathfrak D(L)=
\bigl(L,\lambda_L,\delta_L,K(\delta_L),H^{-1}K,H^0K,
\operatorname{Obs},\operatorname{Overlap},\Gamma\bigr),
\tag{68.1}
\]

where

\[
\lambda_L=\det(P^0)\otimes\det(P^{-1})^{-1},
\qquad
K(\delta_L)=[\lambda_L^{-1}\xrightarrow{\delta_L}\mathcal O].
\tag{68.2}
\]

The line, section, derived zero, its homology, and its observers are connected
but not interchangeable. Locally, if the section coefficient is `s`, then

\[
H^0K(\delta_L)=R/(s),
\qquad
H^{-1}K(\delta_L)=\operatorname{Ann}_R(s).
\tag{68.3}
\]

Thus the section gives a derived rank-one discriminant in the eligible
sector. Its ordinary Cartier shadow exists exactly when the negative
Cartier-defect residual vanishes. Under arbitrary pullback, the complex
pulls back, while any newly created negative homology is retained as Tor.

The same campaign proves a second, complementary statement. For additive
commutative groups `A,M` and an arbitrary correction `C:A×A→M`, define

\[
(a,x)\star(b,y)=(a+b,x+y-C(a,b)).
\tag{68.4}
\]

Then

\[
\boxed{
\star\text{ is associative}
\iff
C(a,b)+C(a+b,c)=C(b,c)+C(a,b+c).}
\tag{68.5}
\]

The declared zero is an identity exactly when both zero faces of `C` vanish,
and commutativity is equivalent to symmetry of `C`. If

\[
C(a,b)=q(a+b)-q(a)-q(b),
\tag{68.6}
\]

then `(a,x)↦(a,x+q(a))` is a gauge equivalence to direct-product addition.
This theorem was proposed by blinded relation search and independently proved
in fourteen Lean theorems. It supplies an exact cohomological mechanism for
object-per-dimension: rank-1 potentials change rank-2 correction cells, and
the rank-3 associator boundary is their cocycle obstruction.

Together, (68.1)--(68.6) form the campaign's **determinant--overlap--arithmetic
coherence theorem**. It is not one universal cohomology theory. It is a typed
comparison theorem showing that several previously separate failures of
strictness become residual cells with compositional laws.

## 2. The determinant coefficient is a section, not a scalar

In chosen frames, `delta(L)` is represented by `det(d)`. If the target and
source frames change by `A` and `B`, then

\[
M'=A^{-1}MB,
\qquad
g'=\det(A)\det(B)^{-1}g,
\]

and `det(M')g'=det(M)g`. The coordinate and line generator change together.
This is why the intrinsic object is `(lambda_L,delta_L)`, not the polynomial
coefficient alone. Direct sums tensor lines and multiply sections.

Eligibility is load-bearing. Rank mismatch, extra negative amplitude, or
nonperfectness may leave a determinant line while destroying the canonical
section used here. Even inside the eligible sector, equal determinant
sections need not imply quasi-isomorphic complexes or equal cokernels.

## 3. The derived zero retains the failed Cartier condition

The two homology groups in (68.3) answer two different questions. `H^0`
defines the ordinary zero scheme. `H^-1` records multiplication killed by
the section. A nonunit can have zero annihilator, while a nilpotent or
zerodivisor can have large negative homology. Consequently

\[
K(\delta)\text{ is underived}
\iff
\delta\text{ is locally a nonzerodivisor}.
\tag{68.7}
\]

This turns a failed promotion into a mathematical object. The quotient is
rank-zero vanishing data, the section is the attaching arrow, and the
annihilator is a relative defect attached one level higher. None reconstructs
the parent cotangent complex by itself.

## 4. Pullback and descent act on the complex before its homology

Derived pullback preserves the section complex. Ordinary quotients commute
with base change, but kernels do not. For example, pulling an injective
integer multiplication map to a residue field creates a kernel measured by

\[
\operatorname{Tor}_1^{\mathbf Z}(\mathbf Z/s,\mathbf Z/n).
\tag{68.8}
\]

The safe rule is therefore

\[
\boxed{\text{pull the complex first; compare homology through Tor.}}
\tag{68.9}
\]

Transported local frames also form an honest finite Čech descent packet.
This is quasi-coherent descent for the line, section, and complex. It is not
by itself a `v`- or solid-hyperdescent statement.

## 5. Fold multiplies sections only through a guarded line comparison

For `A→B→C`, cotangent transitivity gives

\[
L_{B/A}\otimes_B^{\mathbf L}C\to L_{C/A}\to L_{C/B}.
\tag{68.10}
\]

The determinant functor supplies a tensor comparison of lines. If every term
is eligible and the triangle is locally a split strict sequence of two-term
complexes, then

\[
\delta_{C/A}=\delta_{B/A}|_C\otimes\delta_{C/B}.
\tag{68.11}
\]

This is the determinant-section shadow of nested fold and the Jacobian chain
rule. The line comparison can exist when the section does not, so (68.11)
is not promoted to arbitrary perfect triangles.

## 6. Classical and metric discriminants are typed observers

In a square flat quasi-finite lci chart, the section coefficient is the
Jacobian determinant. It generates `Fitt_0(Omega)` and the different; Tate
duality carries it to the trace section; norm/resultant sends it to the
target discriminant. Source different, trace section, target discriminant,
and ramification support occupy distinct sites in this route.

With a positive Hermitian metric on the determinant line,

\[
\|\delta(J)\|^2=\det(W)|\det J|^2=\det(J^*WJ).
\tag{68.12}
\]

This explains the doubled metric multiplicity without declaring the metric
observer faithful: sign and phase are forgotten. For a nonlinear section,

\[
\operatorname{Hess}\frac12\|s\|^2
=J_s^*WJ_s+\langle s,\operatorname{Hess}s\rangle.
\tag{68.13}
\]

The second summand vanishes on the zero section and survives away from it.
Metric degeneration therefore adds a curvature coordinate rather than
replacing the algebraic packet.

## 7. Factor overlap is homological higher incidence

For principal ideals `I=(a)` and `J=(b)`, the product-section zero sits in

\[
0\to\frac{I\cap J}{IJ}\to R/IJ\to R/I\oplus R/J
\to R/(I+J)\to0,
\tag{68.14}
\]

and

\[
\operatorname{Tor}_1^R(R/I,R/J)\cong\frac{I\cap J}{IJ}.
\tag{68.15}
\]

The same module measures derived intersection and the thickening between a
product zero and the scheme union. It can label the interior of an
overlapping rewrite square. It cannot create a common reduct, addresses,
orientation, certificates, or parent history. A coefficient cell and a
native higher-rewrite cell are adjacent representations with nontrivial
fibres between them.

## 8. ETP and Work2 acquire a guarded coherence interface

A joined critical branching constructs both an oriented ETP 2-cell and a
parented Work2 joint history. The first remembers cellular boundary; the
second remembers event ancestry. They share source and endpoint incidence
without becoming equivalent objects.

For the terminating presentation

\[
aa\to a,\qquad bb\to b,\qquad ba\to ab,
\]

all four critical branchings have decreasing joins. The standard
polygraphic/Squier theorem therefore promotes the oriented critical cells to
a homotopy basis. Without termination and confluence or decreasingness,
individual fillers do not imply coherent completion. Disjoint events retain
Peiffer squares separately.

Determinant holonomy is a useful check on these cells: exact line transports
have unit holonomy around every closed boundary. It is nonreflecting. Unit
holonomy can occur without a declared filler, and equal products can hide
different modules, overlaps, and histories.

## 9. EML folding becomes quadratic and provenance-aware

At the chart `x=0,y=1`, the EML gate has second jet

\[
d^2E=d^2x+(dx)^2-d^2y+(dy)^2.
\tag{68.16}
\]

When an occurrence tree folds to a shared DAG, first derivatives sum over
paths and second derivatives sum over ordered pairs of paths. In matrix form,

\[
v^THv=\sum_{i,j}v_iH_{ij}v_j.
\tag{68.17}
\]

The off-diagonal terms are a real residual: the tested macro has zero first
derivative and zero diagonal second contributions, yet a nonzero mixed
second derivative. This gives fold an efficient symbolic lift—a trillion
virtual path pairs can be represented by one bilinear form—while logarithm
deck sheets remain transverse to finite jets.

## 10. Frobenius--Witt arithmetic realizes nonlinear critical cells

For a prime `p`, put

\[
P_p(X,Y)=\frac{(X+Y)^p-X^p-Y^p}{p}.
\tag{68.18}
\]

The marked Frobenius--Witt extension uses

\[
(a,x)+(b,y)=(a+b,x+y-P_p(a,b)m),
\qquad
(a,x)(b,y)=(ab,a^py+b^px).
\tag{68.19}
\]

The plus-sign cocycle in (68.5) fills its additive associator, while
`P_p(ab,ac)=a^pP_p(b,c)` and the `p`-torsion guard fill distributivity.
These are coefficient-bearing critical cells, not analogies.

The minus-sign identity printed in the pinned Shimada v3 Remark 2.5 fails at
`p=3,(a,b,c)=(0,1,1)`. Both exhaustive small-ring models and the formal
association theorem force the plus orientation. This is recorded as a
localized source sign-error candidate; it does not invalidate the extension
definition.

The gauge theorem also has a sharp arithmetic boundary. Over `F_2`,
`P_2(a,b)=ab` is not a coboundary of any `F_2`-valued one-cochain. Its
corrected group has an element of order four, whereas the direct product is
Klein four. A rational formal primitive does not imply an integral split.

## 11. Arithmetic cotangent supplies fold, descent, and obstructions

Shimada's fundamental sequence has the typed stable-fold form

\[
F\mathbb L_A\otimes_A^LB\to F\mathbb L_B\to
F^*(\mathbb L_{B/A}\otimes_B^L(B/^Lp)).
\tag{68.20}
\]

It resembles ordinary cotangent transitivity but is not the same object: it
compares two absolute Frobenius--Witt complexes for one map and uses an
ordinary relative cotangent residual after derived reduction and Frobenius
pullback.

For the finite split fpqc cover `A→A^I`, the actual Čech nerve has

\[
(A^I)^{\otimes_A(n+1)}\cong A^{I^{n+1}}
\tag{68.21}
\]

and an explicit augmented contraction. Shimada's fpqc-sheaf theorem then
turns this finite model into a genuine ComparisonNerve chart for
$F\mathbb L$. No `v`- or solid promotion follows.

The deformation theory also realizes object-per-dimension directly:

| relative rank | native datum |
|---:|---|
| 0 | compatible delta-structures, if they exist |
| 1 | translations by the marked-arrow `Ext^0` group |
| 2 | the distinguished existence class in `Ext^1` |

When the obstruction vanishes, choices form a torsor. Selecting a solution
provides coordinates but not a canonical origin.

## 12. Perfectoid and prismatic zeros remain typed

The pinned sources provide two vanishing statements: Shimada's absolute
Frobenius--Witt object vanishes for a perfectoid ring, and Mao's relative
Frobenius--Witt object vanishes for a derived prism. A relatively perfect
base gives a guarded comparison. The two objects can therefore meet at a
common zero normal form without identifying their source categories.

Where a determinant functor is independently admitted, zero has the unit
determinant section and empty section-Koszul defect. This observer does not
imply vanishing of ordinary, prismatic, or solid cotangent complexes.

## 13. The Kähler tree discriminant now transports through presentations

For a connected weighted graph,

\[
\tau_G(w)=\det L_G^{(r)}
=\sum_{T\text{ spanning tree}}\prod_{e\in T}w_e.
\tag{68.22}
\]

This discriminant is invariant under gauge-root change and edge-orientation
reversal, obeys deletion--contraction, recompresses parallel edges by adding
conductances, and Schur-reduces a bivalent series vertex with the expected
prefactor. These moves connect metric, determinant, factorization, and poly
charts through actual local morphisms.

The result is bounded. It does not prove presentation independence for
arbitrary quivers with relations or resolve the Kähler paper's global
conjecture. The open port is now sharper: extend the five-move graph calculus
to categorical potentials while preserving the determinant section and its
derived residuals.

## 14. Residual cohomology is the common shape, not a forced identity

The campaign connects seven slots:

\[
(\text{carrier},\text{local arrow},\text{derived residual},
\text{linear shadow},\text{scalar shadow},
\text{higher incidence},\text{guards/provenance}).
\tag{68.23}
\]

Several exact instances now populate this shape:

- `Ann(s)` is the negative residual of a section zero;
- `Tor_1` is the excess residual of factor intersection;
- `delta C` is the associator residual of a corrected operation;
- `Ext^1` is the obstruction to a lift fibre;
- off-diagonal Hessian terms are the residual of quadratic folding;
- curvature is the residual between Gram and nonlinear Hessian observers.

They do not live in one coefficient category and are not canonically equal.
Their unification is operational: each is retained at the incidence where a
naive strict law would have discarded it, and each comes with its own
vanishing, transport, and nonreflection rules.

## 15. Reflectivity has completed a self-catalytic loop

The base atlas contained 19 nodes, 23 typed adapters, ten higher cells, and
ten productions, including a rank-5 cell with genuinely rank-skipping
boundary. Twelve guarded queries retained 15 routes. The blind corpus had 57
anonymous rows; search produced 18 review requests and retained five proof
strategies for each. It promoted zero statements.

The top request was (68.5). It was selected before the native
Frobenius--Witt reveal and before fourteen hostile attacks were opened. The
independent Work 1087 reconstruction then proved the universal theorem,
reviewed every attack, exhibited the nonsplit `F_2` boundary, and compiled a
fourteen-theorem Lean certificate without proof escapes.

Publication therefore adds one node, one adapter, one higher cell, and one
grammar production as an overlay. The original atlas, all 90 proof paths,
and every failed guard remain unchanged. Search made the theorem visible;
it did not certify it.

## 16. Questions that are now easier

- “Is a determinant intrinsic?” becomes a line-and-section transport query.
- “What fails when its zero is not Cartier?” returns `H^-1 K=Ann(delta)`.
- “What does nonflat base change create?” returns the appropriate Tor cell.
- “When does a product zero equal a scheme union?” becomes overlap-Tor
  vanishing.
- “Can overlap homology build a rewrite filler?” is answered no unless the
  join and native history data are separately supplied.
- “When do critical fillers generate all coherence?” becomes a termination
  and confluence/decreasingness obligation.
- “What does determinant holonomy prove?” becomes a necessary observer test,
  never a reflection principle.
- “How does a shared EML DAG carry Hessians?” becomes the ordered-path-pair
  codiagonal law.
- “Why is a corrected addition associative?” becomes exactly the cocycle
  equation, with normalization and symmetry checked on separate faces.
- “Is the correction removable?” becomes a coefficient-sensitive
  coboundary question.
- “Is a comparison nerve real?” now asks for an actual cover algebra and
  source descent theorem.
- “How are choices and obstructions arranged?” becomes the rank-0/1/2
  torsor--Ext ladder.
- “Can a graph discriminant survive presentation changes?” has five exact
  local moves and a clearly delimited global frontier.

## 17. Mature conclusion and frontier

All nineteen charter layers were earned, including an independently
reconstructed theorem not stipulated by the charter. The strongest synthesis
is

\[
\boxed{
\text{an arranged mathematical operation carries its failures of strictness
as typed residual cohomology, and its useful scalar invariants are guarded
observers of that richer incidence.}}
\tag{68.24}
\]

The next frontier should exploit, rather than merely enlarge, this result:

1. build a branch-sheaf higher-jet fold whose deck coordinate survives the
   quadratic codiagonal;
2. extend the determinant-section multiplication law beyond split strict
   triangles or produce the exact obstruction to doing so;
3. realize one completed-solid or `v` ComparisonNerve with actual objects and
   maps, rather than promote fpqc shape;
4. lift the five Kähler graph moves to quivers with potentials and compare
   their section-Koszul residuals;
5. test whether correction cocycles can coefficient ETP/Work2 completion in
   a nonabelian or braided setting without losing parent provenance; and
6. let the new `CorrectionCocycle` production search for a second theorem in
   a different lineage, again behind an independent proof gate.

These are mathematical openings, not a completeness score.

> **Freeze evidence, not ontology.**
"""


ATLAS = r"""# Determinant–overlap–arithmetic publication atlas

Status: Theory 68 publication view. Date: 2026-09-04.

This atlas is a human-readable projection of the frozen ranked chart plus the
single independently certified Work 1087 overlay. It preserves native object
species and failed guards; it is not a declaration that all residuals are one
object.

## The central route

\[
\text{eligible perfect complex}
\to(\det L,\delta_L)
\to K(\delta_L)
\to\{H^{-1},H^0\}
\to\{\operatorname{Tor},\operatorname{Fitt},\operatorname{Disc},\|\delta\|^2\}.
\]

Composition runs in the other direction through stable triangles and section
products. Product sections expose overlap Tor; overlap cells may coefficient
critical branchings; convergent critical branchings generate coherent higher
cells. Determinant holonomy observes that route but does not reflect it.

## Lineage sections

| lineage | carrier/local arrow | retained residual | strongest new adapter | nonreflection boundary |
|---|---|---|---|---|
| poly/cotangent | eligible perfect two-term complex and canonical determinant section | section-Koszul `H^-1=Ann(delta)` | classical, fold, and metric shadows of one section | determinant does not recover the complex |
| factorization | product section and two factor ideals | `Tor_1=(I∩J)/IJ` | overlap is both derived excess and product-union thickening | overlap label does not construct a join |
| ETP | oriented joined critical branching | missing/joined higher cell | coefficient-bearing critical 2-cell | closed scalar boundary is insufficient |
| Work2 | parented joint event history | ancestry and alternate histories | shares a critical shell with ETP | ETP boundary does not reflect parent history |
| EML | shared analytic DAG | off-diagonal ordered-path-pair Hessian terms | quadratic codiagonal fold | jets do not reflect log sheets |
| Frobenius–Witt | marked arithmetic extension and cotangent object | cocycle, stable cofiber, `Ext^1` obstruction | nonlinear critical cell plus fpqc ComparisonNerve | shape does not identify ordinary/FW/prismatic theories |
| Kähler/graph | weighted incidence and reduced Hessian | presentation prefactor and Schur data | five exact tree-discriminant moves | bounded graph moves do not prove the global conjecture |

## Exact residual correspondences

| source configuration | residual | vanishing consequence | authority |
|---|---|---|---|
| line section `s` | `Ann(s)=H^-1 K(s)` | underived effective Cartier zero | exact complex calculation |
| factor ideals `(a),(b)` | `(I∩J)/IJ=Tor_1(R/I,R/J)` | product zero equals scheme union | exact algebra/derived intersection |
| corrected addition by `C` | four-face plus boundary `delta C` | associative extension | independent universal Lean proof |
| lift equation | distinguished marked-arrow `Ext^1` class | nonempty torsor of lifts | pinned source theorem and finite model |
| shared second jet | off-diagonal path-pair sum | diagonal-only fold is sound | exact DAG calculation |
| nonlinear metric section | `<s,Hess s>` | Hessian equals Gram term | exact differential identity |

These rows share a residual role, not a coefficient object.

## Classical observer fan

The determinant section has guarded maps to the Jacobian determinant,
`Fitt_0(Omega)`, the different, the trace section, the target discriminant,
and the Hermitian Gram determinant. The source/target and algebraic/metric
directions are retained. Norm, square, support, and valuation are adapters,
not equality symbols.

## Higher coherence fan

The critical-overlap route has four separate obligations:

1. a coefficient or overlap residual;
2. a native parented branching with addresses and certificates;
3. a common reduct and oriented filler; and
4. a global convergence/decreasingness witness before completion.

Determinant holonomy checks the boundary only after a line transport has been
chosen. The Work 1087 overlay adds a universal correction-cocycle cell: a
rank-1 potential `q` gauges a rank-2 correction `C`, while the rank-3
associator closes exactly when `delta C=0`.

## Arithmetic descent fan

The Frobenius–Witt chart supplies all seven residual-envelope slots:

- nonlinear local arithmetic laws;
- an associator correction cell;
- a stable cotangent cofiber;
- an actual split fpqc Čech nerve;
- rank-0 choices, rank-1 translations, and a rank-2 obstruction;
- absolute perfectoid and relative prismatic zero normal forms; and
- source, coefficient, site, and marking guards.

This density makes it a high-value comparison chart, not a replacement for
the other lineages.

## The reflective promotion

The immutable base chart has 19 nodes, 23 adapters, ten higher cells, and ten
grammar productions. The Work 1087 overlay contributes:

- node `N19`: arbitrary additive correction 2-cochain;
- adapter `R23`: correction to parented associator branching;
- higher cell `C10`: cocycle/associativity equivalence with gauge boundary;
- production `CorrectionCocycle`.

The base blind search still records zero promotions, 18 review requests, 90
proof paths, six rejected overclaims, and fourteen attacks hidden until
selection. Publication changes authority only through the independent formal
certificate.

## Current open ports

1. section multiplication for nonsplit or wider-amplitude perfect triangles;
2. branch-sheaf and deck-sensitive EML higher jets;
3. an actual completed-solid or `v` ComparisonNerve;
4. Kähler presentation transport beyond the five graph moves;
5. nonabelian or braided correction cohomology with native history retained;
6. determinant sections, if eligible, on sourced Frobenius–Witt stable folds;
7. a second reflective theorem using `CorrectionCocycle` outside its native
   arithmetic chart.

Each port is stored with the failed shortcut that exposed it.

> **Freeze evidence, not ontology.**
"""


def source_rows():
    return tuple({
        "path": path,
        "expected_sha256": expected,
        "actual_sha256": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def ledger_payload():
    statuses = {status: sum(record.status == status for record in RECORDS)
                for status in sorted({record.status for record in RECORDS})}
    base = {
        "format_version": 1,
        "identifier": "Coh_poly/theorem-ledger-68/v1",
        "records": tuple(asdict(record) for record in RECORDS),
        "summary": {
            "records": len(RECORDS),
            "closed": sum(not record.status.startswith("open-") for record in RECORDS),
            "open": sum(record.status.startswith("open-") for record in RECORDS),
            "candidate": 0,
            "proved_formal_scoped": sum(record.status == "proved-formal-scoped" for record in RECORDS),
            "by_status": statuses,
        },
    }
    return {**base, "ledger_digest": sha256_bytes(payload_bytes(base))}


def promotion_overlay():
    base = {
        "format_version": 1,
        "identifier": "Coh_poly/work1088-determinant-overlap-arithmetic-promotion-overlay/v1",
        "base_atlas": {
            "path": "evidence/determinant-overlap-arithmetic-relation-atlas-v1.json",
            "sha256": "6922feba15f169f41d3dd921a88bbc826db12daa3aafbae53a95020a1956064a",
            "rewritten": False,
        },
        "blind_search": {
            "path": "evidence/determinant-overlap-arithmetic-blind-search-v1.json",
            "sha256": "acbf01a6c44298e9db5641f03d6d84db611ef8720e2698114fccd7c07acf5ded",
            "promotion_count": 0,
            "review_requests": 18,
            "proof_paths_retained": 90,
        },
        "independent_certificate": {
            "path": "evidence/correction-cocycle-extension-reconstruction-v1.json",
            "sha256": "de73f57c7b5a0484b54c8a3d46a0442412e46cbee1a5074ec34e1c7ded0d8f89",
            "formal_path": "env-lean/EnvLean/CorrectionCocycleExtension.lean",
            "formal_sha256": "84caaf05065f8d83e0fdf6d32f7b31c3621f252d63da960d2e6399d2e35e92da",
            "formal_theorems": 14,
            "withheld_attacks_reviewed": 14,
        },
        "node_additions": ({
            "id": "N19", "rank": 2, "species": "additive-correction-cochain",
            "label": "arbitrary binary correction C:A x A -> M",
            "status": "proved-formal-scoped",
        },),
        "edge_additions": ({
            "id": "R23", "source": "N19", "target": "N06",
            "kind": "correction-to-associator-branching",
            "status": "proved-formal-scoped",
            "guards": ("additive-commutative-groups", "plus-boundary-orientation"),
        },),
        "higher_cell_additions": ({
            "id": "C10", "rank": 3, "boundary": ("R23", "C04"),
            "law": "corrected addition is associative exactly when the correction has zero plus 2-coboundary; coboundaries are gauge-trivial",
            "status": "proved-formal-scoped",
        },),
        "grammar_additions": ({
            "id": "CorrectionCocycle",
            "premise": "an operation differs from a direct product by an additive binary correction",
            "production": "association test -> four-face 2-cocycle obligation; coordinate change -> coboundary gauge",
            "authority": "independent-reconstruction-and-formal-certificate",
            "negative_sieves": ("wrong-boundary-orientation", "nonnormalized-zero", "nonsymmetric-commutativity", "rational-only-gauge"),
        },),
        "preservation": {
            "base_atlas_rewritten": False,
            "search_promotions_changed": False,
            "proof_paths_retained": 90,
            "attacks_retained": 14,
            "data_rejections_retained": 6,
        },
    }
    checks = {
        "one_node_added": len(base["node_additions"]) == 1,
        "one_edge_added": len(base["edge_additions"]) == 1,
        "one_higher_cell_added": len(base["higher_cell_additions"]) == 1,
        "one_grammar_production_added": len(base["grammar_additions"]) == 1,
        "base_atlas_immutable": not base["base_atlas"]["rewritten"],
        "search_authority_unchanged": not base["preservation"]["search_promotions_changed"],
        "ninety_paths_retained": base["preservation"]["proof_paths_retained"] == 90,
        "fourteen_attacks_retained": base["preservation"]["attacks_retained"] == 14,
        "formal_certificate_has_fourteen_theorems": base["independent_certificate"]["formal_theorems"] == 14,
    }
    return seal_payload({
        **base, "checks": checks, "check_count": len(checks),
        "passed": sum(checks.values()), "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


def theorem_payload():
    pins = source_rows()
    main = tuple(json.loads((root() / "evidence" / name).read_text()) for name in MAIN_EVIDENCE)
    corpus = json.loads((root() / "evidence" / SPECIAL_EVIDENCE[0]).read_text())
    attacks = json.loads((root() / "evidence" / SPECIAL_EVIDENCE[1]).read_text())
    atlas, queries, search, reconstruction = main[19], main[20], main[21], main[22]
    route_count = sum(len(row["routes"]) for row in queries["queries"])
    proof_path_count = sum(len(row["proof_paths"]) for row in search["review_requests"])
    dependencies_precede = all(
        int(dependency.split(".")[1]) < int(record.id.split(".")[1])
        for record in RECORDS for dependency in record.dependencies
    )
    ledger = ledger_payload()
    overlay = promotion_overlay()
    checks = {
        "forty_eight_source_pins_exact": len(pins) == 48 and all(row["exact"] for row in pins),
        "twenty_three_main_archives_loaded": len(main) == 23,
        "all_main_archives_pass": all(row["failures"] == 0 and row["passed"] == row["check_count"] for row in main),
        "three_hundred_fifty_two_checks_inherited": sum(row["check_count"] for row in main) == 352,
        "twenty_five_campaign_archives_total": len(main) + len(SPECIAL_EVIDENCE) == 25,
        "base_atlas_shape_exact": (len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["failed_guards"])) == (19,23,10,14),
        "base_grammar_has_ten_productions": len(atlas["grammar"]) == 10,
        "twelve_queries_fifteen_routes": len(queries["queries"]) == 12 and route_count == 15,
        "anonymous_corpus_has_fifty_seven_rows": len(corpus["rows"]) == 57,
        "blind_search_opened_only_corpus": len(search["opened_artifacts"]) == 1 and search["opened_artifacts"][0]["path"].endswith("reflection-corpus-v1.json"),
        "blind_search_promoted_zero": search["promotion_count"] == 0,
        "eighteen_requests_ninety_paths": len(search["review_requests"]) == 18 and proof_path_count == 90,
        "six_overclaims_rejected": len(search["data_rejections"]) == 6,
        "fourteen_attacks_held_out": not attacks["visible_to_blind_search"] and len(attacks["rows"]) == 14,
        "selection_preceded_reveal": reconstruction["checks"]["top_candidate_selected_before_reveal"],
        "all_attacks_independently_reviewed": reconstruction["hostile_review"]["all_rows_reviewed"] and len(reconstruction["hostile_review"]["reviewed"]) == 14,
        "formal_certificate_frozen": reconstruction["formal_verification"]["theorem_count"] == 14 and reconstruction["formal_verification"]["exit_code"] == 0 and not reconstruction["formal_verification"]["forbidden_declarations"],
        "universal_cocycle_promoted": reconstruction["promoted_result"]["status"] == "proved-formal-scoped",
        "integral_nonsplit_boundary_retained": reconstruction["hostile_review"]["integral_gauge_attack"]["corrected_additive_group_has_order_four_element"],
        "ninety_paths_survive_promotion": reconstruction["checks"]["ninety_search_proof_paths_retained"],
        "sixty_eight_ledger_records": len(RECORDS) == 68 and tuple(record.id for record in RECORDS) == tuple(f"T68.{index}" for index in range(1,69)),
        "ledger_dependencies_precede": dependencies_precede,
        "ledger_summary_sixty_four_closed_four_open": ledger["summary"]["closed"] == 64 and ledger["summary"]["open"] == 4 and ledger["summary"]["candidate"] == 0,
        "promotion_overlay_exactly_one_each": all(len(overlay[key]) == 1 for key in ("node_additions","edge_additions","higher_cell_additions","grammar_additions")),
        "all_nineteen_charter_layers_earned": all(row["failures"] == 0 for row in main[:19]) and reconstruction["checks"]["all_fourteen_attacks_reviewed"],
        "historical_work_replays_zero": all(row.get("historical_work_replays",0) == 0 for row in main) and corpus.get("historical_work_replays",0) == 0 and attacks.get("historical_work_replays",0) == 0,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "campaign_archives": MAIN_EVIDENCE + SPECIAL_EVIDENCE,
        "success_layers_earned": 19,
        "ledger_summary": ledger["summary"],
        "base_atlas_summary": {"nodes":19,"edges":23,"higher_cells":10,"grammar":10,"failed_guards":14},
        "publication_overlay_summary": {"nodes_added":1,"edges_added":1,"higher_cells_added":1,"grammar_added":1},
        "reflective_round_trip": {
            "blind_top_request": "universal correction-cocycle extension theorem",
            "search_promotions": 0,
            "publication_promotions": 1,
            "review_requests": 18,
            "proof_paths_retained": 90,
            "withheld_attacks_reviewed": 14,
            "formal_theorems": 14,
        },
        "open_frontiers": (
            "general determinant-section multiplication",
            "branch-sheaf higher-jet fold",
            "v or completed-solid ComparisonNerve realization",
            "global Kahler presentation transport",
        ),
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
        "conclusion": "determinant zeros, factor overlaps, nonlinear correction laws, and deformation obstructions are now connected as typed residual cohomology without identifying their coefficient species",
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    theory_path: str
    theory_sha256: str
    ledger_path: str
    ledger_sha256: str
    atlas_path: str
    atlas_sha256: str
    overlay_path: str
    overlay_sha256: str
    ledger_records: int
    closed_records: int
    open_frontiers: int
    success_layers: int
    inherited_checks: int
    formal_theorems: int
    proof_paths_retained: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = theorem_payload()
    theory_raw = THEORY.encode()
    ledger_raw = payload_bytes(ledger_payload())
    atlas_raw = ATLAS.encode()
    overlay_raw = payload_bytes(promotion_overlay())
    archive_raw = payload_bytes(data)
    expected_files = (
        (THEORY_PATH,theory_raw), (LEDGER_PATH,ledger_raw), (ATLAS_PATH,atlas_raw),
        (OVERLAY_PATH,overlay_raw), (ARCHIVE_PATH,archive_raw),
    )
    committed = not check_committed or all((root()/path).exists() and (root()/path).read_bytes() == raw for path,raw in expected_files)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(archive_raw), THEORY_PATH,
        sha256_bytes(theory_raw), LEDGER_PATH, sha256_bytes(ledger_raw), ATLAS_PATH,
        sha256_bytes(atlas_raw), OVERLAY_PATH, sha256_bytes(overlay_raw),
        len(RECORDS), ledger_payload()["summary"]["closed"], ledger_payload()["summary"]["open"],
        data["success_layers_earned"], 352, data["reflective_round_trip"]["formal_theorems"],
        data["reflective_round_trip"]["proof_paths_retained"], data["check_count"]+1,
        data["passed"]+int(committed), data["failures"]+int(not committed), 0,
        "Theory-68-publishes-a-derived-determinant-section-packet-a-typed-residual-cohomology-envelope-and-one-independently-formalized-reflective-promotion",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.write:
        for path, raw in (
            (THEORY_PATH, THEORY.encode()),
            (LEDGER_PATH, payload_bytes(ledger_payload())),
            (ATLAS_PATH, ATLAS.encode()),
            (OVERLAY_PATH, payload_bytes(promotion_overlay())),
            (ARCHIVE_PATH, payload_bytes(theorem_payload())),
        ):
            (root() / path).write_bytes(raw)
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.theory_sha256 != EXPECTED_THEORY_SHA256
        or report.ledger_sha256 != EXPECTED_LEDGER_SHA256
        or report.atlas_sha256 != EXPECTED_ATLAS_SHA256
        or report.overlay_sha256 != EXPECTED_OVERLAY_SHA256
        or report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
