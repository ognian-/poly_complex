"""Exact fifth-tranche source exceptions with receiver-local authority limits."""
from __future__ import annotations
import argparse
import ast
from collections import Counter
from datetime import datetime, timezone
import gzip
import json
from pathlib import Path
import re
import time

from theory257_adjudication import ROOT, digest, file_sha, install, json_data
from theory257_role_kernels import require, literal_assignment, DeclaredFields
from theory258_bulk_tail import Tail
from theory258_bulk_native_memory import expression
from theory260_bulk_tail import FourthTail
from theory261_bulk_selection import selected, MANIFEST
from theory261_bulk_review import complete, snapshot, ERRORS, EXCEPTIONS, code_pins

OUT = "adjudication/theory261/bulk-tail-review-v1.jsonl.gz"
SUMMARY = "adjudication/theory261/bulk-tail-summary-v1.json"
REMAINING = "adjudication/theory261/bulk-tail-exceptions-v1.json"
LITERALS = {
    "ECF-CONT": "exact_cotangent_relation_atlas", "ECF-SEARCH": "exact_cotangent_relation_atlas",
    "CCP-BASIS": "canonical_comparison_relation_atlas", "CCP-SYNTH": "canonical_comparison_relation_atlas",
    "SEG-REFLECTION-PROMOTION": "stratified_extension_promoted_atlas", "CLI-COXETER": "coxeter_lyapunov_incidence_promoted_atlas",
    "rjpH02": "response_jet_forest_feedback", "t120-h-final-closure": "theory120_capstone",
    "t121-h-final-closure": "theory121_capstone", "t140-h-Ext-Chow": "theory140_integration"}


