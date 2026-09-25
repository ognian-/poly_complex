"""Exact source bindings for the fixed 47 exceptions; no theorem or admission."""
from __future__ import annotations
import ast
import argparse
import json
import re
from collections import Counter

from theory257_adjudication import ROOT, digest, file_sha, install, json_data
from theory257_role_kernels import require, literal_assignment, DeclaredFields
from theory258_bulk_tail import Tail
from theory259_bulk_tail import ThirdTail
from theory261_bulk_tail import FifthTail
from theory263_bulk_selection import selected, read_json, read_gzip, EXCEPTIONS, CHECKS, MANIFEST, PROBE

OUTPUT = "theory263-bulk-exception-review.json"
DOC = "theory263-bulk-exception-review.md"
LITERAL = {
    "CCP-SECONDARY": "canonical_comparison_relation_atlas",
    "ECF-PUB": "exact_cotangent_floer_capstone",
    "KCN-CAMPAIGN": "kahler_comparison_nerve_promoted_atlas",
    "NFM-CLEAN": "nonconjugate_multiplihedron_capstone",
    "SEG-JORDAN-FLOW": "stratified_extension_promoted_atlas",
}
SCOPES = {
    "CCP-SECONDARY": "Exact Work1438..1441 primary-flat/Cartan-holonomy source block; status is attribution, not an unguarded flat-to-trivial-holonomy inference.",
    "ECF-PUB": "Exact Work1378..1401 publication block; cleanroom-proved is a historical publication status, not a new analytic Floer or continuation proof.",
    "KCN-CAMPAIGN": "Exact Work1553..1582 campaign block explicitly retains four open review frontiers; no global categorical Kahler completion.",
    "NFM-CLEAN": "Exact Work1425,1426 finite reconstruction address; its passed label is not a fresh run or proof of the retained analytic/coefficient horns.",
    "SEG-JORDAN-FLOW": "Exact Work1634..1638 Jordan-flow block retaining global-product-with-obstruction status; no general off-diagonal coupling theorem.",
    "CNL-GRADIENT-PROOF-PATH-00005": "Signed chosen gradient path [1,2] to [2], sign +1 and monomial quotient [1,0,0,0,0]; retain this proof choice after minimization, not canonicality or arbitrary deletion.",
    "RH-HELDOUT-H14": "Frozen positive integral reveal has cellular boundary -2 and Smith factor2; the sign and integer torsion remain distinct from rational rank and from a fresh heldout test.",
    "RPD-HELDOUT-H6-occurrence-recovery-hostile": "Frozen occurrence-recovery question remains unresolved and needs OccurrenceRelift; forgetting occurrences is not inverted by a word or renamed endpoint.",
    "ac-h6": "Presentation-factor-set incidence on c424; a registered factor-set boundary is not a new group extension, section or canonical splitting.",
    "ac-h7": "ETP-coboundary incidence on c425; native closed label remains scoped attribution, not an instantiated cochain or natural transport.",
    "ccpH20": "Capstone publication uses precisely the last two edges ccpP07,ccpP08; the painted exact-graph prism horn is retained as a lossy analytic residual, not a filler.",
    "dccH03": "Ordered determinant dependency complex dccA024..dccA035 retains residuals-reduced-not-filled status; Schur, Newton and isotypic source addresses do not fill their common dependency diagram.",
    "dffH02": "The dffA03/04/05 visible-versus-silent homology fork retains silent data not recovered by its visible boundary; no quasi-isomorphism follows from incidence.",
    "kcn-h12": "Jordan mass-flow incidence c463,c464 is closed on its block receiver while off-diagonal coupling remains open; no coupled global flow is supplied.",
    "kcn-h15": "Atom/semisimple point-slicing incidence c467,c468 is closed only on the zero-dimensional receiver; no higher-dimensional slicing construction.",
    "sorH04": "Ordered grove Plucker incidence sorA08,sorA17,sorA18 retains ordered minor, orientation and realization guards; a named relation is not a constructed positive grove on arbitrary data.",
    "P6228": "Binary Localize signature Module,MultiplicativeSet to LocalizedModule requires nonzero denominators. Both coinputs are uninstantiated and the native interface does not verify witness strings.",
    "P6232": "Cycle,TestClass to Response requires proper intersection and orientation. A signature is not a cycle, test class, intersection proof or geometric response map.",
    "P6233": "MetricObject,Map to MetricObject requires a Lipschitz bound and creates a distortion residual. Native apply checks preserved fibres only against its first input; no second-input compatibility or bound proof supplied.",
    "P6243": "MetricPropagate creates-residual Fold is a registered relationship with a quotient-distortion witness string. It does not compute the distortion or prove a Lipschitz quotient square.",
    "P6876": "FiniteAlgebraQuotient is an archival route from SymbolicHeckeSpecialization and PolynomialQuotient to NativeO, with algebra-only and state-not-preserved guards. Native arity3 contradicts two coinputs; keep it nonexecuting.",
    "P12304": "Exact appended T166 receipt9616 at final route slot155, projected as Work9616 to its validation-synthesis receipt. Publication chronology is not a unary mathematical operation.",
    "P13723": "SupportAtlas to ProofForest is a finite-exhaustive cancellation-certificate signature on supplied support data; semantic_executable is a source flag, not a bound runtime input or fresh K7 proof.",
    "P13730": "ExteriorResolution,DualityDatum to RelativeKahlerObject is source-guarded. Neither the resolution nor duality datum or their geometric compatibility is supplied.",
    "T112:Q8:WORK872-HORN-SPECTRAL-TRIPLE": "Intentional parentless lexical decoy: a Horn eigenvalue triple is not a Connes spectral triple. The source registers a type-rejected homonym target, not a spectral-triple construction.",
    "T167-RECEIPT-9773": "A final appended Work9773 provenance-route-ledger receipt absent from the initial ledger; exact receipt binding is publication provenance, not a theorem.",
    "T229-HALO-BLIND-CONDENSED": "Historical blind-condensed manual-advisory packet; standing hard obligations remain open, and this is not a fresh T263 sentinel.",
    "T229-HALO-CONDITIONED-INTERNAL": "Historical conditioned internal challenger packet; source feedback remains manual-advisory and supplies no independent mathematical promotion.",
    "T239-HALO-03": "Historical HODGE-FILTERED-PERIOD restricted-family advance retains filtered nearby/limiting collision comparison and arbitrary-class receiver as open; no general Hodge discharge.",
    "T242-SUCCESSOR-05": "Open componentwise new-Hodge-locus-family successor; the same request is the residual, not an executable method or arbitrary-class solution.",
    "T243-SUCCESSOR-02": "Open oriented rational local-ray-to-exceptional pairing through a proper semistable family, preserving half-phase, Tate, double-locus and 2-primary data; no pairing producer.",
    "t142-h-macro-00": "Mass lazy macrofold groups five members and three ordered boundary edges; grouping is not simultaneous mass transport or a filled higher cell.",
    "t142-h-macro-01": "Norm-holonomy lazy macrofold groups six members and nine ordered boundary edges; norms and holonomy are not identified by the grouping.",
    "t143-h-cycle-T143-RC-3": "The smooth-Fermat-monodromy residual row has an explicit three-edge support including a separator and an open incidence-jet arrow. Its residual-labelled-proved-nonzero wrapper is not a new monodromy or cycle producer.",
    "t155-affine-projective": "Finite affine-Iwahori projective-category search overlay over Q(q), with Bernstein/spherical/induction/radical features; no native object instance or Drinfeld-center/half-braiding lift.",
    "t158-h-toriccone": "Rankless heuristic toriccone proposal horn on Klyachko, toric residual and cone objects; no rank or filler is inferred from the missing rank field.",
    "t158s-h-cost": "Rankless heuristic branch-cost-naturality horn on EML cost and cache; paid cost metadata is not a naturality proof or higher filler.",
    "t166-h-interaction-04": "Actual result slots16..19 form the KMS/virtual-factor grouping, preserving finite KMS and factor-free virtual distinctions; no universal factor identification.",
    "t168-h-interaction-affine-arithmetic": "Finite affine/arithmetic matrix-row interaction with both source and target lane incidences; adapter-exact is native attribution, not a universal comparison functor.",
    "t168-h-interaction-hodge-semistable": "Finite Hodge/semistable matrix-row interaction; a native matrix status does not provide a geometric specialization comparison.",
    "t168-nerve-cube-hodge-f2-0": "The recorded rank-two face has four ordered arrows in a named Hodge cube; finite filled-square source data is not arbitrary derived or geometric naturality.",
    "t170-boundary-dilation-6": "Prospective-search dilation has ambient counterfactual observer graph, paid response word and unpaid observations, with remaining target ambiguity/cost-to-go; metadata-exact is not proof transport.",
    "t225-benchmark-condensed-perfectoid": "Immutable manifest-v3 condensed-perfectoid standing-client declaration and its four hard obligations; carrier registration supplies no completion or perfectoid realization.",
    "t226-e-benchmark-4": "Immutable manifest-v4 fourth client condensed-perfectoid halo membership; reflects=true is a source flag, not proof reflection or hard-state discharge.",
    "t248-e-bridge-t246-client-hodge-t248-client-nonline": "Guarded historical Hodge-to-nonline client inheritance explicitly not identification; split-sum, selected-class and period obstruction guards remain.",
    "t248-e-bridge-t247-client-db-t248-client-db": "Guarded DB client inheritance explicitly not identification; a chosen relative DB two-cell does not become a full mixed comparison.",
    "t249-e-bridge-t248-client-nonline-t249-client-gram": "Guarded nonline-to-Gram client inheritance; rank-two Gram/Smith data does not prove full Hodge-lattice saturation or a fourfold Chow lift.",
}


