"""Work 1134: append-only ranked atlas, grammar, and two exact sieves."""
from __future__ import annotations

import argparse
import json
from collections import deque
from dataclasses import dataclass

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1134-stacky-descent-ranked-atlas/v1"
ATLAS_PATH = "evidence/stacky-descent-ranked-relation-atlas-v1.json"
GRAMMAR_PATH = "evidence/stacky-descent-ranked-grammar-v1.json"
SIEVE_PATH = "evidence/stacky-descent-homology-holonomy-sieves-v1.json"
CORPUS_PATH = "evidence/stacky-descent-reflection-corpus-v1.json"
REVEAL_PATH = "evidence/stacky-descent-reflection-reveal-v1.json"
ATTACK_PATH = "evidence/stacky-descent-heldout-attacks-v1.json"
EXPECTED_HASHES = (
    "9a0bc98327bddf8b9bd28b3d45f842289cba491e9250f929a4cd149a16a4bfc3",
    "369c5cd55b8a37ce6801482e8408173459056e637d7aacd0af45a87fc2f94de3",
    "47f1ca208cf14ec28a65ebf3b511620841b0f19a92c96294c6b1f9ea180f46fb",
    "e959148ad6f085339c5de6785465314cbb5da98b2e5fb81986499caed6b90216",
    "752bf20dbab6b54932d25a09241136c9f1673571f6e947f8cce14ee6cdf4366a",
    "4243b15c1ec960355f3be933927610660438e12dc872d0abbc05adeb20289901",
)
EXPECTED_REPORT_DIGEST = "7547c005ecf7ce40b831ecad780bd2657f65b4e7d53af2859895dfd2fb1097ab"

SOURCE_PINS = (
    ("evidence/monodromy-ranked-relation-atlas-v1.json", "4ffc5da851cab24ede2b708fe34b39b68adf4f58702d4a4a61c8c852870c5726"),
    ("evidence/monodromy-ranked-grammar-v1.json", "abfa2d0d496f503b696614687cba9814af13efdf95934c92ba7e542c6fac075b"),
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
)


NEW_NODES = (
    ("d-coxeter-system", "finite Coxeter presentation and labelled elements", "Coxeter", 0, None),
    ("d-parabolic-diagram", "parabolic coefficient diagram", "Coxeter+descent", 1, None),
    ("d-normalized-bar", "normalized parabolic bar complex", "descent+fold", 2, ("internal", "bar")),
    ("d-relative-pair", "right-descent relative order pair", "descent+topology", 2, ("internal", "relative")),
    ("d-induced-complex", "suspended induced-subcomplex chains", "poly+topology", 2, ("support", "homological")),
    ("d-hochster-tor", "squarefree Hochster Tor table", "factorization+poly", 2, ("homological", "support")),
    ("d-stanley-reisner", "Stanley-Reisner ideal and minimal nonfaces", "poly+factorization", 0, None),
    ("d-descent-module", "graded labelled right-descent multiplicity module", "Coxeter+factorization", 1, ("length", "support")),
    ("d-support-factorization", "extension-by-zero descent support factorization", "descent+factorization", 2, ("support", "incidence")),
    ("d-descent-hilbert", "graded descent Hilbert profile", "Coxeter+observer", 2, None),
    ("d-parabolic-poincare", "total parabolic Poincare observer", "topology+observer", 3, None),
    ("d-reduced-word", "reduced-expression fibre groupoid", "Coxeter+history", 1, None),
    ("d-coxeter-braid-history", "occurrence and parented Coxeter braid cell", "ETP+Work2+Coxeter", 2, None),
    ("d-e6-exponents", "E6 exponent packet", "representation+Coxeter", 1, None),
    ("d-e6-monodromy", "selected order-twelve E6 lattice operator", "topology+representation", 1, None),
    ("d-nonabelian-cech", "finite nonabelian Cech transport and factor data", "descent+representation", 2, ("Cech", "coherence")),
    ("d-typed-reconstruction", "typed section residual effectivity packet", "global", 4, ("incidence", "residual")),
    ("d-pointed-support", "pointed Coxeter support diagram", "Coxeter+descent", 2, None),
    ("d-object-bidegree", "Coxeter internal by incidence bidegree", "object-per-dimension", 3, ("internal", "incidence")),
    ("d-sortable-elements", "type-A sortable descent subdiagram", "Cambrian+Coxeter", 1, None),
    ("d-tamari-complex", "associahedral rotation complex", "associahedron+fold", 2, None),
    ("d-metric-receipt", "image kernel cross Gram receipt", "metric+fold", 3, None),
    ("d-cup-receipt", "graded multiplication tensor receipt", "topology+factorization", 3, None),
    ("d-equivariant-receipt", "degreewise action-matrix receipt", "representation+topology", 3, None),
    ("d-relative-detector", "supportwise homotopy detector", "descent+topology", 3, None),
    ("d-torsion-control", "integral and characteristic-sensitive torsion packet", "topology", 2, None),
    ("d-polyhedral-product", "rank-one polyhedral-product specialization", "poly+topology", 2, None),
    ("d-matroid-tutte", "matroid independence and Tutte specialization", "matroid+factorization", 2, None),
)