class FifthTail(Tail):
    boundary = FourthTail.boundary

    def __init__(self, rows):
        super().__init__([])
        self.ids = {r["record_id"] for r in rows}

    def row_at(self, path, field, predicate):
        hits = [(i, r) for i, r in enumerate(self.data(path)[field]) if predicate(r)]
        require(len(hits) == 1, "native operand is absent or ambiguous")
        i, value = hits[0]
        return value, self.s.ref(path, json_pointer=f"/{field}/{i}")

    def adjudicate(self, row):
        require(row["record_id"] in self.ids, "outside individually frozen fifth-tranche tail")
        p, occurrence = self.s.selected_occurrence(row)
        rid, refs, operand, extra = p["id"], [occurrence], None, {}
        if rid in LITERALS:
            path = "apoly/" + LITERALS[rid] + ".py"
            refs.append(self.exact_dict(path, p))
            for work in p.get("works", []):
                wp = f"work-{work}.md"
                require(re.search(rf"^#\s*Work\s+{work}\b", self.s.text(wp), re.M), "native Work header differs")
                refs.append(self.s.ref(wp))
            scope = "Exact native Work-block or ordered boundary declaration; inherited continuation, open-prism, proof-history and receiver guards remain; no theorem or filler reconstructed."
        elif rid in {"sorH02", "sorH10", "dffH05", "eppH15"}:
            stem = {"sor": "singular_oriented_grove_relation_atlas", "dff": "derived_formal_fold_atlas_grammar",
                    "epp": "equivariant_painted_prism_relation_atlas"}[rid[:3]]
            path = "apoly/" + stem + ".py"
            assignment = next(n for n in self.tree(path).body if isinstance(n, ast.Assign)
                              and any(isinstance(t, ast.Name) and t.id == "NEW_HIGHER" for t in n.targets))
            table = expression(assignment.value, self.env(path))
            operand = next(x for x in table if x[0] == rid)
            if rid.startswith("dff"):
                i, n, inc = operand
                env = self.env(path, i=i, n=n, inc=inc)
            else:
                identifier, name, incidence, *status = operand
                env = self.env(path, identifier=identifier, name=name, incidence=incidence)
                if status:
                    env["status"] = status[0]
            refs.append(self.exact_dict(path, p, env))
            scope = {"sorH02": "Silent base-locus resolution boundary retains visible/silent and singular guards; no unguarded resolution map supplied.",
                     "sorH10": "Valued Fisher flag/volume boundary retains coefficient, valuation and metric receiver differences.",
                     "dffH05": "Tor/Fitting history ladder retains derived and presentation data; support does not recover them.",
                     "eppH15": "Exact ordered edges82..95 of five-domain prospective/native review; no new experiment, automatic promotion or filled analytic horn."}[rid]
        elif rid in {"eppH19", "eppH20"}:
            path = "apoly/equivariant_painted_prism_capstone.py"
            fn = next(n for n in self.tree(path).body if isinstance(n, ast.FunctionDef) and n.name == "atlas_payload")
            value = next(n.value for n in fn.body if isinstance(n, ast.Assign)
                         and any(isinstance(t, ast.Name) and t.id == "new_edges" for t in n.targets))
            require(all(isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "edge" for n in value.elts), "native edge constructor changed")
            operands = [ast.literal_eval(n.args[0]) for n in value.elts]
            require(operands == list(range(1, 11)), "capstone edge order changed")
            operand = {"edge_indices": operands, "selected_slice": [0, 8] if rid == "eppH19" else [8, 10]}
            refs.append(self.exact_dict(path, p, self.env(path, new_edges=[{"id": f"eppP{i:02d}"} for i in operands])))
            scope = "Exact first-eight/last-two capstone grouping; PA-LIN/PA-NL/PA-Z2, DET5 and SEC-DM/SEC-MF native debts remain, despite reconstruction/publication labels."
        elif rid in {"ac-h8", "ac-h10", "ac-h12"}:
            path = "apoly/admissibility_curvature_promoted_atlas.py"
            env = self.env(path)
            k = int(rid.split("h")[1]) - 1
            n, inc, r, st = env["HIGHER"][k]
            operand = [n, inc, r, st]
            env.update(k=k, n=n, inc=inc, r=r, st=st)
            refs.append(self.exact_dict(path, p, env))
            scope = {"ac-h8": "EML arithmetic-cover carry is retained with deck/branch guards, not erased by a local-system label.",
                     "ac-h10": "Binary grove Fano/F7-star excluded-minor frontiers remain two explicit obstructions; no general grove realization follows.",
                     "ac-h12": "Guarded contravariant dual-witness transport keeps positivity distinct from annihilation; native adjoint-request is not an automatic adapter."}[rid]
        elif rid in {"kcn-h5", "kcn-h11"}:
            path = "apoly/kahler_comparison_nerve_promoted_atlas.py"
            env = self.env(path)
            index = int(rid.split("h")[1]) - 1
            name, keys, rank, status = env["HIGHER_SPECS"][index]
            operand = [name, keys, rank, status]
            env.update(index=index, name=name, keys=keys, rank=rank, status=status,
                       edge_id={x[0]: f"c{436+i}" for i, x in enumerate(env["EDGE_SPECS"])})
            refs.append(self.exact_dict(path, p, env))
            scope = "Guarded pro-C-star comparison of actual seminorm/completion receivers." if rid == "kcn-h5" else "Apartment-change transport remains an open one-edge frontier, not a global gluing theorem."
        elif rid == "t142-h-macro-03":
            source, path = "theory142-relation-panel.json", "apoly/theory142_integration.py"
            operand = self.data(source)["macrofolds"][3]
            refs += [self.s.ref(source, json_pointer="/macrofolds/3"), self.exact_dict(path, p, self.env(path, i=3, m=operand))]
            scope = "Hodge macrofold retains actual members and ordered boundary edges; lazy residual-preserving grouping is not a Hodge cycle or higher filler."
        elif rid == "ATLAS:T127:lean:022":
            source, path = "evidence/Theory127-formal-hostile-assurance-v1.json", "apoly/theory127_integration.py"
            name = self.data(source)["formal_statements"][22]
            require(name == "square_zero_from_one_way_arrows", "formal slot changed")
            refs += [self.s.ref(source, json_pointer="/formal_statements/22"), self.exact_dict(path, p, self.env(path, index=22, name=name))]
            lean = "env-lean/EnvLean/Theory127Core.lean"
            statement = "theorem square_zero_from_one_way_arrows (evenToOdd oddToEven : ℕ)\n    (h : oddToEven = 0) : evenToOdd * oddToEven = 0 := by simp [h]"
            require(statement in self.s.text(lean), "actual Lean statement differs")
            refs.append(self.s.ref(lean, line=59, end_line=60))
            operand = {"actual_formal_statement": statement}
            scope = "Natural-number multiplication by zero under an explicit zero hypothesis; not a categorical square-zero theorem. No Lean build replayed."
        elif rid == "P6234":
            source, path, native = "theory149-interaction-calculus-panel.json", "apoly/theory149_atlas.py", "apoly/typed_interactions.py"
            operand, source_ref = self.row_at(source, "rules", lambda r: r["name"] == "IntervalPropagate")
            calls = [n for n in ast.walk(self.tree(native)) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name)
                     and n.func.id == "rule" and n.args and isinstance(n.args[0], ast.Constant) and n.args[0].value == "IntervalPropagate"]
            require(len(calls) == 1 and [ast.literal_eval(x) for x in calls[0].args] ==
                    ["IntervalPropagate", ("IntervalObject", "Map"), "IntervalObject", ("directed-rounding",), "creates-width-residual"], "native interval signature differs")
            refs += [source_ref, self.s.ref(native, line=calls[0].lineno), self.exact_dict(path, p, self.env(path, rule=DeclaredFields(operand)), omit_id=True)]
            extra["all_uninstantiated_slots"] = [{"slot": i, "sort": x} for i, x in enumerate(p["input_sorts"])]
            scope = "Directed-rounding interval propagation signature only; native apply stores witness/discharge strings and compares preserved fibres to first input, not verified evaluation."
        elif rid in {"P6878", "P6885"}:
            source, path = "theory152-interactions-panel.json", "apoly/theory152_atlas.py"
            data = self.data(source)
            matches = [x for x in data["strict"] + data["relaxed"] if "T152Route" + x["name"] == p["name"]]
            require(len(matches) == 1, "native route ambiguous")
            operand = matches[0]
            refs += [self.s.ref(source), self.exact_dict(path, p, self.env(path, row=operand), omit_id=True)]
            require(p["arity"] == len(p["input_sorts"]) + 1 and p["semantic_executable"] is False, "nonexecuting native arity defect changed")
            extra.update(well_formed_input_arity=False, executable_binding_admissible=False)
            scope = "Native route arity counts output among three steps but declares two inputs: archival role retained, executable binding forbidden; root datum/level/Frobenius/monodromy debts unchanged."
        elif rid in {"P13728", "P13733", "P13738"}:
            path = "apoly/theory173_publication.py"
            fn = next(n for n in self.tree(path).body if isinstance(n, ast.FunctionDef) and n.name == "grammar_schema_rows")
            table = ast.literal_eval(next(n.value for n in fn.body if isinstance(n, ast.Return)))
            operand = next(r for r in table if "T173" + r[0] == p["name"])
            name, inputs, output, status = operand
            guards = literal_assignment(self.tree(path), "guards", "grammar_rows")
            env = self.env(path, name=name, inputs=inputs, output=output, status=status, guards=guards,
                           __receipt_resolver__=lambda w: "evidence/Theory173-combined-integration-synthesis-v1.json" if w == 10776 else None)
            refs += [self.exact_dict(path, p, env, omit_id=True), self.s.ref(p["evidence"])]
            extra["all_uninstantiated_slots"] = [{"slot": i, "sort": x} for i, x in enumerate(inputs)]
            scope = "Spencer totalization, root-addressed facet or opposite-Rees signature with exact ordered coinputs; semantic-executable is a declaration, not supplied native inputs or executor."
        elif rid in {"t155-h-lower", "t155-threepoint"}:
            path, publisher = "apoly/theory155_search.py", "apoly/theory155_atlas.py"
            refs.append(self.exact_dict(path, {**p, "collection": row["collection"]}))
            require('collection = copy.pop("collection")' in self.s.text(publisher) and 'collections[collection].append(copy)' in self.s.text(publisher), "overlay publication changed")
            refs.append(self.s.ref(publisher, line=237))
            scope = "Exact lower-horn/finite-root-cover overlay; distinct parity/cubic/affine/metric/winding receivers and stronger monoidal/derived comparison debts remain."
        elif rid in {"t158s-h-eliminate", "t158s-h-chow", "t158-h-response"}:
            supplemental = rid.startswith("t158s")
            source = "theory158-supplement-reflection-panel.json" if supplemental else "theory158-reflection-panel.json"
            field = "overlay" if supplemental else "base_overlay"
            operand, source_ref = self.row_at(source, field, lambda r: r["id"] == rid)
            expected = {k: v for k, v in operand.items() if k != "collection"}
            expected.setdefault("evidence", "evidence/Theory158-supplement-reflection-v1.json" if supplemental else "evidence/Theory158-reflection-theorem-v1.json")
            require(expected == p and p["fiber"]["authority"] == "heuristic-only", "actual proposal overlay differs")
            publisher = "apoly/theory158_supplement_atlas.py" if supplemental else "apoly/theory158_atlas.py"
            text = self.s.text(publisher)
            require('collection = item.pop("collection")' in text and 'item.setdefault("evidence", evidence[' in text and 'out[collection].append(item)' in text, "overlay copy/default operation differs")
            refs += [source_ref, self.s.ref(publisher), self.s.ref(p["evidence"])]
            scope = "Exact heuristic-only response/elimination/chain-to-Chow horn with actual ordered inputs; no filler, integral comparison or geometric cycle producer."
        elif rid == "t160-h-benchmark-horns":
            path = "apoly/theory160_publication.py"
            native_path = "apoly/theory160_assurance.py"
            native = self.env(native_path)["OPEN"]
            require("from theory160_assurance import ALTERNATIVES, OPEN, RESULTS, chain, receipt" in self.s.text(path), "native OPEN import differs")
            open_ids = [f"t160-open-{i:02d}-{r[0].lower()}" for i, r in enumerate(native, 1)]
            operand = native[9:14]
            env = self.env(path, name="benchmark-horns", label="five standing benchmark horn cell", incidence=open_ids[9:14])
            refs += [self.s.ref(native_path, anchor="OPEN slots10..14"), self.exact_dict(path, p, env)]
            scope = "Five historical OPEN slots10..14, not today's four-client halo. Complete missing-input tuples retained; no hard obligation discharge."
        elif rid.startswith("t168-h-interaction-"):
            source, path = "theory168-interaction-matrix.json", "apoly/theory168_publication.py"
            operand, source_ref = self.row_at(source, "rows", lambda r: "t168-h-interaction-" + r["source"] + "-" + r["target"] == rid)
            nid = "t168-interaction-" + operand["source"] + "-" + operand["target"]
            refs += [source_ref, self.exact_dict(path, p, self.env(path, row=operand, nid=nid))]
            scope = "Actual finite source matrix interaction row and both lane incidences; native/typed-proposal statuses do not identify receivers or supply universal naturality."
        elif rid.startswith("t168-nerve-cube-"):
            source, path = "theory168-naturality-comparison-nerve.json", "apoly/theory168_publication.py"
            operand, source_ref = self.row_at(source, "filled_squares", lambda r: "t168-nerve-" + r["id"] == rid)
            refs += [source_ref, self.exact_dict(path, p, self.env(path, item=operand))]
            scope = "Actual finite filled-square source row and ordered cube-face boundary; no arbitrary derived or geometric naturality theorem is inferred."
        elif rid in {"t225-e-benchmark-2", "t225-benchmark-categorical-kahler", "t226-e-benchmark-2"}:
            n = int(rid[1:4]); version = n - 222
            source, path = f"benchmark-clients/manifest-v{version}.json", f"apoly/theory{n}_publication.py"
            entry = self.data(source)["clients"][1]
            operand = self.data(entry["path"])
            require(entry["client_id"] == "categorical-kahler" and entry["digest"] == operand["digest"], "immutable native benchmark spec differs")
            node = f"t{n}-benchmark-categorical-kahler"
            refs += [self.s.ref(source, json_pointer="/clients/1"), self.s.ref(entry["path"]),
                     self.exact_dict(path, p, self.env(path, index=2, entry=entry, spec=operand, slug="categorical-kahler", node=node, nid=node))]
            scope = "Immutable v3/v4 categorical-Kahler spec/hard-obligation list and halo membership; reflects label is not proof reflection and no benchmark is discharged."
        elif rid == "T229-HALO-BLIND-SUMMARY":
            source = p["evidence"]
            operand = self.data(source)
            require(p == {"id": rid, "role": "benchmark-halo", "status": "hard-state-open", "evidence": source,
                          "route": [operand["id"], operand["role"]], "authority": "manual-advisory", "residual": "standing obligations remain open"}, "historical blind summary projection differs")
            refs += [self.s.ref(source), self.s.ref("apoly/theory229_publication.py", line=326)]
            scope = "Historical manual-advisory blind-summary, not a fresh blind sentinel, benchmark discharge or independent mathematical test."
        elif rid == "t249-e-bridge-t248-client-db-t249-client-db":
            path = "apoly/theory249_publication.py"
            require((p["source"], p["target"]) in literal_assignment(self.tree(path), "bridges", "atlas_bundle"), "native bridge tuple absent")
            native, source_ref = self.s.by_id("atlas-deltas/theory248/atlas/nodes.jsonl", "nodes")[p["source"]]
            operand = native
            refs += [source_ref, self.exact_dict(path, p, self.env(path, source=p["source"], target=p["target"]))]
            scope = "Typed DB client inheritance is not identification; relative DB two-cell is not full mixed-complex map and all native realization/branch/deck guards remain."
        elif rid in {"NCD-MC-ORBIT-2", "NCD-MC-ORBIT-3"}:
            source, path = "evidence/Nonlinear-coefficiented-descent-independent-reconstruction-v1.json", "apoly/nonlinear_coefficiented_descent_promoted_atlas.py"
            i = int(rid.rsplit("-", 1)[1])
            operand = self.data(source)["R1_MC_gauge"]["orbits"][i-1]
            refs += [self.s.ref(source, json_pointer=f"/R1_MC_gauge/orbits/{i-1}"), self.exact_dict(path, p, self.env(path, i=i, x=operand))]
            extra["native_gauge_orbit_checker_replayed"] = False
            scope = "Exact saved F5-axis orbit list and archival projection only; old finite gauge-action proof is deliberately not replayed or counted anew."
        elif rid in {"RH-HELDOUT-H04", "RH-HELDOUT-H08"}:
            source, path = "evidence/Relative-handle-search-native-reveal-v1.json", "apoly/relative_handle_campaign_close.py"
            reveal = self.data(source); name = rid.removeprefix("RH-HELDOUT-")
            operand = {"outcome": reveal["outcomes"][name], "witness": reveal["witnesses"][name]}
            refs += [self.s.ref(source, json_pointer=f"/witnesses/{name}"), self.exact_dict(path, p, self.env(path, name=name, value=operand["outcome"], reveal=reveal))]
            scope = "Archived negative reveal: equal generator traces retain orbit-size2/4 separation; displayed support sizes1..12 retain nonuniform support. No fresh predictive test or unbounded theorem."
        elif rid.startswith("RPD-HELDOUT-"):
            freeze_path, native_path, path = "evidence/Relative-composition-heldout-freeze-v1.json", "evidence/Relative-composition-native-checker-v1.json", "apoly/relative_presentation_descent_close.py"
            freeze, native = self.data(freeze_path), self.data(native_path)
            matches = [(i, r) for i, r in enumerate(freeze["heldouts"], 1) if "RPD-HELDOUT-" + r["id"] == rid]
            require(len(matches) == 1, "native heldout question ambiguous")
            i, question = matches[0]
            operand = {"question": question, "verdict": native["heldout_verdicts"][f"H{i}"]}
            refs += [self.s.ref(freeze_path, json_pointer=f"/heldouts/{i-1}"), self.s.ref(native_path, json_pointer=f"/heldout_verdicts/H{i}"),
                     self.exact_dict(path, p, self.env(path, i=i, row=question, native=native))]
            scope = "Exact frozen composition/base-change/support/AttachRelift question and native verdict; ordered operations and retained Tor/attachment residuals are not interchangeable or universally executable."
        elif rid == "RRSJ-HELDOUT-RH2-ledger-retention":
            freeze_path, search_path, path = "evidence/Residual-relift-reflection-prospective-freeze-v1.json", "evidence/Residual-relift-heldout-higher-search-v1.json", "apoly/residual_relift_atlas.py"
            question, source_ref = self.row_at(freeze_path, "heldouts", lambda r: "RRSJ-HELDOUT-" + r["id"] == rid)
            search = self.data(search_path)
            operand = {"question": question, "hit": search["heldout_hits"][question["id"]]}
            refs += [source_ref, self.s.ref(search_path), self.exact_dict(path, p, self.env(path, row=question, search=search))]
            scope = "Frozen RH2 ledger-retention query and search-visible outcome; erased sidecars remain residual debt, not a newly constructed native relift."
        elif rid in {"TOK-NEW-THEOREM-00001", "TOK-NEW-THEOREM-00004"}:
            path = "apoly/toric_observer_kan_promoted_atlas.py"
            loops = [n for n in ast.walk(self.tree(path)) if isinstance(n, ast.For) and isinstance(n.target, ast.Name)
                     and n.target.id == "name" and isinstance(n.iter, ast.Tuple)
                     and any(isinstance(e, ast.Constant) and e.value == "ToricMorphismLiftPolyhedron" for e in n.iter.elts)]
            require(len(loops) == 1, "native theorem loop ambiguous")
            names = ast.literal_eval(loops[0].iter); i = int(rid.rsplit("-", 1)[1]); name = names[i-1]
            calls = [n for n in ast.walk(loops[0]) if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "route"]
            require(len(calls) == 1 and [ast.literal_eval(x) for x in calls[0].args[:3]] ==
                    ["new-theorem", "score-free-independently-promoted", (2145, 2146)], "native theorem role differs")
            require(self.c.nodes[p["nodes"][0]]["carrier"] == name and p["nodes"][1] == "tok-P1025", "actual theorem carrier differs")
            expected = {"id": rid, "role": "new-theorem", "status": "score-free-independently-promoted", "works": [2145, 2146],
                        "evidence": "evidence/Toric-observer-Kan-independent-reconstruction-v1.json", "witness": name, "nodes": p["nodes"]}
            require(p == expected, "complete theorem-address record differs")
            operand = {"native_loop_names": names, "index_one_based": i, "carrier": self.c.nodes[p["nodes"][0]]}
            refs += [self.s.ref(path, line=loops[0].lineno), self.s.ref(p["evidence"])]
            scope = "Actual first/fourth theorem-address loop entry: toric lift-polyhedron or GKZ covariance residual; full source theorem hypotheses remain, not a new arbitrary geometric receiver."
        else:
            raise ValueError("individual source reading not implemented: " + rid)
        claim = {"native_record": p, "native_operand": operand, "operative_scope": scope, **extra}
        if row["collection"] == "higher_cells":
            claim["actual_boundary_roles"] = self.boundary(row, p)
        return complete(row, self.wrap(row, claim, refs, kernel="Theory261-individually-bound-source-tail"), "FifthTail")


