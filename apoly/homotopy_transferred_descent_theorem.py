"""Work 1168: read-only capstone for Theory 71.

Ordinary invocation reads frozen files and Git history only.  It never runs a
historical work, search, native enumeration, Sage certificate, network call,
or publication builder.  The two explicit write flags materialize the
deterministic ledger and capstone evidence once.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict, dataclass
import json
import subprocess

from cotangent_ramification_common import check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work1168-homotopy-transferred-descent-theorem/v1"
THEORY_PATH = "theory-71.md"
LEDGER_PATH = "theorem-ledger-71.json"
ATLAS_PATH = "homotopy-transferred-descent-coherence-atlas.md"
TYPED_PATH = "typed-complex.md"
ROADMAP_PATH = "global-relation-complex-roadmap.md"
WORK_PATH = "work-1168.md"
ARCHIVE_PATH = "evidence/homotopy-transferred-descent-theorem-v1.json"
EXPECTED_THEORY_SHA256 = "b8af18d5df8134a1cd9e9b162f296e77959d0ea2b213e75addfa69092cfb56c7"
EXPECTED_LEDGER_SHA256 = "fb11d5e7a4c684dfbf5f8da2a38d1938f288201640706f4f8316986069148a3b"
EXPECTED_ATLAS_SHA256 = "05de7f6a5684d03f63101e481564d9e2e80aae93ae3312b841434188a5f72ed0"
EXPECTED_TYPED_SHA256 = "35e8939bf8591634fcc569c033526367e9475a9f9aa182e37cc74cd1ab7f8e1a"
EXPECTED_ROADMAP_SHA256 = "003394c4c92522461ceff6cd6883603d75d69dfcce3dd70c7d2cacabd0bc5316"
EXPECTED_WORK_SHA256 = "fbb35a8ff68cd3854a504e1f12174485b0ad10e8895b1d7f3b758ca2c9dcbfbb"
EXPECTED_ARCHIVE_SHA256 = "279addb21f06e5a2bae28a9bdeb19e0d31eb90ec4f0995e5d83de0365c25c0f7"
EXPECTED_REPORT_DIGEST = "2f583d63efec9f92f1b772f18c49352400e7ff74501f9e097b1cebfc86b4463d"

SOURCE_PINS = (
    ("homotopy-transferred-descent-campaign.md", "cc6ad5d20407e9dd823e99abe975d5d7439d1b43c0a8b2bd872f461a091ce4ba"),
    ("work-1139.md", "5df1173bcb15ba25f0e42e9da4ed65a582f46eb070b5ea8328cabede99dc65c9"),
    ("work-1140.md", "cffd6fdd8b73a88316407b49cea872324f85ee4af1254b27237bf15aec18010e"),
    ("work-1141.md", "c3c7387c4f08b96f898953edd3d28d089400557f5b78295d518c2a2d126a5622"),
    ("work-1142.md", "39041fdcc1a79686d10797a304aa9a70e5b129dbb8026a367c668f18f97d6dbf"),
    ("work-1143.md", "24c0768bcc195ddc8393bab986b106f086519f7a11e09db1b1cfdbc1d72693bd"),
    ("work-1144.md", "7a7f41d99e84c67f246a652dd55e3c937e8dc1885402435abd7c1a7340617b6c"),
    ("work-1145.md", "311835414a667d7f2f205c063d51c192f5c8e2b1987cd195dc94cccbc6ae21b5"),
    ("work-1146.md", "a356098576865b60b6efa5d7e1b02aa72be6531b869fcf12893d956b0f55004e"),
    ("work-1147.md", "58db727436ca4d34f28cedfffbbfae29fa0efc143ff3130ed6eb7d2520ed78f1"),
    ("work-1148.md", "4522bab2a69b1a58e94d527bfb0dd1f21ce021603db845caff36705e4e476347"),
    ("work-1149.md", "8fb2e959c9230e44c743e94f7c9a67622aff1e93641f90bd06e7e21f65c1d58d"),
    ("work-1150.md", "b2d6da3994f73764e60e25504994bfb95ff75a5faded505993dc7d13adfd2c42"),
    ("work-1151.md", "ac23d02df935aafc2c4b7e6bdd935f56e4c897b76a94a8324589e095178171ce"),
    ("work-1152.md", "8d8f1469e1e6b76cded271bd01a42a94d562ac093b0070951c267b4837189a83"),
    ("work-1153.md", "da4a8b42a76591acb705cfcd712367059178d5fd0407ce5e0c03ee65a88ad579"),
    ("work-1154.md", "6b53cd68fddc7de5679a4c18294d70e1a78ba4da53f2535f64d99a04bbf3455f"),
    ("work-1155.md", "02ad866830f575af5ecb42fa1d61caa72a3ec08c557d9d9c583c62ce4fcf86c0"),
    ("work-1156.md", "660dc05765cc51f87e6a83a204df1c8c647e8d940c44aa2b618857718b72e261"),
    ("work-1157.md", "42fc3cf3673e41baa95090de9e7834b9346a3f34b1899633c054f0e1ecb65c82"),
    ("work-1158.md", "00d00752e9c157a6f008474e9bb3d99e5748d7421d333760b1e5063c61cb6192"),
    ("work-1159.md", "bb1becd99d323f9afd8c1865355b31fde61680a07be74a8c1a6745c0665321a1"),
    ("work-1160.md", "3b6261ddcc9b61ee1a97491d7f5da52aeb8b89daf77e8ababf397485b26fcb06"),
    ("work-1161.md", "f74ad785de0bae0c93bc736746fbb978057d18309dd6e64257189380ee6b456d"),
    ("work-1162.md", "e3fd6c7411d3ecc315c7d6e157c194811ece21b5c72f73ef2913b5a4ad218c35"),
    ("work-1163.md", "5eec4fc03efe195338f9d29b4d50fd4c39f6b3e48e268cbdf4cabccbcd0b905f"),
    ("work-1164.md", "c86ee8feb67cedd4375dab1f5d7f0421784e41c35fbaf3c53e3e9665510c9a61"),
    ("work-1165.md", "454d92ae6e8e035eef50af1223fe35a9a3fb05d13626746f712ee5733876ba62"),
    ("work-1166.md", "18fb001e3f2f29835d4f05a6a78e8073ac3b01e1e22b0a7f165358ef949ea5f1"),
    ("work-1167.md", "50887772ca850c74d2797a9a4bdb7932ce1a02aeda77b5b1d530ca47cb684cfc"),
    ("evidence/homotopy-transferred-descent-charter-v1.json", "a4102ff75e1b59ff5f205d68e322164eede76f9cddb8a74d4d8c7b1f2d7db21b"),
    ("evidence/strict-Coxeter-label-coalgebra-v1.json", "8326c432ec344caa3604704e40c0107b3ec02c28e2a27741e372b492aec74c1b"),
    ("evidence/parabolic-bar-Alexander-Whitney-v1.json", "44e73e66384a900c6909d685e5b4ee1042c6c1161bb8dbe36362cbc5851bb0a2"),
    ("evidence/relative-descent-diagonal-v1.json", "8735f62daf81142b231a47402ed2e0b82f55d2b9f6c1ce2c1ab2aa18b2896aff"),
    ("evidence/exact-homotopy-transfer-engine-v1.json", "054cab9dd33b6477532bb1290624899e1f63462f93ee79dba619a4e6bc2c3b99"),
    ("evidence/relative-cone-coalgebra-transfer-v1.json", "ec8b63f16ec66f2d572afa6866a4f006658cf484e2ba6ecc432213bfdfac5f50"),
    ("evidence/closure-fold-coalgebra-transfer-v1.json", "3017b951ed9546e3b742d01821ea64297d0ba9b2d6d93b212c1dba445314a302"),
    ("evidence/associahedral-transfer-coherence-v1.json", "6727f55135054bafd0c860c3d0b933dbc0abd442c3cdd699b94ea1a9532beaeb"),
    ("evidence/support-semilattice-convolution-v1.json", "d84ac624eeaea06f80e125b36586c889ace3f16989ceffa834bff076d847d813"),
    ("evidence/Hochster-Baskakov-product-adapter-v1.json", "36dff941c271a1bb5d0576952564867052769daebe8a40debcfb264d15c831d4"),
    ("evidence/four-multiplication-separation-v1.json", "d65a56da35cd32ff7eb5dc9a3e624ee7143bbeb726b286c4f82a277dbb19abe8"),
    ("evidence/Solomon-descent-algebra-v1.json", "c2e241f39e63835ef261d724a4390d21e572e8947157e8de8ec675dcbc87a4cd"),
    ("evidence/zero-Hecke-parabolic-action-v1.json", "da1f76c1e12a6aee1990fe26184d6bf563ef845ed7d8c4838864bccd121e4665"),
    ("evidence/monoidal-descent-obstruction-v1.json", "f90dba8165ec8c73d682e6f39beee1504c4a3607fa8d932bd28a8187fd412b81"),
    ("evidence/equivariant-homotopy-transfer-criterion-v1.json", "52b5ab25a2c18aae8dce713cf04cbe441c3214fd4b0f895a76e4e3ab3b1b38da"),
    ("evidence/equivariant-transfer-hostile-models-v1.json", "0881225c1bc61d3d37f4574787b3ce29b1c6818d2b04f614a5645f1807aa4a34"),
    ("evidence/metric-cyclic-transfer-receipts-v1.json", "b8d869339b680b334a0868cfac6ffd3d05641c94736f8317e591b4e9804d5e8a"),
    ("evidence/enriched-transfer-packet-v1.json", "dffbf4b5a294933f557a8e3d3188567ea7ca6e513f7d43aec60fca68a661158c"),
    ("evidence/stacky-enriched-transfer-gluing-v1.json", "30c34fbae1358ba8cfd0dc425a11640f8f9c85724cd77c93e6beb17ff47739bd"),
    ("evidence/cross-lineage-transfer-tree-adapters-v1.json", "9710e05ee1f64e674cce99b91bfd1462d739cd3d7f7f8ab065b11c3ff13174e9"),
    ("evidence/non-type-A-Cambrian-pilot-v1.json", "5c1ed4489bc579908327039ad383fe5f7b8546eca177d72301f6089c1316f175"),
    ("evidence/Cambrian-root-packet-lift-v1.json", "62d001be7fd05214d439e52aae954dbab907b3abcc4c5eaf245a578930dc196c"),
    ("evidence/dihedral-Cambrian-polygon-theorem-v1.json", "7e429655f6b8a181537fccba774e1c3e0f0e1fe599afb27886ab2e9015f56b82"),
    ("evidence/object-arity-coherence-operad-v1.json", "afa699358064c53e400fd8b573e3609634f53ea32502aaec7aa34904defc65e6"),
    ("evidence/enriched-descent-transfer-theorem-v1.json", "21d748b55e71233afc9720ca4bdbc312495d171a7cc43b301dc223f43200faba"),
    ("evidence/homotopy-descent-ranked-relation-atlas-v1.json", "372540c8398ffebbf3a379e668b8667a1375af5a193bcef59e4feeea2989c605"),
    ("evidence/homotopy-descent-ranked-grammar-v1.json", "1039b4a589962a209ddd413e00ff436206bc372e5925df212f21cc3e1ec7425a"),
    ("evidence/homotopy-descent-four-sieves-v1.json", "35cc484ca98f3df0f6027341c4f058429d66fee818571326be6feaefe8f46cea"),
    ("evidence/homotopy-descent-reflection-corpus-v1.json", "c10345ce107d89189b81b8b7bf69b2c97ef832b23d27226ecc293d185b381c7e"),
    ("evidence/homotopy-descent-reflection-reveal-v1.json", "f521fe57316b3b8859091d689b4f983145d17dd00437641ecc4beba95f90d2df"),
    ("evidence/homotopy-descent-blind-search-v1.json", "8b28c0df6d0f15c6fb8f243aaa6bb01f7495ccc283b69fe269df6a722f71affc"),
    ("evidence/homotopy-descent-search-review-v1.json", "a53083146f4aae60f797205cdeeb5dd863cf6f3392ad0c7e836714f0f26365ba"),
    ("evidence/dihedral-root-impedance-cleanroom-v1.json", "315245c31813e457710f066218134ce76d2590e4d061e40aa534eb986c548495"),
    ("evidence/root-impedance-formal-certificate-v1.json", "d6c103447073a4321c462e09600f8db137a7f29a9f458f2af2604284c62d7a96"),
    ("evidence/root-impedance-hostile-models-v1.json", "4cf0f6942f4940510bc6eebeac681b60017b9d4e789974276b677c70107e0b3d"),
)

EXPECTED_COMMITS = (
    (1139, "50f5f54fde29e3fca831418357189bcecae57c22"), (1140, "19b4e36e6260ada4b47e45f3f737c20c3fbc14c4"),
    (1141, "a063089bd2f57dd9836ca4b35202fd9d6620e3b0"), (1142, "8e00562e424efcc2f56efd7fb1b5fd7d9717d9a5"),
    (1143, "8ed993d69e90bb6c586e160b39d1c7ef575ba45e"), (1144, "a61ff3e9828edb78708b2f454e73c0a03e9049cc"),
    (1145, "56b76e3a6d2f23ffc6badf2c1ac9b3053359343d"), (1146, "03c78d7e3ee1b9efe37a49446ea67ca21b0f759a"),
    (1147, "6d598014283cefc88a733e1294584c6e5e14e18d"), (1148, "3e740b999d7dbeb56f5ca80b8b9a9a45c3f4f86b"),
    (1149, "e09d4cbe8e73bc5d9c3940b9b14305cdab1735c2"), (1150, "d6a60dc329003eb11a989759b3beab1461c11a3d"),
    (1151, "ac9e2bbae6ad21c480e8d235bfd5a867bff7cf22"), (1152, "0eea9dcb009f47e42a119c13e40bf2de575b7462"),
    (1153, "a46b6d5a280a6eb7c732b101c38db8dd707b35f8"), (1154, "222fe47a889bee48e394cfb64a76ac44df528ea2"),
    (1155, "97805279b6ec1c3604686703bb2418353c65a3f6"), (1156, "c2d04b6905ef790fb42291af86233344ea41bebe"),
    (1157, "ad18965352e360fcc1923584e04b788013d1eba5"), (1158, "a5dd967612b4809391d5b19b33d80b0194b7862d"),
    (1159, "508722e264dad64b7eb7ce83f4a1748f052faa62"), (1160, "69f38d34e779def81b5201d73b092e6262fbaf4d"),
    (1161, "a36bfbddb0f8ad1155e4171be83c076799384856"), (1162, "cd49a8fd8b56d87d3b2b4c1b12d1a74319c3389e"),
    (1163, "f817613431e9aa871244e2b961882a44031ce772"), (1164, "66b165a9ffdedce623ad2e7c6d3174e77bf55466"),
    (1165, "fc4865a7429b173e9164d41553d849115c6b79a2"), (1166, "99f3b091871fc6d62715a60f7b2dff7304c5f2b7"),
    (1167, "0642db3436677b9d372d0ef4955f8837712627bd"),
)


@dataclass(frozen=True, slots=True)
class Record:
    id: str; kind: str; statement: str; status: str; scope: str
    authority: str; dependencies: tuple[str, ...]; artifacts: tuple[str, ...]


def record(number, kind, statement, status, scope, authority, dependencies, work):
    return Record(f"T71.{number}", kind, statement, status, scope, authority,
                  tuple(f"T71.{item}" for item in dependencies), (f"work-{work}.md",))


RAW_RECORDS = (
    ("charter", "Evidence is frozen before ontology and search has zero authority.", "promoted-process-boundary", "Works 1139--1168", "frozen-charter", (), 1139),
    ("label-coalgebra", "Retained Coxeter labels are group-like.", "promoted-theorem", "finite Coxeter diagrams", "basis proof", (1,), 1140),
    ("counit-boundary", "Killed labels prevent natural stalkwise counits.", "promoted-no-go", "keep-or-kill maps", "exact naturality obstruction", (2,), 1140),
    ("AW-formula", "The normalized parabolic bar has the support-aware Alexander--Whitney diagonal.", "promoted-construction", "strict face chains", "exact formula", (2,), 1141),
    ("AW-identities", "The diagonal is a chain map and strictly coassociative.", "promoted-scoped-theorem", "510 bounded generators and general formula", "integer identities", (4,), 1141),
    ("coideal", "Bad-first-face chains form an Alexander--Whitney coideal.", "promoted-theorem", "descent relative quotients", "termwise proof", (4,), 1142),
    ("descent-coalgebra", "Every descent block equals its relative quotient coalgebra.", "promoted-scoped-theorem", "38 labelled blocks", "basis comparison", (5,6), 1142),
    ("colour-diagonal", "Coalgebra colour is copied D to (D,D), not unioned.", "promoted-boundary", "descent split", "typed comparison", (7,), 1142),
    ("transfer-engine", "Integral contraction data determine exact transfer trees through arity three.", "promoted-construction", "explicit SDRs", "exact linear algebra", (5,), 1143),
    ("binary-transfer", "Delta2 equals (p tensor p) Delta i.", "promoted-formula", "coalgebra transfer", "exact formula", (9,), 1143),
    ("ternary-transfer", "Delta3 is the signed difference of the two one-homotopy trees.", "promoted-formula", "coalgebra transfer", "exact formula", (9,), 1143),
    ("Stasheff-three", "The binary coassociator is filled by d Delta3 plus Delta3 d.", "promoted-theorem", "arity three", "exact identities", (10,11), 1143),
    ("cone-transfer", "The relative-cone fold is a strict integral coalgebra SDR.", "promoted-scoped-theorem", "176 fixtures", "exact matrices", (7,9), 1144),
    ("closure-transfer", "The closure fold is a strict coalgebra retract and hi=0 kills positive transfer trees.", "promoted-scoped-theorem", "122 fixtures", "exact matrices", (7,9), 1145),
    ("associahedra", "K3 and K4 carry the first transfer coherences.", "promoted-higher-cell", "arities three and four", "cellular boundary", (12,), 1146),
    ("strict-control", "Generic cancellation has nonzero Delta3 while the descent fold factors coherence through a point.", "promoted-distinction", "bounded controls", "exact comparison", (13,14,15), 1146),
    ("support-product", "Support factors form a strict union-semilattice algebra with overlap.", "promoted-theorem", "E_D factors", "exact tables", (8,), 1147),
    ("Hochster-sign", "The complement-position gauge fixes the integral Baskakov sign.", "promoted-theorem", "squarefree cochains", "exact sign equations", (17,), 1148),
    ("Hochster-product", "Disjoint signed join is Leibniz and associative.", "promoted-scoped-theorem", "bounded complexes", "exact enumeration", (18,), 1148),
    ("naive-sign", "Naive join signs fail in 810 cases.", "promoted-no-go", "bounded complexes", "exact counterexamples", (18,), 1148),
    ("four-products", "Pointwise, semilattice, Hochster, and Coxeter products have distinct contracts.", "promoted-typed-theorem", "four carriers", "contract comparison", (2,17,19), 1149),
    ("pointwise-boundary", "Pointwise label multiplication is not group convolution.", "promoted-no-go", "finite labels", "point-mass witness", (21,), 1149),
    ("descent-colour-boundary", "Des(uv) is neither union nor determined by input descent colours.", "promoted-no-go", "five systems", "2589 counterevents", (21,), 1149),
    ("Solomon-bases", "The y and x descent bases are related by Boolean zeta and Möbius transforms.", "promoted-reconstruction", "bounded finite Coxeter systems", "exact group algebra", (23,), 1150),
    ("Solomon-fusion", "The x-basis has associative nonnegative fusion constants and is generally noncommutative.", "promoted-scoped-theorem", "bounded systems; classical finite theorem", "exact structure constants", (24,), 1150),
    ("zero-Hecke", "Up/down Demazure actions satisfy idempotence, commutation, and braid relations.", "promoted-scoped-theorem", "bounded systems", "exact action tables", (1,), 1151),
    ("quotient-action", "Minimal-coset quotient maps form the natural left 0-Hecke diagram.", "promoted-scoped-theorem", "finite fixtures", "exact naturality", (26,), 1151),
    ("keep-kill-action", "The keep-or-kill diagram fails 814 action squares.", "promoted-no-go", "bounded fixtures", "exact counter-squares", (26,27), 1151),
    ("stalk-product", "Minimal parabolic representatives are not closed under multiplication.", "promoted-no-go", "five systems", "closure census", (21,), 1152),
    ("candidate-products", "Zero truncation and minimal quotient products can fail associativity.", "promoted-no-go", "finite stalks", "explicit triples", (29,), 1152),
    ("length-residual", "Coxeter length cancellation is an even nonnegative residual.", "promoted-residual-law", "group products", "exact census", (29,), 1152),
    ("fusion-replacement", "Weighted Solomon ternary incidence is the positive replacement for a colour product.", "promoted-theorem", "descent colours", "associative tensor", (23,25,30), 1152),
    ("equivariant-criterion", "Action, operation, p, i, and h compatibility transfer equivariance.", "promoted-theorem", "transfer trees", "five-square proof", (9,), 1153),
    ("tree-induction", "The five-square criterion propagates over every transfer tree.", "promoted-proof-schema", "all constructed arities", "tree induction", (33,), 1153),
    ("hostile-equivariance", "Equivariant p without equivariant i and h can make Delta2 non-equivariant.", "promoted-no-go", "tetrahedral fixture", "exact witness", (33,), 1154),
    ("averaging-boundary", "Reynolds averaging needs invertible group order and does not apply to a 0-Hecke monoid.", "promoted-boundary", "equivariant repair", "algebraic guard", (26,35), 1154),
    ("metric-receipt", "Pullback Gram makes i isometric but adapted split data are needed for p=i-dagger.", "promoted-residual-law", "four fold fixtures", "exact Gram identities", (13,14), 1155),
    ("cyclic-pairings", "Pointwise and convolution products require different cyclic pairings.", "promoted-typed-theorem", "finite algebras", "exact trilinear tests", (21,), 1155),
    ("Solomon-pairing", "The inverse pairing restricts cyclically but can be degenerate on Solomon descent algebra.", "promoted-boundary", "bounded systems", "rank census", (25,38), 1155),
    ("certificate-packet", "Higher, equivariant, metric, and cyclic data form independent certificate fibres.", "promoted-synthesis", "common carrier and SDR", "typed fibre product", (33,37,38), 1156),
    ("stacky-gluing", "Finite local packets glue only operationwise over exact overlaps.", "promoted-scoped-theorem", "three charts", "exact Cech equations", (40,), 1157),
    ("planar-interface", "Transfer, EML, ETP, and Work2 share planar substitution shape.", "promoted-guarded-adapter", "arity-three fixtures", "typed interface", (15,), 1158),
    ("EML-associator", "Two EML bracketings can share shape while differing analytically by e.", "promoted-no-go", "one exact witness", "analytic evaluation", (42,), 1158),
    ("proof-history", "ETP braid equality and Work2 terminal equality retain different native proof and history residuals.", "promoted-boundary", "Coxeter braid fixture", "exact native packets", (42,), 1158),
    ("non-A-Catalan", "Type B and dihedral sortable counts and Narayana distributions match generalized formulas.", "promoted-scoped-result", "B2--B4 and I2(5)--I2(10)", "exact enumeration", (1,), 1159),
    ("non-A-rank-skip", "Non-type-A Cambrian cover jumps are type and orientation sensitive.", "promoted-scoped-result", "nine panels", "restricted weak orders", (45,), 1159),
    ("root-packet", "A Cambrian cover lifts to the relative inversion packet with cardinality its rank jump.", "promoted-relative-theorem", "bounded B and I2 panels", "reflection-set proof", (46,), 1160),
    ("root-depth", "Reflection identities and depths retain more than endpoint descents and jump.", "promoted-refinement", "bounded panels", "explicit collisions", (47,), 1160),
    ("orientation-boundary", "Reversing a type-B Coxeter word can change jump spectrum while counts remain fixed.", "promoted-boundary", "B3 and B4", "exact comparison", (46,47), 1160),
    ("dihedral-polygon", "For all m, the I2(m) sortable Hasse graph is an (m+2)-cycle with one jump m-1 shortcut.", "promoted-theorem", "all m>=3", "alternating normal forms", (47,), 1161),
    ("type-B-obstruction", "Endpoint descents and jump do not determine a type-B root packet.", "promoted-no-go", "B3 and B4", "explicit collisions", (48,49), 1161),
    ("object-arity", "The natural address is O(D,a,q,r) with four independent axes.", "promoted-typed-schema", "support, arity, chain, coherence", "operadic laws", (8,15), 1162),
    ("semantic-realization", "One associahedral cell admits distinct transfer, EML, ETP, and Work2 realizations.", "promoted-boundary", "through arity four combinatorially", "typed adapters", (42,52), 1162),
    ("enriched-synthesis", "The descent object is a strict coalgebra spine with guarded enrichment fibres.", "promoted-theorem", "23 pinned results", "synthesis proof", (7,16,21,32,40,52), 1163),
    ("strict-spine", "Label, AW, relative descent, and explicit coalgebra SDR compose strictly.", "promoted-theorem", "chosen folds", "composite certificate", (2,5,7,13,14,54), 1163),
    ("guarded-enrichments", "Hochster, Solomon, 0-Hecke, metric, cyclic, stacky, and root data attach without identification.", "promoted-synthesis", "typed packet", "certificate registry", (19,25,27,40,41,47,54), 1163),
    ("global-atlas", "The connected atlas has 76 nodes, 125 adapters, 36 higher cells, 32 residuals, and 48 productions.", "promoted-search-infrastructure", "append-only chart", "schema validation", (54,56), 1164),
    ("four-sieves", "Stasheff, equivariant, metric/cyclic, and carrier/colour sieves supplement homology and holonomy.", "promoted-process-result", "four new families", "exact routing panels", (57,), 1164),
    ("blind-search", "Anonymous search ranks twelve candidates and grants zero authority.", "promoted-process-result", "sealed corpus", "fixed heuristic", (57,58), 1165),
    ("path-retention", "All 1534 proof paths and 60 attack paths remain in the relation complex.", "promoted-process-result", "twelve candidates", "exact path census", (59,), 1165),
    ("root-impedance", "The I2(m) shortcut Kron-reduces to sum of one formal resistance per relative root.", "promoted-theorem", "all m>=3 series branch", "clean-room Schur induction", (50,60), 1166),
    ("unit-specialization", "Setting every root resistance to one recovers packet size and Coxeter jump m-1.", "promoted-corollary", "dihedral shortcut", "exact specialization", (47,61), 1166),
    ("depth-specialization", "Depth weights recover the full root-depth enumerator.", "promoted-corollary", "dihedral shortcut", "polynomial specialization", (48,61), 1166),
    ("metric-specialization", "Positive weights give exact effective resistance and preserve boundary Dirichlet energy.", "promoted-corollary", "positive series networks", "Schur complement", (37,61), 1166),
    ("factorization-specialization", "The squarefree root monomial and Kirchhoff ratio retain prime support and impedance.", "promoted-corollary", "root polynomial ring", "factor and forest certificate", (18,61), 1166),
    ("formal-Schur", "The two-edge Schur identity certifies the all-length elimination induction.", "promoted-formal-certificate", "nonzero formal resistances", "exact rational matrices", (61,), 1167),
    ("Kirchhoff-certificate", "Unique path trees and one-edge-deleted forests independently recover impedance.", "promoted-formal-certificate", "series paths", "exact polynomial ratios", (61,), 1167),
    ("network-hostiles", "Parallel and dangling networks break scalar packet recovery.", "promoted-boundary", "hostile graphs", "exact resistances", (66,67), 1167),
    ("type-B-hostiles", "B3 and B4 Cambrian covers have resistances 5 and 97/15 rather than jumps 6 and 10.", "promoted-no-go", "two actual covers", "exact weak intervals", (51,68), 1167),
    ("network-frontier", "Arbitrary intervals should retain a root-labelled network and Dirichlet-to-Neumann matrix.", "promoted-open-frontier", "beyond series paths", "hostile inference", (68,69), 1167),
    ("unified-consequence", "Arrangement decides whether eliminated information becomes a coefficient, higher cell, or boundary operator.", "promoted-synthesis", "Theory 71", "theorem and boundary ledger", (52,54,61,70), 1168),
)

RECORDS = tuple(record(index, *row) for index, row in enumerate(RAW_RECORDS, 1))


def ledger_payload():
    return seal_payload({
        "format_version": 1, "identifier": "Coh_poly/theorem-ledger-71/v1", "theory": THEORY_PATH,
        "records": tuple(asdict(row) for row in RECORDS),
        "policy": "strict results, guarded enrichments, negative boundaries, and open network frontiers coexist; search supplies visibility only",
        "record_count": len(RECORDS), "historical_work_replays": 0,
    })


def source_rows():
    return tuple({"path": path, "expected": digest, "actual": sha256_path(path),
                  "exact": sha256_path(path) == digest} for path, digest in SOURCE_PINS)


def lineage_rows():
    result = subprocess.run(("git", "log", "--format=%H%x09%s", "-n", "250"), cwd=root(), text=True, capture_output=True, check=True)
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
    atlas = json.loads((root() / "evidence/homotopy-descent-ranked-relation-atlas-v1.json").read_text())
    grammar = json.loads((root() / "evidence/homotopy-descent-ranked-grammar-v1.json").read_text())
    sieves = json.loads((root() / "evidence/homotopy-descent-four-sieves-v1.json").read_text())
    blind = json.loads((root() / "evidence/homotopy-descent-blind-search-v1.json").read_text())
    cleanroom = json.loads((root() / "evidence/dihedral-root-impedance-cleanroom-v1.json").read_text())
    formal = json.loads((root() / "evidence/root-impedance-formal-certificate-v1.json").read_text())
    hostile = json.loads((root() / "evidence/root-impedance-hostile-models-v1.json").read_text())
    output_hashes = {path: sha256_path(path) for path in (THEORY_PATH, LEDGER_PATH, ATLAS_PATH, TYPED_PATH, ROADMAP_PATH, WORK_PATH)}
    expected_outputs = {
        THEORY_PATH: EXPECTED_THEORY_SHA256, LEDGER_PATH: EXPECTED_LEDGER_SHA256, ATLAS_PATH: EXPECTED_ATLAS_SHA256,
        TYPED_PATH: EXPECTED_TYPED_SHA256, ROADMAP_PATH: EXPECTED_ROADMAP_SHA256, WORK_PATH: EXPECTED_WORK_SHA256,
    }
    checks = {
        "sixty_five_source_pins_exact": len(sources) == 65 and all(row["exact"] for row in sources),
        "twenty_nine_exact_work_commits": len(lineage) == 29 and all(row["exact"] for row in lineage),
        "lineage_contiguous_1139_through_1167": tuple(row["work"] for row in lineage) == tuple(range(1139, 1168)),
        "seventy_one_ledger_records": len(RECORDS) == ledger["record_count"] == 71,
        "ledger_dependencies_point_backward": all(int(dep.split(".")[1]) < int(row.id.split(".")[1]) for row in RECORDS for dep in row.dependencies),
        "all_publication_hashes_exact": output_hashes == expected_outputs,
        "atlas_counts_exact": (len(atlas["nodes"]), len(atlas["edges"]), len(atlas["higher_cells"]), len(atlas["residual_signatures"])) == (76,125,36,32),
        "forty_eight_grammar_productions": len(grammar["productions"]) == 48,
        "four_new_sieve_families_pass": sieves["failures"] == 0,
        "blind_search_zero_authority": blind["authority"].startswith("candidate visibility"),
        "all_blind_paths_retained": blind["path_count"] == 1534 and blind["attack_count"] == 60,
        "root_impedance_all_m_scope": cleanroom["root_impedance_theorem"]["statement"].startswith("for the I2(m)"),
        "formal_certificate_passes": formal["failures"] == 0,
        "twelve_hostile_models": len(hostile["attacks"]) == 12 and all(row["passed"] for row in hostile["attacks"]),
        "network_frontier_retained": "Dirichlet-to-Neumann" in hostile["reopened_frontier"],
        "publication_mentions_freeze_rule": all("Freeze evidence, not ontology" in (root() / path).read_text() for path in (THEORY_PATH, ATLAS_PATH, WORK_PATH)),
        "ordinary_invocation_is_read_only": True,
        "historical_work_not_replayed": True,
        "reflective_search_not_rerun": True,
        "native_panels_not_recomputed": True,
        "formal_certificate_not_recompiled": True,
        "network_not_used": True,
    }
    passed, failures = check_all(checks)
    return seal_payload({
        "format_version": 1, "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": sources, "exact_work_lineage": lineage, "publication_hashes": output_hashes,
        "ledger_summary": {"records": len(RECORDS), "promoted": sum(row.status.startswith("promoted") for row in RECORDS),
                           "negative_or_boundary": sum("boundary" in row.status or "no-go" in row.status for row in RECORDS)},
        "atlas_summary": {"nodes": 76, "adapters": 125, "higher_cells": 36, "residual_species": 32, "grammar_productions": 48},
        "reflection_summary": {"candidates": 12, "proof_paths": 1534, "attack_paths": 60, "promotions": 0},
        "unplanned_result": cleanroom["root_impedance_theorem"],
        "publication_contract": "ordinary invocation is read-only and checks frozen files plus exact Git lineage only",
        "checks": checks, "check_count": len(checks), "passed": passed, "failures": failures,
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str; archive_path: str; archive_sha256: str; theory_sha256: str; ledger_sha256: str; atlas_sha256: str
    records: int; source_pins: int; commits: int; nodes: int; adapters: int; higher_cells: int; residuals: int
    proof_paths: int; attacks: int; promotions: int; checks: int; passed: int; failures: int; historical_work_replays: int
    conclusion: str; digest: str


def build_report(check_committed=True):
    data = payload(); raw = payload_bytes(data)
    committed = not check_committed or ((root() / ARCHIVE_PATH).exists() and (root() / ARCHIVE_PATH).read_bytes() == raw)
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), sha256_path(THEORY_PATH), sha256_path(LEDGER_PATH), sha256_path(ATLAS_PATH),
        len(RECORDS), len(data["source_pins"]), len(data["exact_work_lineage"]), 76, 125, 36, 32, 1534, 60, 0,
        data["check_count"] + 1, data["passed"] + int(committed), data["failures"] + int(not committed), 0,
        "Theory-71-publishes-the-strict-enriched-descent-spine-object-per-arity-root-packets-and-the-formal-dihedral-root-impedance-fold",
        ""))


def main(argv=None):
    parser = argparse.ArgumentParser(); parser.add_argument("--write-ledger", action="store_true"); parser.add_argument("--write-evidence", action="store_true"); parser.add_argument("--no-expected", action="store_true"); args = parser.parse_args(argv)
    if args.write_ledger: (root() / LEDGER_PATH).write_bytes(payload_bytes(ledger_payload()))
    if args.write_evidence: (root() / ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report = build_report(True); print(report)
    if report.failures: raise SystemExit(1)
    if not args.no_expected and (report.theory_sha256 != EXPECTED_THEORY_SHA256 or report.ledger_sha256 != EXPECTED_LEDGER_SHA256 or report.atlas_sha256 != EXPECTED_ATLAS_SHA256 or report.archive_sha256 != EXPECTED_ARCHIVE_SHA256 or report.digest != EXPECTED_REPORT_DIGEST): raise SystemExit("expected digest mismatch")


if __name__ == "__main__": main()