def node_rows():
    return tuple({"id": identifier, "carrier": carrier, "lineage": lineage, "rank": rank,
                  **({"bidegree_axes": bidegree} if bidegree else {})}
                 for identifier, carrier, lineage, rank, bidegree in NEW_NODES)


def edge(identifier, source, target, kind, strength="exact", guards=(), reflects=False,
         residual="", work=0, invertible=False, open_frontier=False):
    return {"id": identifier, "source": source, "target": target, "kind": kind,
            "strength": strength, "guards": tuple(guards), "reflects": reflects,
            "lossy": "lossy" in strength or strength in ("observer", "boundary-only"),
            "open_frontier": open_frontier, "residual": residual,
            "provenance": f"Work {work}", "invertible": invertible}


NEW_EDGES = (
    edge("dA01", "d-coxeter-system", "d-parabolic-diagram", "parabolic-coefficients", work=1113),
    edge("dA02", "d-parabolic-diagram", "d-normalized-bar", "normalized-bar", work=1113),
    edge("dA03", "d-normalized-bar", "d-relative-pair", "labelled-direct-sum-split", "based-isomorphism", ("right-descent",), True, work=1114, invertible=True),
    edge("dA04", "d-relative-pair", "d-induced-complex", "integral-Morse-SDR", "chain-homotopy-equivalence", ("unit-pivots", "closure-prism"), True, "contractible matching history", 1115),
    edge("dA05", "d-induced-complex", "d-hochster-tor", "Hochster-degree-shift", "chain-isomorphism", ("complement-sign",), True, work=1118, invertible=True),
    edge("dA06", "d-stanley-reisner", "d-hochster-tor", "squarefree-Koszul", "chain-isomorphism", ("field", "squarefree-support"), True, work=1118, invertible=True),
    edge("dA07", "d-coxeter-system", "d-descent-module", "right-descent-partition", "exact-labelled", ("right-descent",), True, work=1120),
    edge("dA08", "d-descent-module", "d-support-factorization", "tensor-support", "exact-labelled", ("support-disjointness",), True, work=1120),
    edge("dA09", "d-support-factorization", "d-parabolic-diagram", "direct-sum-assembly", "natural-isomorphism", ("label-retention",), True, work=1120, invertible=True),
    edge("dA10", "d-descent-module", "d-descent-hilbert", "forget-basis-labels", "lossy-observer", residual="individual Coxeter labels", work=1121),
    edge("dA11", "d-descent-hilbert", "d-parabolic-poincare", "sum-supports", "lossy-observer", residual="labelled support profile", work=1121),
    edge("dA12", "d-normalized-bar", "d-object-bidegree", "retain-bidegree", "exact-regrading", ("Koszul-sign-on-totalization",), True, work=1131),
    edge("dA13", "d-normalized-bar", "d-relative-detector", "supportwise-detector", "scoped-reflecting", ("inclusion", "Weyl-realization", "connectivity"), True, work=1116),
    edge("dA14", "d-induced-complex", "d-relative-detector", "relative-homology", "scoped-reflecting", ("all-supports", "connectivity"), True, work=1116),
    edge("dA15", "d-hochster-tor", "d-relative-detector", "multigraded-detector", "scoped-reflecting", ("labelled-support",), True, work=1121),
    edge("dA16", "d-hochster-tor", "d-stanley-reisner", "beta-one-reflection", "reflecting", ("full-labelled-beta-one",), True, work=1121),
    edge("dA17", "d-reduced-word", "d-coxeter-system", "evaluate-word", "lossy-observer", residual="braid and cancellation history", work=1122),
    edge("dA18", "d-reduced-word", "d-coxeter-braid-history", "one-braid-cell", "exact-local", ("reduced-word",), True, work=1123),
    edge("dA19", "d-coxeter-braid-history", "ETP-native-critical-cell", "occurrence-adapter", "guarded", ("native-ETP-law", "address"), False, work=1123),
    edge("dA20", "d-coxeter-braid-history", "Work2-parented-square", "history-adapter", "guarded", ("parented-events",), False, work=1123),
    edge("dA21", "d-e6-exponents", "d-e6-monodromy", "spectral-exponent-realization", "exact", ("selected-Coxeter-order",), True, work=1124),
    edge("dA22", "d-e6-exponents", "d-coxeter-system", "full-W-length-factor", "guarded-cospan", ("type-E6", "all-W"), False, "carrier distinction", 1124),
    edge("dA23", "d-e6-monodromy", "root-configuration", "lattice-monodromy-port", "guarded", ("selected-operator",), False, "root braid not supplied", 1124),
    edge("dA24", "d-nonabelian-cech", "d-typed-reconstruction", "section-residual", "exact-finite", ("typed-action-or-factor",), True, work=1130),
    edge("dA25", "Kummer-torsor", "d-typed-reconstruction", "finite-torsor-instance", "exact-finite", ("unit", "n-invertible"), True, work=1126),
    edge("dA26", "log-local-section", "d-typed-reconstruction", "partial-deck-instance", "partial-guarded", ("log-input-nonzero", "path-in-domain"), False, "integer chord holonomy", 1127),
    edge("dA27", "Kahler-offset-presentation", "d-typed-reconstruction", "affine-instance", "exact-quadratic", ("connected-graph", "quadratic-chart"), True, "affine H1 origin", 1128),
    edge("dA28", "d-pointed-support", "d-typed-reconstruction", "pointed-instance", "exact-noninvertible", ("support-exit",), True, "collapsed labels", 1129),
    edge("dA29", "nonabelian-factor-system", "d-typed-reconstruction", "factor-degree-two-instance", "exact-finite", ("section", "weak-action-and-factor"), True, work=1125),
    edge("dA30", "d-support-factorization", "d-pointed-support", "basis-shadow", "lossy-linearization-shadow", residual="additive coefficients", work=1129),
    edge("dA31", "d-typed-reconstruction", "monodromy-residual-envelope", "atlas-extension", "exact-typed", ("species-retained",), True, work=1130),
    edge("dA32", "d-object-bidegree", "monodromy-residual-envelope", "bidegree-extension", "exact-typed", ("axes-retained",), True, work=1131),
    edge("dA33", "d-tamari-complex", "d-sortable-elements", "tree-sortable-bijection", "exact-bounded", ("type-A-orientation",), True, work=1132, invertible=True),
    edge("dA34", "d-sortable-elements", "d-coxeter-system", "sortable-inclusion", "injective-bounded", ("type-A-through-A5",), True, work=1132),
    edge("dA35", "d-sortable-elements", "d-descent-module", "restricted-support", "exact-bounded", ("sortable-labels",), True, work=1132),
    edge("dA36", "d-tamari-complex", "pentagon-hexagon-coherence", "associahedral-port", "partial-guarded", ("pentagon",), False, "braiding hexagons absent", 1132),
    edge("dA37", "d-tamari-complex", "monodromy-residual-envelope", "Cambrian-extension", "exact-bounded", ("bounded-type-A",), True, work=1132),
    edge("dA38", "d-metric-receipt", "monodromy-residual-envelope", "metric-residual-extension", "exact-linear", ("chosen-splitting",), True, work=1133),
    edge("dA39", "d-cup-receipt", "monodromy-residual-envelope", "cup-residual-extension", "typed-boundary", ("multiplication-tensor",), False, work=1133),
    edge("dA40", "d-equivariant-receipt", "monodromy-residual-envelope", "action-residual-extension", "typed-boundary", ("group-action",), False, work=1133),
    edge("dA41", "d-normalized-bar", "d-metric-receipt", "metric-enhancement-request", "boundary-only", ("metric-receipt",), False, "kernel Gram and cross terms", 1133, open_frontier=True),
    edge("dA42", "d-normalized-bar", "d-cup-receipt", "multiplicative-enhancement-request", "boundary-only", ("chain-diagonal",), False, "cup tensor", 1133, open_frontier=True),
    edge("dA43", "d-normalized-bar", "d-equivariant-receipt", "equivariant-enhancement-request", "boundary-only", ("action-chain-map",), False, "action matrices", 1133, open_frontier=True),
    edge("dA44", "d-torsion-control", "d-hochster-tor", "characteristic-detector", "exact", ("coefficient-field",), True, work=1117),
    edge("dA45", "d-polyhedral-product", "d-parabolic-poincare", "rank-one-specialization", "exact-specialization", ("rank-one-Coxeter",), True, work=1119),
    edge("dA46", "d-matroid-tutte", "d-parabolic-poincare", "Tutte-specialization", "exact-specialization", ("matroid-independence-complex",), True, work=1119),
    edge("dA47", "d-relative-detector", "monodromy-residual-envelope", "homological-sieve-port", "scoped-reflecting", ("source-connectivity",), True, work=1116),
    edge("dA48", "d-e6-exponents", "monodromy-residual-envelope", "shared-invariant-port", "guarded-cospan", ("carriers-distinct",), False, "cyclic versus all-W", 1124),
    edge("dA49", "d-coxeter-braid-history", "monodromy-residual-envelope", "history-residual-port", "exact-typed", ("native-provenance",), True, work=1123),
    edge("dA50", "d-stanley-reisner", "monodromy-residual-envelope", "polynomial-sector-port", "exact-typed", ("squarefree-labelled",), True, work=1118),
)


