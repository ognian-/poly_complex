"""Receiver-preserving source-role extensions for the exact remaining IDs.

Every handler names an inspected native branch and checks its actual operands.
The result is archival/declaration meaning, not independently proved mathematics.
"""
from __future__ import annotations
import argparse, ast, gzip, json, re, time
from collections import Counter
from pathlib import Path
from theory257_adjudication import ROOT, digest, file_sha, install, json_data
from theory257_role_kernels import SnapshotSources, require, literal_environment, literal_assignment, projection_value, dict_fields
from theory257_canonical_declarations import CanonicalDeclarations, ATLAS
from theory257_canonical_higher import CanonicalHigher
from theory257_noncanonical_higher import LaterHigher
from theory258_bulk_higher import SelectedCanonicalHigher
from theory258_bulk_selection import selected
from theory258_bulk_native_memory import expression

PACKETS = ["bulk-role-review-v1", "bulk-history-review-v1", "bulk-higher-review-v1", "bulk-native-memory-v1"]
OUTPUT = "adjudication/theory258/bulk-tail-review-v1.jsonl.gz"
SUMMARY = "adjudication/theory258/bulk-tail-summary-v1.json"


class CanonicalTail(SelectedCanonicalHigher):
    def index_operands(self, path, tree, payload):
        if payload["id"].startswith("rw3-sr-"):
            require(path == "apoly/retrospective_wave_three_promoted_atlas.py", "wrong SR publisher")
            roles = {"mixed-degree-four-Koszul-cell": ("two_block_degree_four_panels", "signed-boundary-cell"),
                     "three-block-Koszul-associator": ("three_block_panels", "strict-addressed-associator")}
            field, status = roles[payload["name"]]
            source = "evidence/SR-ETP-fourth-coherence-v1.json"
            require(payload["evidence"] == source and payload["status"] == status, "SR role/status/source disagrees")
            index = payload["witness"]["index"]
            values = self.s.data(source)[field]
            require(type(index) is int and 0 <= index < len(values), "SR selected native table index out of range")
            # Disambiguate the actual named call, not the shared evidence path.
            loops = [n for n in ast.walk(tree) if isinstance(n, ast.For)
                     and ast.unparse(n.iter) == f"enumerate(sr['{field}'])"
                     and any(isinstance(c, ast.Call) and isinstance(c.func, ast.Name) and c.func.id == "higher_cell"
                             and len(c.args) > 1 and isinstance(c.args[1], ast.Constant)
                             and c.args[1].value == payload["name"] for c in ast.walk(n))]
            require(len(loops) == 1, "SR exact name/table reader ambiguous")
            return [{"kind": "indexed-native-row-operand", "source": self.s.ref(source, json_pointer=f"/{field}/{index}"),
                     "generator": self.s.ref(path, line=loops[0].lineno), "value": values[index],
                     "index_rule": {"stored_index": index, "enumerate_start": 0},
                     "scope": "signed disjoint-generator coherence source memory; no fresh differential check"}]
        return super().index_operands(path, tree, payload)

    def generator(self, origin, payload):
        paths = {"dffH10": "apoly/derived_formal_fold_atlas_grammar.py", "dffH13": "apoly/derived_formal_fold_capstone.py",
                 "dccH07": "apoly/defect_correspondence_relation_atlas.py", "kcn-h8": "apoly/kahler_comparison_nerve_promoted_atlas.py"}
        if payload["id"] not in paths: return super().generator(origin, payload)
        path = paths[payload["id"]]
        tree = ast.parse(self.s.text(path)); env = literal_environment(tree)
        p = payload
        if p["id"] == "dffH10":
            r = next(r for r in env["NEW_HIGHER"] if r[0] == p["id"])
            expected = {"id": r[0], "name": r[1], "rank": 16, "incidence": list(r[2]), "status": "proved-or-guarded", "work": 1346}
        elif p["id"] == "dccH07":
            r = next(r for r in env["NEW_HIGHER"] if r[0] == p["id"])
            expected = {"id": r[0], "name": r[1], "rank": 27, "incidence": list(r[2]), "status": r[3], "work": 1517}
        elif p["id"] == "kcn-h8":
            name, keys, rank, status = env["HIGHER_SPECS"][7]
            edge_ids = {x[0]: f"c{436+i}" for i, x in enumerate(env["EDGE_SPECS"])}
            expected = {"id": p["id"], "name": name, "incidence": [edge_ids[k] for k in keys], "rank": rank, "status": status}
        else:
            expected = literal_assignment(tree, "higher_cell", "atlas_payload")
        require(digest(p) == digest(expected), "old higher native full declaration differs")
        sites = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and n.value in (p["id"], p["name"])]
        require(sites, "old higher native declaration site absent")
        return path, tree, [{"line": min(n.lineno for n in sites), "literal_origin_arguments": expected}]