def run(write=False):
    start, clock = time.monotonic(), datetime.now(timezone.utc).isoformat()
    ids = {r["record_id"] for r in json.loads((ROOT / EXCEPTIONS).read_text())["records"]}
    rows = [r for r in selected() if r["record_id"] in ids]
    engine, output, errors = FifthTail(rows), [], []
    for row in rows:
        try:
            output.append(engine.adjudicate(row))
        except ERRORS as error:
            errors.append({"record_id": row["record_id"], "reason": str(error), "selected_payload": row["payload"]})
    pins = {}; snapshot(pins, engine.s)
    summary = {"schema": "Theory261-individual-tail-v1", "allocated": len(rows), "completed": len(output), "exceptions": errors,
               "by_collection": dict(Counter(r["collection"] for r in output)), "source_pins": pins,
               "input_exception_sha256": file_sha(ROOT / EXCEPTIONS), "selection_manifest_sha256": file_sha(ROOT / MANIFEST),
               "started_utc": clock, "finished_utc": datetime.now(timezone.utc).isoformat(), "script_elapsed_seconds": time.monotonic()-start,
               "mathematical_claims_verified": 0, "fresh_mathematical_results": 0, "automatic_promotions": 0,
               "code_pins": code_pins(), "argument_pins": {"theory261-bulk-tail.md": file_sha(ROOT / "theory261-bulk-tail.md")},
               "main_adjudication_status": "pending"}
    summary["code_pins"]["apoly/theory261_bulk_tail.py"] = file_sha(ROOT / "apoly/theory261_bulk_tail.py")
    if write:
        install(OUT, gzip.compress("".join(json.dumps(r, sort_keys=True)+"\n" for r in output).encode(), mtime=0))
        install(REMAINING, json_data({"schema": "Theory261-tail-exceptions-v1", "records": errors, "automatic_promotions": 0}))
        summary.update(decision_records=OUT, decision_records_sha256=file_sha(ROOT / OUT),
                       exception_records=REMAINING, exception_records_sha256=file_sha(ROOT / REMAINING))
        install(SUMMARY, json_data(summary))
    print(json.dumps({k: v for k, v in summary.items() if not k.endswith("pins")}, indent=2))
    return output, errors, summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