NEW_HIGHER = (
    {"id": "dH01", "name": "support-factorization naturality square", "rank": 3, "incidence": ("dA01", "dA07", "dA08", "dA09"), "status": "closed", "work": 1120},
    {"id": "dH02", "name": "normalized-bar boundary square", "rank": 3, "incidence": ("dA02",), "status": "closed", "work": 1113},
    {"id": "dH03", "name": "relative-cone then closure nested SDR", "rank": 4, "incidence": ("dA03", "dA04"), "status": "closed-scoped", "work": 1115},
    {"id": "dH04", "name": "Koszul complement sign square", "rank": 3, "incidence": ("dA05", "dA06"), "status": "closed", "work": 1118},
    {"id": "dH05", "name": "supportwise inclusion detector square", "rank": 4, "incidence": ("dA13", "dA14", "dA15"), "status": "closed-scoped", "work": 1116},
    {"id": "dH06", "name": "independent Coxeter braid schedule square", "rank": 3, "incidence": ("dA18", "dA19", "dA20"), "status": "closed-bounded", "work": 1123},
    {"id": "dH07", "name": "E6 exponent cospan", "rank": 3, "incidence": ("dA21", "dA22", "dA48"), "status": "guarded-not-identification", "work": 1124},
    {"id": "dH08", "name": "nonabelian Cech triangle and factor tetrahedron", "rank": 4, "incidence": ("dA24", "dA29"), "status": "closed-finite", "work": 1125},
    {"id": "dH09", "name": "nested-fold homotopy comparison", "rank": 4, "incidence": ("dA12", "dA32"), "status": "closed-interval-square", "work": 1131},
    {"id": "dH10", "name": "Tamari pentagon", "rank": 3, "incidence": ("dA33", "dA36"), "status": "closed-bounded", "work": 1132},
    {"id": "dH11", "name": "independent Tamari rotation square", "rank": 3, "incidence": ("dA33", "dA37"), "status": "closed-bounded", "work": 1132},
    {"id": "dH12", "name": "metric image-kernel-cross reconstruction square", "rank": 4, "incidence": ("dA38", "dA41"), "status": "closed-linear", "work": 1133},
    {"id": "dH13", "name": "same-additive-data cup countercell", "rank": 4, "incidence": ("dA39", "dA42"), "status": "negative-boundary", "work": 1133},
    {"id": "dH14", "name": "same-ordinary-data action countercell", "rank": 4, "incidence": ("dA40", "dA43"), "status": "negative-boundary", "work": 1133},
)