class Tail:
    def __init__(self, rows):
        self.c = CanonicalDeclarations(); self.s = self.c.s; self.canonical = CanonicalTail(rows)
        self.trees = {}; self.envs = {}

    def data(self, path): return self.s.data(path)
    def tree(self, path):
        if path not in self.trees: self.trees[path] = ast.parse(self.s.text(path))
        return self.trees[path]
    def env(self, path, **extra):
        tree = self.tree(path)
        env = literal_environment(tree)
        env.update({"ROOT": "", "__declaration_paths__": True, "__json_source__": self.s.data,
                    "__text_source__": self.s.text, "__declarative_helpers__": {
                        n.name: n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in ("F", "fibre", "grammar_schema_rows")}})
        env.update(extra)
        return env

    def exact_dict(self, path, p, env=None, omit_id=False):
        env = env or self.env(path)
        found = []
        wanted = {k: v for k, v in p.items() if not (omit_id and k == "id")}
        for node in ast.walk(self.tree(path)):
            fields = dict_fields(node)
            if fields is None or not ("id" in fields or omit_id and "input_sorts" in fields): continue
            try: expected = expression(node, env)
            except (ValueError, KeyError, TypeError, IndexError, AttributeError): continue
            if digest(expected) == digest(wanted): found.append(node.lineno)
        require(found, "no exact inspected native dictionary projection: " + path)
        return self.s.ref(path, line=min(found))

    def wrap(self, row, claim, refs, kernel="tail-exact-native-declaration", debt=None):
        p, ref = self.s.selected_occurrence(row)
        if row["stratum"] == "canonical-base": refs += self.c.ancestry(ATLAS, row["collection"], p)
        return {"record_id": row["record_id"], "collection": row["collection"], "stratum": row["stratum"],
                "payload_sha256": row["payload_sha256"], "source_ref": ref, "support_sources": refs,
                "record_role_verified": True, "review_complete": True, "mathematical_claim_verified": False,
                "fresh_mathematical_result": False, "automatic_promotions": 0, "main_adjudication_status": "pending",
                "kernel_id": kernel, "disposition": "reviewed-native-role-with-explicit-receiver-debt", "retained_claim": claim,
                "retained_debt": debt or ["Historical theorem/status remains source attribution, not a newly checked mathematical result.",
                                         "Actual coefficient/domain/branch/orientation/coinput/variance/realization guards remain necessary; no executor or filler supplied."]}

    def adjudicate(self, row):
        p, ref = self.s.selected_occurrence(row); rid = p["id"]; refs = [ref]
        claim = {"native_record": p}; scope = ""
        if row["collection"] == "higher_cells" and row["stratum"] == "canonical-base":
            out = self.canonical.adjudicate(row)
            return {**out, "stratum": row["stratum"], "main_adjudication_status": "pending", "fresh_mathematical_result": False}
        if rid.startswith("T167-"):
            path = "apoly/theory167_publication.py"; source = "theory167-proof-ledger.json"
            rows = self.data(source)["routes"]; hits = [(i, r) for i, r in enumerate(rows) if r["id"] == rid]
            if hits:
                i, operand = hits[0]; refs.append(self.s.ref(source, json_pointer=f"/routes/{i}"))
            else:
                work = int(rid.rsplit("-", 1)[1]); require(9621 <= work <= 9780 and rid == f"T167-RECEIPT-{work}", "not appended final receipt")
                document, slug = self.env(path)["ENTRIES"][work]; evidence = f"evidence/{slug}-v1.json"
                refs += [self.s.ref(f"work-{work}.md"), self.s.ref(evidence)]
                require(self.data(evidence)["work"] == work, "final receipt work mismatch")
                operand = {"id": rid, "kind": "receipt", "status": "receipt-address", "route": [f"Work{work}", evidence],
                           "evidence": evidence, "authority": "machine receipt", "residual": "receipt is not theorem"}
            refs.append(self.exact_dict(path, p, self.env(path, route=operand)))
            claim["source_operand"] = operand
            scope = "Native ledger kind-to-role projection, including explicitly appended last Work receipts; declaration role, not a repeated theorem or receipt check."
        elif rid == "T113:H12:CANONICAL-ATLAS":
            source = "theory113-search-routes.jsonl"; hits = [(i, x) for i, x in enumerate(self.data(source)) if x["id"] == rid]
            require(len(hits) == 1, "H12 source absent")
            i, r = hits[0]; expected = {**r, "role": f"Theory113 reflective {r['query']}", "guards": r["guards"] + ["search metadata non-proof"]}
            require(expected == p, "H12 native projection differs")
            refs += [self.s.ref(source, line=i+1), self.s.ref("apoly/theory113_closure.py", line=102), self.s.ref("apoly/theory113_unification_search.py", line=282)]
            scope = "Explicit H12 root visibility proposal has no base_route; it requests visibility of candidates, not a mathematical producer."
        elif rid.startswith("ATLAS:T127:adapter:"):
            index = int(rid.rsplit(":", 1)[1]); source = "theory127-joint-comparison-panel.json"
            r = self.data(source)["promoted_adapters"][index]
            require(r["name"] in ("morita.cotrace-open", "shadow-coshadow.rho") and p["payload"] == r, "unreviewed adapter operand")
            require(p == {"id": rid, "role": "guarded adapter", "status": "native-promoted-scoped", "authority": "native", "payload": r}, "adapter wrapper differs")
            refs += [self.s.ref(source, json_pointer=f"/promoted_adapters/{index}"), self.s.ref("apoly/theory127_integration.py"), self.s.ref("apoly/theory127_joint_comparison.py")]
            scope = "Morita cotrace under closed-bicategory/coshadow and shadow-coshadow pairing compatibility are source-guarded adapter requests; laboratory labels do not inhabit those categorical hypotheses."
        elif rid in ("P6873", "P6874"):
            source = "theory152-interactions-panel.json"; data = self.data(source)
            r = next(x for x in data["strict"] + data["relaxed"] if "T152Route" + x["name"] == p["name"])
            path = "apoly/theory152_atlas.py"; refs += [self.s.ref(source), self.exact_dict(path, p, self.env(path, row=r), omit_id=True)]
            require(p["arity"] == len(p["input_sorts"]) + 1 and p["semantic_executable"] is False, "not native nonexecuting route-arity defect")
            claim.update(native_operand=r, well_formed_input_arity=False, executable_binding_admissible=False)
            scope = "The factory counts every route step as arity but uses all except the last as coinputs: a malformed executable arity preserved as nonexecuting route history, not repaired retrospectively."
        elif rid in ("P13721", "P13742"):
            path = "apoly/theory173_publication.py"; tree = self.tree(path); fn = next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == "grammar_schema_rows")
            table = ast.literal_eval(next(n.value for n in fn.body if isinstance(n, ast.Return)))
            name, inputs, output, status = next(r for r in table if "T173"+r[0] == p["name"])
            guards = literal_assignment(tree, "guards", "grammar_rows")
            env = self.env(path, name=name, inputs=inputs, output=output, status=status, guards=guards,
                           __receipt_resolver__=lambda w: "evidence/Theory173-combined-integration-synthesis-v1.json" if w == 10776 else None)
            refs += [self.exact_dict(path, p, env, omit_id=True), self.s.ref(p["evidence"])]
            claim["all_uninstantiated_slots"] = [{"slot": i, "sort": x} for i, x in enumerate(inputs)]
            scope = "Native transfer-filler or equivariant-index signature: semantic_executable is a declared flag, not a supplied contraction/transfer or actual Toeplitz/C2 construction."
        elif rid in ("ECF-ACTION-GAP", "CLI-DEFORMATION", "CLI-FLOW", "CLI-PROMOTION"):
            path = "apoly/exact_cotangent_floer_capstone.py" if rid.startswith("ECF") else "apoly/coxeter_lyapunov_incidence_promoted_atlas.py"
            refs.append(self.exact_dict(path, p))
            refs += [self.s.ref(f"work-{w}.md") for w in p["works"]]
            scope = "Exact native literal registration of the named signed-action / character-split / path-cycle Work block; its advertised proof authority is retained but not reproved."
        elif rid.startswith("NCD-CORRECTION-DIFF-"):
            source = "evidence/C5-two-contraction-multiplicative-comparison-v1.json"; i = int(rid.rsplit("-", 1)[1])
            r = self.data(source)["binary_corrections"]["different_inputs"][i-1]
            refs += [self.s.ref(source, json_pointer=f"/binary_corrections/different_inputs/{i-1}"),
                     self.exact_dict("apoly/nonlinear_coefficiented_descent_promoted_atlas.py", p, self.env("apoly/nonlinear_coefficiented_descent_promoted_atlas.py", i=i, x=r))]
            claim["native_input"] = r; scope = "Ordered input address where two chosen contraction corrections differ; endpoint equality does not erase this proof-choice fibre."
        elif rid.startswith("RS-SEARCH-") or rid.startswith("RS-REJECTION-"):
            source = p["evidence"]; data = self.data(source)
            if rid.startswith("RS-SEARCH-"):
                i, r = next((i, x) for i, x in enumerate(data["candidates"]) if "RS-SEARCH-" + x["id"] == rid)
                require(p == {"id": rid, "role": "heuristic-candidate", "status": "search-only", "question": r["question"], "support": r["support"], "evidence": source}, "RS search projection differs")
                pointer = f"/candidates/{i}"; scope = "Frozen relative-strategy candidate support; selected edges and question words supply no handle, limit-vanishing or holonomy theorem."
            else:
                i = int(rid.rsplit("-", 1)[1])-1; r = data["routes"][i]
                require(r["verdict"] == "rejected" and p == {"id": rid, "role": "false-upgrade", "status": "rejected", "claim": r["question"], "evidence": source}, "RS rejection projection differs")
                pointer = f"/routes/{i}"; scope = "Explicit source-rejected strict-relative / first-jet-to-global-holonomy upgrade, with actual source witness retained; not a new universal negative theorem."
            refs += [self.s.ref(source, json_pointer=pointer), self.s.ref("apoly/relative_strategy_global_ingestion.py", line=126)]
            claim["source_operand"] = r
        elif rid == "RH-HELDOUT-H07":
            source = "evidence/Relative-handle-search-native-reveal-v1.json"; data = self.data(source)
            require(data["outcomes"]["H07"] is False and p["witness"] == data["witnesses"]["H07"], "heldout outcome/operand differs")
            refs += [self.s.ref(source, json_pointer="/witnesses/H07"), self.exact_dict("apoly/relative_handle_campaign_close.py", p,
                       self.env("apoly/relative_handle_campaign_close.py", name="H07", value=False, reveal=data))]
            scope = "Named source negative at v1=0 with U2 stabilizer, not a global free-action assertion or new hostile execution."
        elif rid == "CNL-GRADIENT-PROOF-PATH-00006":
            source = p["evidence"]; r = self.data(source)["gradient_routes"][5]
            require(p["witness"] == r and p["nodes"] == ["cnl-p1061"] and p["works"] == [2169], "gradient source operand differs")
            nodes = self.c.nodes; require(nodes["cnl-p1061"]["carrier"] == "ContractionHigherCells", "gradient target carrier differs")
            refs += [self.s.ref(source, json_pointer="/gradient_routes/5"), self.s.ref("apoly/coefficiented_native_lift_promoted_atlas.py", line=388)]
            scope = "Signed monomial quotient and ordered gradient path retained after minimization; chosen contraction history is not canonical or an arbitrary face cancellation."
        else:
            return self.special(row)
        claim["operative_scope"] = scope
        return self.wrap(row, claim, refs)

    def special(self, row):
        p, ref = self.s.selected_occurrence(row); rid = p["id"]; refs = [ref]
        claim = {"native_record": p}; operand = None
        if rid.startswith("rrsj-h-disposition-"):
            source = "evidence/Residual-relift-reflection-theorem-v1.json"; i = int(rid.rsplit("-", 1)[1])
            operand = self.data(source)["dispositions"][i-1]
            refs += [self.s.ref(source, json_pointer=f"/dispositions/{i-1}"),
                     self.exact_dict("apoly/residual_relift_atlas.py", p, self.env("apoly/residual_relift_atlas.py", i=i, row=operand))]
            scope = "Native second-jet or solid-perfectoid disposition with exact two receipt incidences; sourced descent remains an external hypothesis, not a newly supplied descent theorem."
        elif rid == "t142-h-macro-02":
            source = "theory142-relation-panel.json"; operand = self.data(source)["macrofolds"][2]
            refs += [self.s.ref(source, json_pointer="/macrofolds/2"), self.exact_dict("apoly/theory142_integration.py", p,
                     self.env("apoly/theory142_integration.py", i=2, m=operand))]
            scope = "Exact Lie macrofold member count and ordered relation boundary, retaining residuals; lazy folding is not an equivalence or higher filler."
        elif rid == "t155-spherical-wall":
            path = "apoly/theory155_search.py"
            refs += [self.exact_dict(path, {**p, "collection": "nodes"}), self.s.ref("apoly/theory155_atlas.py", line=238)]
            scope = "Finite F2 projective-degeneration search object at the spherical denominator wall; the native overlay removes only its collection key, and feature words do not construct a categorical wall comparison."
        elif rid.startswith("t160-h-"):
            path = "apoly/theory160_publication.py"; env = self.env(path)
            if "-phase-" in rid:
                name, first, last = next(x for x in env["PHASES"] if "t160-h-phase-"+x[0].lower() == rid)
                env.update(name=name, first=first, last=last); operand = [name, first, last]
                scope = "Contiguous named phase receipt boundary, not a construction of fermionic or Lawvere coherence."
            elif "-chart-" in rid:
                i = int(rid.rsplit("-", 1)[1]); source = "theory160-joint-spectral-panel.json"
                operand = self.data(source)["chart"]["faces"][i-1]; env.update(i=i, face=operand)
                refs.append(self.s.ref(source, json_pointer=f"/chart/faces/{i-1}"))
                scope = "Addressed signed chart face: sorted incidence names are a projection; its signed coefficients remain in the source chart and have not been rechecked here."
            else:
                source = "apoly/theory160_assurance.py"; results = self.env(source)["RESULTS"]
                ids = [f"t160-result-{i:02d}-{r[0].lower()}" for i, r in enumerate(results, 1)]
                env.update(result_ids=ids, open_ids=[])
                node = next(n.value for n in ast.walk(self.tree(path)) if isinstance(n, ast.Assign) and any(isinstance(x, ast.Name) and x.id == "interactions" for x in n.targets))
                name, label, incidence = next(x for x in expression(node, env) if "t160-h-"+x[0] == rid)
                env.update(name=name, label=label, incidence=incidence); operand = [results[i] for i in (16,17,18,19,20,21,22)]
                refs.append(self.s.ref(source)); scope = "A2/Weil-Deligne q-port join of seven exact result addresses; this does not identify receiver types or supply a new comparison map."
            refs.append(self.exact_dict(path, p, env))
        elif rid == "t162-e-work-8904":
            source = p["evidence"]; match = re.fullmatch(r"git:([0-9a-f]{40}):(.+)", source)
            require(match is not None, "historical receipt revision missing")
            operand = self.data(source); workpath = f"git:{match[1]}:work-8904.md"; text = self.s.text(workpath)
            require(operand["work"] == 8904 and f"({match[2]})" in text and re.search(r"^# Work 8904\D", text), "historical Work/receipt link mismatch")
            path = "apoly/theory162_publication.py"
            refs += [self.s.ref(source), self.s.ref(workpath), self.exact_dict(path, p, self.env(path, work=8904, rid="t162-work-8904", evidence={8904:source}))]
            scope = "Historical git-revision Work8904 receipt link, not the overwritten current receipt path; this preserves source identity without replaying its receiver theorem."
        elif rid == "t166-h-interaction-03":
            path = "apoly/theory166_publication.py"; source = "apoly/theory166_catalog.py"; results = self.env(source)["RESULTS"]
            env = self.env(path, result_edges=[f"t166-e-result-{i:02d}" for i in range(1, len(results)+1)])
            groups = literal_assignment(self.tree(path), "interactions", "additions")
            name, indices = groups[2]; env.update(i=3, name=name, indices=indices)
            refs += [self.s.ref(source), self.exact_dict(path, p, env)]; operand = [results[i] for i in indices]
            scope = "Apartment/Steinberg/Hecke ordered result-edge join: guarded incidence is retained, with no finite-to-global or representation-to-geometric upgrade."
        elif rid == "t169-cube-observer-authority":
            source = "theory169-homotopy-comparison-panel.json"; operand = self.data(source)["object"]["observer_cube"]
            path = "apoly/theory169_publication.py"
            refs += [self.s.ref(source, json_pointer="/object/observer_cube"), self.exact_dict(path, p, self.env(path, cube=operand))]
            require(p["fiber"]["authority"] == "no-proof-transfer", "observer authority changed")
            scope = "Observer evidence-extraction cube with explicitly no proof transfer; metadata commutation neither inhabits maps nor promotes a client theorem."
        elif rid in ("t184-cell-09", "t184-cell-10", "t184-cell-16"):
            path = "apoly/theory184_publication.py"; index = int(rid.rsplit("-",1)[1]); pair = index-8
            require(pair in (1,2,8), "unallocated counterfactual")
            name=f"counterfactual-{pair}"; incidence=[f"positive-{pair}",f"hostile-{pair}","same ranking","opposite check"]
            refs.append(self.exact_dict(path,p,self.env(path,index=index,name=name,incidence=incidence)))
            operand = {"pair":pair,"incidence":incidence}; scope = "Named positive/hostile counterfactual descriptor; same ranking does not imply same checker outcome, and no new hostile run is claimed."
        elif rid == "t196-cell-morphism-CM07":
            source="theory196-coordinate-morphisms.json"; hits=[(i,r) for i,r in enumerate(self.data(source)["morphisms"]) if r["id"] == "CM07"]
            require(len(hits)==1,"CM07 source ambiguous"); i,operand=hits[0]
            higher=LaterHigher(); higher.s=self.s
            refs += [self.s.ref(source,json_pointer=f"/morphisms/{i}")] + higher.morphism_binding(196,p,operand,Path(row["source_address"]["path"]).parent)
            path="apoly/theory196_publication.py"
            refs.append(self.exact_dict(path,p,self.env(path,m=operand,inc=p["incidence"])))
            scope="Exact CM07 coordinate morphism ID and ordered actual source/target edges; operation names are nonunique and cannot serve as addresses. Coordinate arithmetic does not realize a new geometric Hodge sum."
        elif rid.startswith(("t224-benchmark-", "t226-benchmark-")):
            n=int(rid[1:4]); version=2 if n==224 else 4; source=f"benchmark-clients/manifest-v{version}.json"
            entry=next(x for x in self.data(source)["clients"] if x["path"]==p["carrier"]); spec=self.data(entry["path"])
            require(entry["digest"]==spec["digest"] and spec["client_id"]==p["name"],"frozen benchmark spec identity differs")
            path=f"apoly/theory{n}_publication.py"
            refs += [self.s.ref(source),self.s.ref(entry["path"]),self.exact_dict(path,p,self.env(path,entry=entry,spec=spec,node=rid,nid=rid))]
            operand=spec; scope="Frozen v2/v4 standing-client hard-obligation declaration, not today's mutable benchmark manifest and not a hard-state discharge."
        elif rid == "T229-HALO-BLIND-LIE":
            source=p["evidence"]; operand=self.data(source)
            require(operand["id"]=="blind-lie" and operand["role"]=="blind-sentinel","blind packet identity differs")
            expected={"id":rid,"role":"benchmark-halo","status":"hard-state-open","evidence":source,"route":[operand["id"],operand["role"]],"authority":"manual-advisory","residual":"standing obligations remain open"}
            require(p==expected,"halo native packet projection differs")
            refs += [self.s.ref(source),self.s.ref("apoly/theory229_publication.py",line=327)]
            scope="Actual blind Lie sentinel advisory packet, preserving open standing obligations and no fresh benchmark proof."
        elif rid == "T239-MACRO-03":
            source="theory239-adjudication.json"; search="theory239-search.json"; decision=self.data(source)["macro_adjudications"][2]
            identifier=decision.get("macro_id",decision.get("candidate_id",decision.get("id")))
            operand=next(x for x in self.data(search)["macro_rule_candidates"] if x.get("macro_id",x.get("candidate_id",x.get("id")))==identifier)
            expected={"id":rid,"role":"Hodge-macro-proposal-adjudication","status":decision.get("manual_decision",decision.get("decision","proposal-only")),"evidence":source,"route":[identifier]+[f"{x['first']}->{x['second']}" for x in operand["instances"]],"authority":"proposal","residual":["bounded support only","automatic registration false"]}
            require(p==expected,"macro actual decision/instance projection differs")
            refs += [self.s.ref(source,json_pointer="/macro_adjudications/2"),self.s.ref(search),self.s.ref("apoly/theory239_publication.py",line=560)]
            claim["decision"]=decision; scope="Proposed restricted-cycle/primitive-span/hyperplane macro retains its bounded instance list and explicit no-registration adjudication."
        elif rid == "T240-HALO-02":
            source="theory240-halo.json"; index={x["id"]:{**x,"client":c["client"]} for c in self.data(source)["clients"] for x in c.get("obligations",[])}
            operand=list(index.values())[1]; path="apoly/theory240_publication.py"
            refs += [self.s.ref(source),self.exact_dict(path,p,self.env(path,i=2,row=operand))]
            scope="Selected Hodge halo remaining-native-input record; restricted local replacement does not supply the missing degree-correct global cycle producer."
        elif rid in ("T243-SUCCESSOR-05","T244-SUCCESSOR-04"):
            n=int(rid[1:4]); i=int(rid.rsplit("-",1)[1]); source=f"theory{n}-synthesis.json"; operand=self.data(source)["successor_frontier"][i-1]
            path=f"apoly/theory{n}_publication.py"
            refs += [self.s.ref(source,json_pointer=f"/successor_frontier/{i-1}"),self.exact_dict(path,p,self.env(path,i=i,item=operand,rid=rid))]
            scope="Ranked successor request retaining the identical open target as residual, not an executable construction or filled frontier."
        elif rid == "t249-e-bridge-t248-client-search-t249-client-search":
            path="apoly/theory249_publication.py"; bridges=literal_assignment(self.tree(path),"bridges","atlas_bundle")
            require((p["source"],p["target"]) in bridges,"actual bridge tuple absent")
            source="atlas-deltas/theory248/atlas/nodes.jsonl"; native=self.s.by_id(source,"nodes")
            require(p["source"] in native,"actual parent source absent")
            refs += [native[p["source"]][1],self.exact_dict(path,p,self.env(path,source=p["source"],target=p["target"]))]
            scope="Exact existing parent search client to new search client inheritance edge; its explicit not-identification kind and guard debt block theorem or receiver equality."
        else:
            raise ValueError("individual special schema remains: " + rid)
        claim.update(operative_scope=scope, native_operand=operand)
        return self.wrap(row,claim,refs)