def classification(row):
    rid = row["record_id"]
    if rid == "P6876":
        return "malformed-arity-nonexecuting-archival-signature"
    if rid.startswith("T112:Q8:"):
        return "deliberate-type-rejected-homonym-control"
    if rid.startswith(("RPD-HELDOUT-", "T242-SUCCESSOR-", "T243-SUCCESSOR-")):
        return "understood-open-native-producer-obligation"
    if rid in {"t158-h-toriccone", "t158s-h-cost"}:
        return "heuristic-rankless-unfilled-horn"
    if "-e-bridge-" in rid:
        return "guarded-inheritance-not-identification"
    if "HALO" in rid or "benchmark" in rid:
        return "historical-benchmark-address-not-discharge"
    if rid == "P12304" or rid == "T167-RECEIPT-9773":
        return "exact-appended-receipt-provenance"
    if row["collection"] == "grammar":
        return "guarded-uninstantiated-native-signature"
    if row["collection"] == "higher_cells":
        return "ordered-native-incidence-not-new-filler"
    if row["collection"] == "nodes":
        return "scoped-native-receiver-declaration"
    return "scoped-native-proof-route-attribution"


class Reader(FifthTail):
    def __init__(self, rows):
        super().__init__(rows)
        self.third = ThirdTail(rows)

    def bound(self, row):
        rid = row["record_id"]
        # These native predicates are explicitly quantified in their inspected
        # source code. Their old broad prose is not used as the new scope.
        inherited = {"CNL-GRADIENT-PROOF-PATH-00005", "RH-HELDOUT-H14", "sorH04", "dffH02", "dccH03", "ac-h6", "ac-h7", "kcn-h12", "kcn-h15"}
        if rid in inherited:
            result = self.third.adjudicate(row)
            result["retained_claim"]["operative_scope"] = SCOPES[rid]
            return result
        if rid.startswith(("RPD-HELDOUT-", "t168-h-interaction-", "t168-nerve-cube-")):
            result = super().adjudicate(row)
            result["retained_claim"]["operative_scope"] = SCOPES[rid]
            return result
        p, occurrence = self.s.selected_occurrence(row)
        refs, operand, extra = [occurrence], None, {}
        if rid in LITERAL:
            path = "apoly/" + LITERAL[rid] + ".py"
            refs.append(self.exact_dict(path, p))
            for work in p["works"]:
                wp = f"work-{work}.md"
                require(re.search(rf"^#\s*Work\s+{work}\b", self.s.text(wp), re.M), "Work header mismatch")
                refs.append(self.s.ref(wp))
        elif rid == "ccpH20":
            path = "apoly/canonical_comparison_capstone.py"
            fn = next(n for n in self.tree(path).body if isinstance(n, ast.FunctionDef) and n.name == "atlas_payload")
            value = next(n.value for n in fn.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "new_edges" for t in n.targets))
            require(all(isinstance(c, ast.Call) and isinstance(c.func, ast.Name) and c.func.id == "edge" for c in value.elts), "publication edge constructor changed")
            ids = [ast.literal_eval(c.args[0]) for c in value.elts]
            require(ids == list(range(1, 9)), "publication edge ordering changed")
            operand = {"edge_indices": ids, "selected_slice": [6, 8]}
            refs.append(self.exact_dict(path, p, self.env(path, new_edges=[{"id": f"ccpP{i:02d}"} for i in ids])))
        elif rid.startswith("t142-h-macro-"):
            i = int(rid.rsplit("-", 1)[1]); source = "theory142-relation-panel.json"; path = "apoly/theory142_integration.py"
            operand = self.data(source)["macrofolds"][i]
            refs += [self.s.ref(source, json_pointer=f"/macrofolds/{i}"), self.exact_dict(path, p, self.env(path, i=i, m=operand))]
        elif rid == "t143-h-cycle-T143-RC-3":
            source = "theory143-cycle-search-panel.json"; path = "apoly/theory143_atlas.py"
            operand, ref = self.row_at(source, "residual_basis", lambda r: r["id"] == "T143-RC-3")
            refs += [ref, self.exact_dict(path, p, self.env(path, row=operand))]
        elif rid in {"P6228", "P6232", "P6233"}:
            source = "theory149-interaction-calculus-panel.json"; native = "apoly/typed_interactions.py"; path = "apoly/theory149_atlas.py"
            operand, ref = self.row_at(source, "rules", lambda r: r["name"] == p["title"])
            calls = [n for n in ast.walk(self.tree(native)) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "rule" and n.args and isinstance(n.args[0], ast.Constant) and n.args[0].value == p["title"]]
            require(len(calls) == 1, "ambiguous native rule")
            args = [ast.literal_eval(a) for a in calls[0].args]
            require(operand["input_sorts"] == list(args[1]) and operand["output_sort"] == args[2] and operand["guards"] == list(args[3]), "native rule signature differs")
            refs += [ref, self.s.ref(native, line=calls[0].lineno), self.exact_dict(path, p, self.env(path, rule=DeclaredFields(operand)), omit_id=True)]
        elif rid == "P6243":
            source = "theory149-interaction-calculus-panel.json"; native = "apoly/typed_interactions.py"; path = "apoly/theory149_atlas.py"
            operand, ref = self.row_at(source, "relations", lambda r: (r["relation"], r["left"], r["right"]) == ("creates-residual", "MetricPropagate", "Fold"))
            require(operand["witness"] == "quotient distortion retained" and operand["residual"]["kind"] == "distortion", "native relation changed")
            require('RuleRelation("creates-residual", "MetricPropagate", "Fold", "quotient distortion retained"' in self.s.text(native), "native relation source absent")
            refs += [ref, self.s.ref(native, line=157), self.exact_dict(path, p, self.env(path, relation=DeclaredFields({**operand, "residual": DeclaredFields(operand["residual"])})), omit_id=True)]
        elif rid == "P6876":
            source = "theory152-interactions-panel.json"; path = "apoly/theory152_atlas.py"; data = self.data(source)
            hits = [r for r in data["strict"] + data["relaxed"] if "T152Route" + r["name"] == p["name"]]
            require(len(hits) == 1, "route ambiguity"); operand = hits[0]
            refs += [self.s.ref(source), self.exact_dict(path, p, self.env(path, row=operand), omit_id=True)]
            require(p["arity"] == len(p["input_sorts"]) + 1 and p["semantic_executable"] is False, "native arity defect differs")
            extra.update(well_formed_input_arity=False, executable_binding_admissible=False)
        elif rid in {"P13723", "P13730"}:
            path = "apoly/theory173_publication.py"; fn = next(n for n in self.tree(path).body if isinstance(n, ast.FunctionDef) and n.name == "grammar_schema_rows")
            table = ast.literal_eval(next(n.value for n in fn.body if isinstance(n, ast.Return)))
            name, inputs, output, status = next(r for r in table if "T173" + r[0] == p["name"])
            operand = [name, inputs, output, status]; guards = literal_assignment(self.tree(path), "guards", "grammar_rows")
            env = self.env(path, name=name, inputs=inputs, output=output, status=status, guards=guards, __receipt_resolver__=lambda w: p["evidence"] if w == 10776 else None)
            refs += [self.exact_dict(path, p, env, omit_id=True), self.s.ref(p["evidence"])]
        elif rid == "P12304":
            source = "theory166-proof-ledger.json"; ledger = self.data(source)["routes"]; known = {r["id"] for r in ledger}
            missing = [w for w in range(9501, 9617) if f"T166-RECEIPT-{w}" not in known]
            require(missing == [9616] and len(ledger) == 154, "native appended receipt order changed")
            wp = "work-9616.md"; link = re.search(r"\((evidence/[^)]+\.json)\)", self.s.text(wp)).group(1)
            require(link == p["evidence"] and self.data(link)["work"] == 9616, "Work9616 receipt differs")
            operand = {"id": "T166-RECEIPT-9616", "kind": "receipt", "route": ["Work9616", link], "status": "evidence-backed", "authority": "machine receipt", "residual": "receipt is not theorem", "evidence": link}
            path = "apoly/theory166_publication.py"; guards = self.env("apoly/theory166_catalog.py")["GUARDS"]
            # This exact branch was source-read. Do not expand the restricted
            # expression evaluator to arbitrary helper execution for cap().
            name = "".join(part.title() for part in re.split("[^A-Za-z0-9]+", operand["id"]) if part)
            expected = {"name": "T166Route155" + name, "arity": 1,
                "input_sorts": ["Work9616"], "output_sort": link,
                "guards": list(guards), "guard": ", ".join(guards), "lane": "theory166-receipt",
                "status": "evidence-backed", "semantic_executable": False,
                "rank_effect": "receipt", "residual": "receipt is not theorem",
                "evidence": link, "work": 9616}
            require({k: v for k, v in p.items() if k != "id"} == expected,
                    "native final route155 grammar projection differs")
            refs += [self.s.ref(source), self.s.ref(wp), self.s.ref(link),
                     self.s.ref(path, line=44), self.s.ref(path, line=73),
                     self.s.ref("apoly/theory166_catalog.py", anchor="GUARDS")]
        elif rid == "T167-RECEIPT-9773":
            source = "theory167-proof-ledger.json"; path = "apoly/theory167_publication.py"; wp = "work-9773.md"
            require(not any(r["id"] == rid for r in self.data(source)["routes"]), "not an appended receipt")
            link = re.search(r"\((evidence/[^)]+\.json)\)", self.s.text(wp)).group(1)
            require(link == p["evidence"] and self.data(link)["work"] == 9773, "Work9773 receipt differs")
            require(9773 not in self.env(path)["ENTRIES"], "new final evidence override needs review")
            operand = {"id": rid, "kind": "receipt", "route": ["Work9773", link], "status": "receipt-address", "authority": "machine receipt", "residual": "receipt is not theorem", "evidence": link}
            refs += [self.s.ref(source), self.s.ref(wp), self.s.ref(link), self.exact_dict(path, p, self.env(path, route=operand))]
        elif rid == "T112:Q8:WORK872-HORN-SPECTRAL-TRIPLE":
            source = "theory112-search-routes.jsonl"; path = "apoly/theory112_closure.py"
            hits = [(i, r) for i, r in enumerate(self.data(source)) if r["id"] == rid]; require(len(hits) == 1, "Q8 source ambiguous")
            i, operand = hits[0]
            expected = {"id": rid, "role": "Theory112 reflective Q8", "status": "candidate-retained", "route": operand["route"], "guards": operand["guards"] + ["search metadata non-proof"], "target_sort": operand["target_sort"], "base_document": operand["base_document"]}
            require(p == expected and "base_route" not in operand and operand["target_sort"] == "RejectedSpectralHomonym", "decoy projection differs")
            refs += [self.s.ref(source, line=i+1), self.s.ref(path, line=101), self.s.ref("apoly/theory112_search.py", line=179), self.s.ref("work-872.md")]
        elif rid == "t155-affine-projective":
            refs += [self.exact_dict("apoly/theory155_search.py", {**p, "collection": "nodes"}), self.s.ref("apoly/theory155_atlas.py", line=238)]
        elif rid in {"t158-h-toriccone", "t158s-h-cost"}:
            supplement = rid.startswith("t158s"); source = "theory158-supplement-reflection-panel.json" if supplement else "theory158-reflection-panel.json"
            path = "apoly/theory158_supplement_atlas.py" if supplement else "apoly/theory158_atlas.py"; key = "overlay" if supplement else "base_overlay"
            operand, ref = self.row_at(source, key, lambda r: r["id"] == rid)
            expected = {k: v for k, v in operand.items() if k != "collection"}; expected.setdefault("evidence", p["evidence"])
            require(p == expected and operand["collection"] == "higher_cells" and "rank" not in p and p["fiber"]["authority"] == "heuristic-only", "rankless overlay projection differs")
            refs += [ref, self.s.ref(path, line=242 if supplement else 310), self.s.ref(p["evidence"])]
        elif rid == "t166-h-interaction-04":
            path = "apoly/theory166_publication.py"; catalog = "apoly/theory166_catalog.py"; results = self.env(catalog)["RESULTS"]
            indices = (15, 16, 17, 18); operand = [results[i] for i in indices]
            require(('KMS-virtual-factor', indices) in literal_assignment(self.tree(path), "interactions", "additions"), "native interaction tuple missing")
            refs += [self.s.ref(catalog, anchor="RESULTS slots16..19"), self.exact_dict(path, p, self.env(path, i=4, name="KMS-virtual-factor", indices=indices, result_edges=[f"t166-e-result-{i:02d}" for i in range(1, len(results)+1)]))]
        elif rid == "t170-boundary-dilation-6":
            source = "theory170-boundary-dilation-comparison-object.json"; path = "apoly/theory170_publication.py"; operand = self.data(source)["dilations"][5]
            refs += [self.s.ref(source, json_pointer="/dilations/5"), self.exact_dict(path, p, self.env(path, i=6, dilation=operand))]
        elif rid in {"t225-benchmark-condensed-perfectoid", "t226-e-benchmark-4"}:
            n = int(rid[1:4]); version = n - 222; source = f"benchmark-clients/manifest-v{version}.json"; path = f"apoly/theory{n}_publication.py"
            entry = self.data(source)["clients"][3]; operand = self.data(entry["path"])
            require(entry["client_id"] == "condensed-perfectoid" and entry["digest"] == operand["digest"], "immutable client differs")
            node = f"t{n}-benchmark-condensed-perfectoid"
            refs += [self.s.ref(source, json_pointer="/clients/3"), self.s.ref(entry["path"]), self.exact_dict(path, p, self.env(path, index=4, entry=entry, spec=operand, slug="condensed-perfectoid", node=node, nid=node))]
        elif rid.startswith("T229-HALO-"):
            source = p["evidence"]; operand = self.data(source)
            require(p == {"id": rid, "role": "benchmark-halo", "status": "hard-state-open", "evidence": source, "route": [operand["id"], operand["role"]], "authority": "manual-advisory", "residual": "standing obligations remain open"}, "advisory packet projection differs")
            require(rid == "T229-HALO-" + re.sub(r"[^a-z0-9]+", "-", operand["id"].lower()).strip("-").upper(), "packet ID differs")
            refs += [self.s.ref(source), self.s.ref("apoly/theory229_publication.py", line=326)]
        elif rid == "T239-HALO-03":
            source = "theory239-halo.json"; data = self.data(source)
            rows = [{**r, "client": client["client"]} for client in data["clients"] for r in client.get("obligations", [])]
            indexed = {r.get("obligation", r.get("id")): r for r in rows}; identifier, operand = list(indexed.items())[2]
            field = lambda *keys, default=None: next((operand[k] for k in keys if k in operand), default)
            require(p == {"id": rid, "role": "benchmark-halo", "status": field("conditioned_status", "status", default="unchanged-open"), "evidence": source, "route": [identifier], "authority": "manual-advisory", "residual": [field("remaining_native_input", "residual", "remaining", default="standing obligation remains open")]}, "halo indexed projection differs")
            refs += [self.s.ref(source), self.s.ref("apoly/theory239_publication.py", line=575)]
        elif rid in {"T242-SUCCESSOR-05", "T243-SUCCESSOR-02"}:
            n = int(rid[1:4]); i = int(rid.rsplit("-", 1)[1]); source = f"theory{n}-synthesis.json"; path = f"apoly/theory{n}_publication.py"
            operand = self.data(source)["successor_frontier"][i-1]
            refs += [self.s.ref(source, json_pointer=f"/successor_frontier/{i-1}"), self.exact_dict(path, p, self.env(path, i=i, text=operand, item=operand, rid=rid))]
        elif "-e-bridge-" in rid:
            n = int(rid[1:4]); path = f"apoly/theory{n}_publication.py"
            require((p["source"], p["target"]) in literal_assignment(self.tree(path), "bridges", "atlas_bundle"), "bridge tuple missing")
            source_theory = int(p["source"][1:4]); source = f"atlas-deltas/theory{source_theory}/atlas/nodes.jsonl"
            operand, ref = self.s.by_id(source, "nodes")[p["source"]]
            refs += [ref, self.exact_dict(path, p, self.env(path, source=p["source"], target=p["target"]))]
        else:
            raise ValueError("no reviewed source-binding case")
        if row["collection"] == "grammar":
            extra["all_uninstantiated_slots"] = [{"slot": i, "sort": x} for i, x in enumerate(p.get("input_sorts", []))]
        claim = {"native_record": p, "native_operand": operand, "operative_scope": SCOPES[rid], **extra}
        if row["collection"] == "higher_cells":
            claim["actual_boundary_roles"] = self.boundary(row, p)
        return self.wrap(row, claim, refs, kernel="Theory263-exact-exception-source-binding")