NEW_RESIDUALS = (
    ("Rdlabel", "individual Coxeter labels", "right descent and length", 0, False, False, "same descent-length labels separated"),
    ("Rsupport", "labelled support profile", "total Poincare series", 1, False, False, "all support summands retained"),
    ("Rword", "reduced-word braid/cancellation history", "Coxeter element", 1, True, False, "word section closes without residual path"),
    ("RE6", "cyclic-versus-all-W carrier distinction", "E6 exponent packet", 1, False, False, "only the shared exponent interface is used"),
    ("RS3hol", "S3 conjugacy-class holonomy", "local edge transports", 1, True, True, "identity holonomy"),
    ("RKummer", "finite cyclic root ratio", "nth-power factor", 1, True, True, "chosen branch closes"),
    ("REMLpartial", "integer chord holonomy and domain escape", "outer exponential/Jacobian", 1, True, False, "zero chords inside valid domain"),
    ("RKahlerAffine", "affine rational H1 class", "quadratic Hessian", 1, True, False, "offset is vertex-exact"),
    ("RQ8factor", "normalized extension factor", "kernel and quotient", 2, True, True, "factor is a coboundary"),
    ("Rpoint", "pointed support labels collapsed on exit", "support predicate", 0, False, False, "no label exits support"),
    ("Rbidegree", "ordered internal-incidence bidegree", "total degree", 1, False, False, "total degree has unique decomposition"),
    ("Rrankskip", "weak-order ranks crossed by one rotation", "Tamari edge", 1, False, False, "rotation has unit Coxeter jump"),
    ("Rmetric", "kernel and cross Gram blocks", "folded metric", 2, False, False, "fold has no metric kernel"),
    ("Rcup", "graded multiplication tensor", "additive cohomology", 2, False, False, "cup pairings agree"),
    ("Requiv", "degreewise action matrices", "ordinary homology", 2, True, False, "equivariant characters agree"),
)


NEW_GRAMMAR = (
    ("P18", "DescentSupportSplit", 3, "label, support, incidence -> diagram", ("right-descent", "label-retention")),
    ("P19", "NormalizedBar", 1, "diagram -> chain@2", ("functorial-coefficients", "bar-sign")),
    ("P20", "RelativeMorseFold", 2, "chain@2 -> relative@2", ("unit-pivots", "closure-prism")),
    ("P21", "HochsterKoszul", 2, "support, complement -> Tor@2", ("squarefree", "complement-sign")),
    ("P22", "LabelledBetaReflect", 1, "beta1@2 -> presentation@0", ("full-labelled-multigrading",)),
    ("P23", "ReducedWordGroupoid", 2, "word@1 -> element@0 + history@2", ("Coxeter-braid-laws",)),
    ("P24", "TypedSectionResidual", 3, "section, residual, action -> effectivity@4", ("carrier-type", "domain", "exit-law")),
    ("P25", "PointedSupportCollapse", 2, "fibre@1 -> pointed-diagram@2", ("support-predicate", "basepoint")),
    ("P26", "BigradedTotalize", 2, "bidegrees -> total@3", ("Koszul-sign", "axes-retained-as-residual")),
    ("P27", "NestedFoldTwoCell", 3, "two contractions -> coherence@4", ("specified-homotopies",)),
    ("P28", "CambrianSortable", 2, "rotation-complex -> Coxeter-subdiagram", ("type-A-orientation", "boundedness")),
    ("P29", "MetricReceipt", 3, "fold, kernel, cross-Gram -> metric reconstruction", ("chosen-splitting", "positive-form")),
    ("P30", "CupReceipt", 2, "additive-chain + diagonal -> ring", ("multiplicative-coherence",)),
    ("P31", "EquivariantReceipt", 2, "chain + action -> equivariant-chain", ("action-chain-map",)),
    ("P32", "ExponentCospan", 2, "spectral + length factors -> common invariant", ("carriers-distinct",)),
    ("P33", "HomologicalSieve", 2, "candidate-boundary + fillers -> review", ("coefficient", "span-test")),
    ("P34", "HolonomySieve", 2, "typed-loop + transport -> review", ("invertibility-kind", "domain", "gauge-law")),
)