def pending():
    covered = set()
    for name in PACKETS:
        covered.update(json.loads(line)["record_id"] for line in gzip.open(ROOT / f"adjudication/theory258/{name}.jsonl.gz", "rt"))
    return [r for r in selected() if r["record_id"] not in covered and r["collection"] not in ("residual_signatures", "coordinates")]


def run(write=False):
    started = time.monotonic(); rows = pending(); engine = Tail(rows); decisions, exceptions = [], []
    for row in rows:
        try: decisions.append(engine.adjudicate(row))
        except (ValueError, KeyError, TypeError, IndexError, AttributeError, StopIteration, FileNotFoundError) as error:
            exceptions.append({"record_id": row["record_id"], "collection": row["collection"], "reason": str(error), "review_complete": False})
    pins = {}
    for sources in (engine.s, engine.canonical.s):
        require(all(sources.verify_unchanged().values()), "tail source changed")
        pins.update(sources.pins)
    summary = {"schema": "Theory258-bulk-tail-v1", "allocated": len(rows), "supported": len(decisions), "exceptions": exceptions,
               "source_pins": pins, "script_elapsed_seconds": time.monotonic() - started, "automatic_promotions": 0,
               "mathematical_claims_verified": 0, "fresh_mathematical_results": 0}
    if write:
        require(not exceptions, "cannot freeze tail as complete with unresolved individual schemas")
        raw = "".join(json.dumps(r, sort_keys=True) + "\n" for r in decisions).encode()
        install(OUTPUT, gzip.compress(raw, mtime=0))
        summary.update(decision_records=OUTPUT, decision_records_sha256=file_sha(ROOT / OUTPUT),
                       argument_sha256=file_sha(ROOT / "theory258-bulk-tail.md"), code_sha256=file_sha(ROOT / "apoly/theory258_bulk_tail.py"))
        install(SUMMARY, json_data(summary))
    print(json.dumps({k: v for k, v in summary.items() if k != "source_pins"}, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