def run(write=False):
    packet = read_json(EXCEPTIONS); ids = {r["record_id"] for r in packet["nonobserver_exceptions"]}
    rows = [r for r in selected() if r["record_id"] in ids]
    require(ids == set(SCOPES) and len(rows) == 47, "fixed exception allocation changed")
    reader = Reader(rows); results = []
    for row in rows:
        try:
            result = reader.bound(row)
            result.pop("review_complete", None)
            result.update(semantic_review_complete=False, main_adjudication_status="pending", selected_payload=row["payload"],
                advisory_decision="supported-source-role", argument=SCOPES[row["record_id"]],
                operative_claim=SCOPES[row["record_id"]], classification=classification(row),
                relation_role="source-guarded-native-address-not-reproved", mathematical_claim_verified=False,
                fresh_mathematical_result=False, executable=False, automatic_promotions=0)
            result["retained_debt"] += ["Record-specific scope and limits: " + SCOPES[row["record_id"]]]
        except (ValueError, KeyError, TypeError, IndexError, StopIteration, FileNotFoundError, AttributeError) as error:
            result = {"record_id": row["record_id"], "collection": row["collection"], "payload_sha256": row["payload_sha256"],
                "selected_payload": row["payload"], "source_ref": {**row["source_address"], **row["source_locator"]},
                "advisory_decision": "withheld", "reason": str(error), "proposed_scope_not_admitted": SCOPES[row["record_id"]],
                "mathematical_claim_verified": False, "automatic_promotions": 0, "main_adjudication_status": "pending"}
        results.append(result)
    pins = {}
    for source in (reader.s, reader.third.s):
        require(all(source.verify_unchanged().values()), "support source changed")
        pins.update(source.pins)
    rejections = [r for r in read_gzip(CHECKS) if r.get("disposition") == "reviewed-role-rejection"]
    require({r["record_id"] for r in rejections} == {"t182-e-work-12854", "t182-work-12854", "t187-e-work-14106"}, "rejection allocation changed")
    output = {"schema": "Theory263ExceptionSourceReading-v1", "selected_exceptions": 47,
        "supported_source_bindings": sum(r["advisory_decision"] != "withheld" for r in results),
        "withheld": sum(r["advisory_decision"] == "withheld" for r in results),
        "records": sorted(results, key=lambda r: r["record_id"]), "separate_matched_source_binding_rejections": rejections,
        "source_pins": pins, "input_pins": {p: file_sha(ROOT/p) for p in (MANIFEST, EXCEPTIONS, CHECKS, PROBE)},
        "code_pins": {p: file_sha(ROOT/p) for p in set(read_json(PROBE)["code_pins"]) | {"apoly/theory263_bulk_exception_review.py"}},
        "argument": {"path": DOC, "sha256": file_sha(ROOT/DOC)},
        "mathematical_claims_verified": 0, "registry_additions": 0, "automatic_promotions": 0, "main_adjudication_status": "pending"}
    if write:
        install(OUTPUT, json_data(output))
    print(json.dumps({"supported": output["supported_source_bindings"], "withheld": [{"id": r["record_id"], "reason": r.get("reason")} for r in results if r["advisory_decision"] == "withheld"], "source_pins": len(pins)}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