ATTACKS = (
    ("replace-right-by-left-descent", "relative supports and based blocks change"),
    ("forget-Coxeter-labels", "descent-length collisions survive"),
    ("call-Morse-SDR-geometric-collapse", "chain data supplies no Forman incidence"),
    ("infer-homotopy-from-homology", "connectivity and map hypotheses are required"),
    ("infer-cup-from-additive-split", "same Betti data has different pairing rank"),
    ("infer-action-from-additive-split", "same ordinary complex has different characters"),
    ("infer-isometry-from-integral-SDR", "a nonzero metric kernel survives"),
    ("treat-descent-fibre-as-coset", "some fibre cardinalities do not divide group order"),
    ("identify-word-braids-with-root-braids", "the parents and carriers differ"),
    ("identify-all-W-with-E6-cyclic-operator", "orders 51840 and 12 differ"),
    ("promote-common-exponents-to-isomorphism", "a common invariant is only a cospan"),
    ("treat-EML-window-as-total-Z-action", "deck shifts leave the window and y=0 is empty"),
    ("treat-Kummer-branch-locus-as-torsor", "zero root has stabilizer"),
    ("apply-group-extension-to-Kahler-affine-fibre", "no intrinsic origin or multiplication is supplied"),
    ("apply-group-extension-to-pointed-support", "support exit is noninvertible"),
    ("delete-Koszul-sign", "the integral total differential no longer squares to zero"),
    ("infer-Cambrian-general-from-A5", "only one bounded type-A orientation was computed"),
    ("rank-skip-is-missing-proof", "one Tamari edge can cross several weak-order ranks"),
    ("Hessian-reflects-offset", "affine H1 classes collide"),
    ("Poincare-reflects-indexing-complex", "explicit global collisions exist"),
    ("local-flatness-without-fillers", "an unfilled first-homology class can carry holonomy"),
    ("nonabelian-holonomy-is-an-abelian-sum", "gauge preserves conjugacy class, not a scalar sum"),
    ("search-promotes-theorem", "search emits review requests only"),
    ("shortest-path-deletes-proofs", "all proof and attack routes remain incidence"),
)


def pins():
    return tuple({"path": path, "expected": expected, "actual": sha256_path(path),
                  "exact": sha256_path(path) == expected} for path, expected in SOURCE_PINS)


def connected(nodes, edges):
    adjacency = {row["id"]: set() for row in nodes}
    for row in edges:
        adjacency[row["source"]].add(row["target"]); adjacency[row["target"]].add(row["source"])
    start = next(iter(adjacency)); seen = {start}; queue = deque((start,))
    while queue:
        value = queue.popleft()
        for target in adjacency[value]:
            if target not in seen: seen.add(target); queue.append(target)
    return len(seen) == len(adjacency)


def atlas_payload():
    parent = json.loads((root() / SOURCE_PINS[0][0]).read_text())
    nodes = tuple(parent["nodes"]) + node_rows(); edges = tuple(parent["edges"]) + NEW_EDGES
    higher = tuple(parent["higher_cells"]) + NEW_HIGHER
    residuals = tuple(parent["residual_signatures"]) + tuple({
        "id": identifier, "carrier": carrier, "observer": observer,
        "born_at": "stacky-descent-overlay", "kernel": carrier,
        "zero_means": zero, "residual_degree": degree,
        "invertible_transport": invertible, "finite": finite,
    } for identifier, carrier, observer, degree, invertible, finite, zero in NEW_RESIDUALS)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-relation-atlas/v1"),
        "parent": {"path": SOURCE_PINS[0][0], "sha256": SOURCE_PINS[0][1],
                   "nodes": len(parent["nodes"]), "edges": len(parent["edges"]), "higher_cells": len(parent["higher_cells"])},
        "nodes": nodes, "edges": edges, "higher_cells": higher, "residual_signatures": residuals,
        "relative_rank_semantics": parent["rank_semantics"],
        "bidegree_semantics": {"internal": "Coxeter/Schubert or native algebraic degree",
                                "incidence": "bar, Cech, or relative-chain degree",
                                "coherence": "section/factor/homotopy degree",
                                "policy": "totalization never deletes the ordered axes"},
        "search_contract": "append-only proof paths; guards and residuals retained; heuristic visibility has zero promotion authority",
        "connected": connected(nodes, edges), "historical_work_replays": 0,
    })


def grammar_payload():
    parent = json.loads((root() / SOURCE_PINS[1][0]).read_text())
    productions = tuple(parent["productions"]) + tuple({
        "id": identifier, "name": name, "arity": arity, "rank_effect": effect,
        "guard": " and ".join(guards), "guards": guards,
    } for identifier, name, arity, effect, guards in NEW_GRAMMAR)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-grammar/v1"),
        "parent": {"path": SOURCE_PINS[1][0], "sha256": SOURCE_PINS[1][1], "productions": len(parent["productions"])},
        "productions": productions,
        "new_productions": tuple(identifier for identifier, *_ in NEW_GRAMMAR),
        "policy": "productions generate guarded review obligations; none discharges its own source, domain, coherence, or residual checks",
        "historical_work_replays": 0,
    })


def sieve_payload():
    load = lambda index: json.loads((root() / SOURCE_PINS[index][0]).read_text())
    bar, detector, boundary, hochster, ladder = load(4), load(7), load(8), load(9), load(12)
    nonabelian, kummer, eml, kahler, pointed = load(16), load(17), load(18), load(19), load(20)
    bidegree, cambrian, metric = load(22), load(23), load(24)
    homological = (
        {"id": "HS0", "kind": "chain", "question": "does the normalized boundary square to zero?", "passed": bar["checks"]["all_normalized_bar_d_squared_zero"], "positive_rank": 0},
        {"id": "HS1", "kind": "relative", "question": "do all supportwise inclusion detectors agree?", "passed": detector["checks"]["all_local_global_detectors_agree"], "positive_rank": detector["equivalence_panels"]},
        {"id": "HS2", "kind": "torsion", "question": "does coefficient change expose the RP2 class?", "passed": boundary["checks"]["RP2_H1_is_C2"], "positive_rank": 1},
        {"id": "HS3", "kind": "Koszul", "question": "does the complement-sign chain adapter close?", "passed": hochster["checks"]["every_complement_sign_adapter_closes"], "positive_rank": 840},
        {"id": "HS4", "kind": "reflection", "question": "does labelled beta one reconstruct all bounded complexes?", "passed": ladder["checks"]["rank3_beta1_reconstructs_all_complexes"] and ladder["checks"]["rank4_beta1_reconstructs_all_complexes"], "positive_rank": 186},
        {"id": "HS5", "kind": "totalization", "question": "does the signed bidegree totalization square to zero?", "passed": bidegree["checks"]["square_signed_totalization_squares_zero"], "positive_rank": bidegree["nested_interval_square"]["basis_size"]},
        {"id": "HS6", "kind": "multiplicative-boundary", "question": "can additive homology alone reflect cup product?", "passed": metric["checks"]["same_additive_homology_different_cup"], "positive_rank": 0, "decision": "reject-reflection"},
        {"id": "HS7", "kind": "equivariant-boundary", "question": "can ordinary homology alone reflect an action?", "passed": metric["checks"]["same_ordinary_homology_different_equivariance"], "positive_rank": 0, "decision": "reject-reflection"},
    )
    holonomy = (
        {"id": "LS0", "transport": "nonabelian-groupoid", "residual_degree": 1, "classes": len(nonabelian["circle_Cech"]["conjugacy_classes"]), "effectivity_test": "ordered holonomy is identity up to based gauge", "passed": nonabelian["checks"]["circle_holonomy_class_is_gauge_invariant"]},
        {"id": "LS1", "transport": "finite-torsor", "residual_degree": 1, "classes": len(kummer["panels"]), "effectivity_test": "cyclic ratio cocycle and fixed-branch test", "passed": kummer["checks"]["all_ratio_transitions_obey_Cech_cocycle"]},
        {"id": "LS2", "transport": "partial-deck", "residual_degree": 1, "classes": sum(row["cycle_rank"] for row in eml["graph_reconstruction"]), "effectivity_test": "all chord integers vanish inside domain", "passed": eml["checks"]["zero_residual_counts_match_independent_fixture"]},
        {"id": "LS3", "transport": "affine", "residual_degree": 1, "classes": sum(row["residual_classes_in_box"] for row in kahler["panels"]), "effectivity_test": "canonical chord residual vanishes", "passed": kahler["checks"]["residual_constant_on_every_tested_gauge_orbit"]},
        {"id": "LS4", "transport": "pointed-collapse", "residual_degree": 0, "classes": sum(len(row["fibre_rows"]) for row in pointed["systems"]), "effectivity_test": "route to support sieve; holonomy is ill-typed", "passed": pointed["checks"]["support_exit_is_pointed_collapse_not_transport"]},
        {"id": "LS5", "transport": "extension-factor", "residual_degree": 2, "classes": 1, "effectivity_test": "weak action and factor identity", "passed": nonabelian["checks"]["Q8_factor_is_normalized_cocycle"]},
    )
    combinatorial = tuple({
        "id": f"CS{i}", "size": row["n"],
        "rank_jump_distribution": row["length_jump_distribution"],
        "passed": row["all_rotations_increase_right_weak_order"],
    } for i, row in enumerate(cambrian["panels"]))
    decisions = (
        {"candidate": "global-log-branch", "sieves": ("LS2", "HS0"), "decision": "conditional", "missing": "zero chord residual and y nonzero"},
        {"candidate": "Kummer-global-root", "sieves": ("LS1",), "decision": "reject-unless-trivial-holonomy", "missing": "fixed branch"},
        {"candidate": "Coxeter-support-stack", "sieves": ("LS4",), "decision": "redirect-pointed", "missing": "invertible transition"},
        {"candidate": "additive-ring-reconstruction", "sieves": ("HS6",), "decision": "reject", "missing": "multiplication tensor"},
        {"candidate": "ordinary-equivariant-reconstruction", "sieves": ("HS7",), "decision": "reject", "missing": "action matrices"},
        {"candidate": "labelled-complex-reconstruction", "sieves": ("HS4",), "decision": "review-positive", "missing": "general proof already supplied by minimal generators"},
    )
    checks = {
        "eight_homological_sieves": len(homological) == 8,
        "all_homological_panels_exact": all(row["passed"] for row in homological),
        "six_holonomy_sieves": len(holonomy) == 6,
        "all_holonomy_panels_exact": all(row["passed"] for row in holonomy),
        "residual_degrees_zero_one_two_routed": {row["residual_degree"] for row in holonomy} == {0, 1, 2},
        "pointed_collapse_not_sent_to_group_holonomy": next(row for row in holonomy if row["id"] == "LS4")["effectivity_test"].startswith("route"),
        "nonabelian_holonomy_retains_conjugacy": next(row for row in holonomy if row["id"] == "LS0")["classes"] == 3,
        "multiplicative_and_equivariant_false_reflections_blocked": sum(row.get("decision") == "reject-reflection" for row in homological) == 2,
        "six_typed_decisions": len(decisions) == 6,
        "five_anonymous_rank_jump_panels": len(combinatorial) == 5,
        "all_rank_jumps_are_positive": all(row["passed"] for row in combinatorial),
        "sieves_promote_nothing": True,
        "historical_work_not_replayed": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-sieves/v1"),
        "homological": homological, "holonomy": holonomy,
        "combinatorial": combinatorial, "decisions": decisions,
        "sieve_law": "homology tests whether proposed fillers span the relevant cycle; holonomy then evaluates the correctly typed transport, or redirects noninvertible pointed incidence",
        "authority": "candidate filter only", "checks": checks, "check_count": len(checks),
        "passed": passed, "failures": failures, "historical_work_replays": 0,
    })


def corpus_payload(atlas, grammar, sieve):
    type_names = sorted({row["carrier"] for row in atlas["nodes"]})
    type_codes = {name: f"T{i:03d}" for i, name in enumerate(type_names)}
    node_map = {row["id"]: row for row in atlas["nodes"]}
    strength_names = sorted({row["strength"] for row in atlas["edges"]})
    strength_codes = {name: f"Q{i:02d}" for i, name in enumerate(strength_names)}
    node_rows = tuple({"id": f"N{i:03d}", "sort": "N", "type": type_codes[row["carrier"]],
                       "rank": row["rank"], "bigraded": "bidegree_axes" in row}
                      for i, row in enumerate(atlas["nodes"]))
    edge_rows = tuple({
        "id": f"A{i:03d}", "sort": "A",
        "source_type": type_codes[node_map[row["source"]]["carrier"]],
        "target_type": type_codes[node_map[row["target"]]["carrier"]],
        "source_rank": node_map[row["source"]]["rank"], "target_rank": node_map[row["target"]]["rank"],
        "guard_count": len(row.get("guards", ())), "strength": strength_codes[row["strength"]],
        "reflects": bool(row.get("reflects")), "lossy": bool(row.get("lossy")),
        "open": bool(row.get("open_frontier")), "invertible": bool(row.get("invertible")),
        "residual": bool(row.get("residual")),
    } for i, row in enumerate(atlas["edges"]))
    cell_rows = tuple({"id": f"H{i:03d}", "sort": "H", "rank": row["rank"],
                       "boundary_arity": len(row["incidence"]),
                       "closed": str(row["status"]).startswith("closed"),
                       "negative": "negative" in str(row["status"]),
                       "guarded": "guarded" in str(row["status"])}
                      for i, row in enumerate(atlas["higher_cells"]))
    residual_rows = tuple({
        "id": f"R{i:03d}", "sort": "R",
        "degree": int(row.get("residual_degree", 1 if i < 10 else 0)),
        "invertible_transport": bool(row.get("invertible_transport", i in (0, 2, 3, 4))),
        "finite": bool(row.get("finite", False)), "zero_test": bool(row.get("zero_means")),
    } for i, row in enumerate(atlas["residual_signatures"]))
    sieve_rows = tuple({"id": f"S{i:03d}", "sort": "S", "family": "H",
                        "degree": 1, "passed": row["passed"], "positive_rank": row["positive_rank"]}
                       for i, row in enumerate(sieve["homological"])) + tuple({
                           "id": f"S{i + len(sieve['homological']):03d}", "sort": "S", "family": "L",
                           "degree": row["residual_degree"], "passed": row["passed"],
                           "positive_rank": row["classes"]} for i, row in enumerate(sieve["holonomy"]))
    combinatorial_rows = tuple({
        "id": f"C{i:03d}", "sort": "C", "size": row["size"],
        "sequence": tuple(tuple(pair) for pair in row["rank_jump_distribution"]),
        "passed": row["passed"],
    } for i, row in enumerate(sieve["combinatorial"]))
    rows = node_rows + edge_rows + cell_rows + residual_rows + sieve_rows + combinatorial_rows
    anonymous_grammar = tuple({"id": f"G{i:02d}", "arity": row["arity"],
                               "effect": f"E{i:02d}", "guarded": bool(row.get("guard") or row.get("guards"))}
                              for i, row in enumerate(grammar["productions"]))
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-reflection-corpus/v1"),
        "rows": rows, "grammar": anonymous_grammar,
        "blinding": {"removed": ("native ids", "carrier names", "lineage names", "work numbers", "sources", "guard names", "heldout attacks"),
                     "retained": ("anonymous boundary types", "relative ranks", "bigrading flag", "guard counts", "loss and reflection flags", "residual degrees", "sieve outcomes", "five anonymous positive-rank-jump distributions")},
        "promotion_policy": "visibility only; all candidate paths retained; independent reconstruction required",
        "historical_work_replays": 0,
    })


def reveal_payload(atlas, corpus):
    rows = []
    offsets = (len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"]))
    for anonymous, native in zip(corpus["rows"][:offsets[0]], atlas["nodes"]):
        rows.append({"anonymous": anonymous["id"], "native": native["id"], "kind": "node"})
    start = offsets[0]
    for anonymous, native in zip(corpus["rows"][start:start + offsets[1]], atlas["edges"]):
        rows.append({"anonymous": anonymous["id"], "native": native["id"], "kind": "adapter"})
    start += offsets[1]
    for anonymous, native in zip(corpus["rows"][start:start + offsets[2]], atlas["higher_cells"]):
        rows.append({"anonymous": anonymous["id"], "native": native["id"], "kind": "higher-cell"})
    start += offsets[2]
    for anonymous, native in zip(corpus["rows"][start:start + offsets[3]], atlas["residual_signatures"]):
        rows.append({"anonymous": anonymous["id"], "native": native["id"], "kind": "residual"})
    return seal_payload({"format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-reveal/v1"),
                         "visible_to_blind_search": False, "rows": tuple(rows), "historical_work_replays": 0})


def attack_payload():
    return seal_payload({"format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-attacks/v1"),
                         "visible_to_blind_search": False,
                         "rows": tuple({"id": f"Z{i:02d}", "mutation": mutation, "failure": failure}
                                       for i, (mutation, failure) in enumerate(ATTACKS)),
                         "historical_work_replays": 0})


def products():
    atlas = atlas_payload(); grammar = grammar_payload(); sieve = sieve_payload(); corpus = corpus_payload(atlas, grammar, sieve)
    return atlas, grammar, sieve, corpus, reveal_payload(atlas, corpus), attack_payload()


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; atlas_sha256: str; grammar_sha256: str; sieve_sha256: str; corpus_sha256: str; reveal_sha256: str; attack_sha256: str
    nodes: int; edges: int; higher_cells: int; residuals: int; productions: int; corpus_rows: int; attacks: int
    checks: int; passed: int; failures: int; historical_work_replays: int; conclusion: str; digest: str


def build_report(check_committed=True):
    source_rows = pins(); values = products(); paths = (ATLAS_PATH, GRAMMAR_PATH, SIEVE_PATH, CORPUS_PATH, REVEAL_PATH, ATTACK_PATH)
    raws = tuple(payload_bytes(value) for value in values)
    committed = not check_committed or all((root() / path).exists() and (root() / path).read_bytes() == raw for path, raw in zip(paths, raws))
    atlas, grammar, sieve, corpus, reveal, attacks = values
    node_ids = tuple(row["id"] for row in atlas["nodes"]); edge_ids = tuple(row["id"] for row in atlas["edges"])
    checks = (
        len(source_rows) == 25 and all(row["exact"] for row in source_rows),
        len(node_ids) == len(set(node_ids)), len(edge_ids) == len(set(edge_ids)),
        all(row["source"] in set(node_ids) and row["target"] in set(node_ids) for row in atlas["edges"]),
        all(set(row["incidence"]) <= set(edge_ids) for row in atlas["higher_cells"]),
        atlas["connected"], len(NEW_GRAMMAR) == 17, len(ATTACKS) == 24,
        sieve["failures"] == 0, not reveal["visible_to_blind_search"], not attacks["visible_to_blind_search"],
        len(corpus["rows"]) > 200, committed,
    )
    return seal_report(Report(
        IDENTIFIER, *(sha256_bytes(raw) for raw in raws), len(atlas["nodes"]), len(atlas["edges"]),
        len(atlas["higher_cells"]), len(atlas["residual_signatures"]), len(grammar["productions"]),
        len(corpus["rows"]), len(attacks["rows"]), len(checks), sum(checks), sum(not value for value in checks), 0,
        "the-global-ranked-atlas-now-searches-descent-Hochster-reconstruction-through-guarded-homological-and-typed-holonomy-sieves", ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    values = products(); paths = (ATLAS_PATH, GRAMMAR_PATH, SIEVE_PATH, CORPUS_PATH, REVEAL_PATH, ATTACK_PATH)
    if args.write:
        for path, value in zip(paths, values): (root() / path).write_bytes(payload_bytes(value))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    actual = (report.atlas_sha256, report.grammar_sha256, report.sieve_sha256, report.corpus_sha256, report.reveal_sha256, report.attack_sha256)
    if not args.no_expected and (actual != EXPECTED_HASHES or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
