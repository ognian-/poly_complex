"""Freeze the advisory sentinel; no atlas, grammar, or benchmark mutation."""
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent

def pin(path):
    path = Path(path)
    data = (ROOT / path).read_bytes()
    return {"path": str(path), "bytes": len(data), "sha256": sha256(data).hexdigest()}

def spec(client):
    return json.loads((ROOT/f"benchmark-clients/{client}-v31.json").read_text())

def obligations(client, missing):
    s = spec(client)
    return [{**o, "blind_status": "unchanged-open", "missing_producer": missing[o["id"]],
             "native_sort_probe": {"trace": "native-interface-trace-v1.json", "obligation_id": o["id"]}} for o in s["hard_obligations"]]

lie_missing = {
    "LIE-EQUIVARIANT-CHAIN-MAP": "An original receiver-bound chain map preserving incidence, augmentation, coefficient module and EVERY registered lattice action. The 24-element parabolic contraction supplies only the finite closed star.",
    "LIE-MEASURABLE-BOUNDARY-MAP": "A named boundary measurable space and actual almost-everywhere equivariant map with the required action and measure class.",
    "LIE-APARTMENT-GLOBALIZATION": "Compatible panel overlap and opposition fillers on the declared full building, including action/stabilizer and extended framing data.",
    "LIE-COVOLUME-ARITHMETICITY": "A global receiver satisfying the actual lattice, local-field and covolume hypotheses and the theorem's rigidity realization; a local Cartan or rational-flag calculation is insufficient."
}
cond_missing = {
    "COND-FINITE-FREE-COMPARISON": "The named original comparison on its finite-free generating class, with the original source and target identified. Existing crystalline/CM finite receivers do not identify an unspecified original-poly receiver.",
    "COND-SOLID-BASE-CHANGE": "A continuous comparison for the stated original coefficient ring, completed tensor and solid receiver. Finite A_n=W_n(O_C3^flat) results retain their topology, Tate/period inputs and target twists.",
    "COND-TENSOR-LIMIT-EXCHANGE": "The specified analytic Ainf ring and completion functor, then an exact comparison with compatible finite Witt layers under named coefficient hypotheses. An unrestricted exchange is refuted on the retained CM inclusion tower.",
    "COND-PERFECTOID-REALIZATION": "An actual original perfectoid tower/site and effective descent with all coherent transitions and original receiver maps. Continuous finite-layer G_Q3 actions alone do not supply this global section."
}

lie = {
    "client_id": "discrete-lie", "spec": pin("benchmark-clients/discrete-lie-v31.json"),
    "baseline_client_digest": spec("discrete-lie")["digest"],
    "obligations": obligations("discrete-lie", lie_missing),
    "guards": spec("discrete-lie")["type_guards"],
    "partial_constructions": [
        {"record": "t386-sl3-actual-coefficient-module-and-arithmetic-valued-functor",
         "authority": "Existing independently reconstructed written and exact computational result; no fresh replay or formal-kernel claim.",
         "receiver": "Closed star of Z_2^3 in SL3(Q2): 15 vertices, 35 edges, 21 triangles; first-column parabolic of SL3(F2), order 24; GL2(F2) sign.",
         "construction": "h adjoins the apex and dh+hd=Id-section*augmentation. Its equivariance lets the contraction descend to signed coinvariants, yielding H0=R/(2) and higher homology zero.",
         "exact_boundary": "For R=Z/14 the actual H0 is Z/2 and multiplication by 7 is identity. The old abstract cyclic Z/14 multiplication-by-7 kernel is a different receiver. Restricted rational cocharacter diag(z,z^-1,1), z=2^n, supplies a Q2 lattice specialization; it supplies no C-to-Q2 embedding.",
         "remaining": "Full building, measurable boundary, global stabilizer coherence, integral projector at 7 and original complex-to-arithmetic producer remain absent."},
        {"record": "t381-SL3-index7-rational-flag-building",
         "construction": "Rational g^-1 line-plane flag map for g=diag(2,1,1), equivariant on H=SL3Z intersect g SL3Z g^-1 under conjugation.",
         "remaining": "Extended apartments/framing/scaled rays and original Work2-to-arithmetic group identification; a coarse quotient is not certified as a seven-sheeted cover."},
        {"record": "t386-weight11-full-kernel-and-complete-moore-boundary-image",
         "construction": "Integral rank-942 matching kernel and complete allowed Moore boundary image in the pinned weight-11 attached Lie model.",
         "remaining": "No geometric building chain map, all-weight resolution, completion or BCH convergence. Algebraic Lie naming is not a discrete-Lie client type binding."}
    ],
    "hypothesis": "A retained-action map from overlapping finite stars could become a useful partial global comparison only after compatible stabilizers and overlap/opposition data are produced.",
    "falsifiers_and_hostiles": [
        "A map passes one apex/star but fails a translated overlap or opposition square.",
        "A bare quotient erases stabilizers or extends the parabolic sign to an unprovided full-group character.",
        "An abstract multiplication-by-7 kernel is asserted for the actual Z/2 signed-star homology.",
        "Spectral/Cartan control is used without the stated arithmetic or global-map hypotheses."
    ],
    "deep_attack": {"performed": False, "fresh_structural_trigger": False,
                    "existing_partial_is_trigger_for_global_discharge": False,
                    "reactivate_on": "A new retained-action overlap/opposition filler, named measurable boundary map, or original coefficient-correct arithmetic receiver map; not lexical similarity or the existing star replay."},
    "blind_delta": "unchanged-open; baseline useful partials retained; no benchmark promotion"
}

cond = {
    "client_id": "condensed-perfectoid", "spec": pin("benchmark-clients/condensed-perfectoid-v31.json"),
    "baseline_client_digest": spec("condensed-perfectoid")["digest"],
    "obligations": obligations("condensed-perfectoid", cond_missing),
    "guards": spec("condensed-perfectoid")["type_guards"],
    "partial_constructions": [
        {"record": "t381-projective-Nygaard-iteration-solid-perfect-exchange",
         "authority": "Existing independently reconstructed source-dependent written result with finite controls.",
         "construction": "After the named crystalline specialization, uniform p-adic contraction computes the fixed-dimension/cut iteration limit in solid W-modules; finite-perfect solid coefficients commute with it by dualizability.",
         "separator": "W[1/p] separates unrestricted coefficients.",
         "remaining": "The before-specialization Ainf comparison, actual nonsplit/original-poly receiver and perfectoid descent remain distinct."},
        {"record": "t386-CM-solid-Witt-layer-comparison",
         "authority": "Existing independently reconstructed receiver-local written mathematics, separate finite computational evidence; callable t386-cm-witt2 is not an infinite solid proof.",
         "receiver": "R=O_C3^flat with valuation topology, k=R/m, finite n, A_n=W_n(R), W_n(k) discrete, actual CM inclusion tower and nonzero-mod-3 period lifts.",
         "construction": "M_n=ker(A_n->W_n(k)) is the filtered union of principal free solid modules [d]A_n, flat by compact-family factorization. It annihilates B_n, and the zero transition scalars give M_n tensor^solid B_n=0. Derived residue tensor of the Roos complex K_n has H0=W_n(k)^2 and H1=B_n.",
         "exact_obstruction": "B_n has n nonzero Q_top layers. The derived inverse limit of the specialized finite stages is zero, so the comparison cone has H^-1=W_n(k)^2 and H0=B_n. With original odd elliptic shift, cone degrees become 0 and 1.",
         "remaining": "Identify the particular analytic Ainf ring/completion and its completed tensor; finite n cannot be silently replaced by infinite completion, and the original poly/CM arrow remains unconstructed."},
        {"record": "t386-CM-full-Galois-solid-Witt-comparison",
         "construction": "Inherited actual geometric G_Q3 action continuously descends to each finite solid Witt source, defect and specialization comparison; both cosets and inverse cohomological character are retained.",
         "guards": ["Retained geometric Tate basis and periods are premises.", "Use corrected v2 divided-target twist phi(g(xi)/xi)^r.", "The chosen outside lift is not asserted order two; its Tate image squares to minus identity.", "Witt-coordinate injectivity identifies finite-free entries; faithful flatness is not asserted."],
         "remaining": "Continuous finite descent is not a perfectoid ComparisonNerve or analytic completed-tensor producer."}
    ],
    "hypothesis": "A chosen analytic Ainf completion may admit a comparison with the compatible finite solid Witt layers; any such proposal must retain the nonzero defect or explain exactly which changed completion/guard removes it.",
    "falsifiers_and_hostiles": [
        "Identify M_n with the nilpotent ideal (3), or W_n(k) with k; multiplication by 3 over Z/9 has nonzero kernel and is not a two-term free resolution of F3.",
        "Infer infinite-rank tensor/product exchange from finite-free stages without finite-perfect/continuity hypotheses.",
        "Drop B_n, either cohomological position, the original odd shift, or the topology on compact sections.",
        "Use the untransported target factor (g(xi)/xi)^r rather than phi(g(xi)/xi)^r.",
        "Treat finite-layer action or a descent cocycle as effective original perfectoid gluing."
    ],
    "deep_attack": {"performed": False, "fresh_structural_trigger": False,
                    "existing_structural_trigger": "The finite solid CM comparison's exact nonzero cone sharpens the completion problem and justifies a focused receiver-construction attempt, once the particular analytic completion is named.",
                    "reactivate_on": "A supplied analytic Ainf completion with a geometric comparison, new coefficient-perfectness/continuity control, or an actual original perfectoid descent producer. Merely rerunning the finite Witt checker is not a new trigger."},
    "blind_delta": "unchanged-open; existing positive finite-perfect exchange and exact finite-Witt failure retain their separate receivers"
}

trace_files = ["search-trace-v1.json", "exact-address-trace-v1.json", "native-interface-trace-v1.json"]
for name in trace_files:
    assert (OUT/name).is_file(), name
native = json.loads((OUT/"native-interface-trace-v1.json").read_text())
packet = {
    "schema": "Theory387BlindArithmeticAdvisory-v1", "campaign": "Theory387", "role": "fresh-blind-paired-client-sentinel",
    "baseline_commit": "41e7f581721a6115b1001485f7c8d9141022e03d",
    "automatic_promotions": 0, "authority": "advisory-only; root performs receiver-local adjudication",
    "visibility": {"allowed": "Pinned current Theory386 atlas, native Theory368 data, existing client v31 specifications and repository operator/protocol documents.",
                   "excluded": ["next-campaign-after-theory386.md", "planning/after-theory386", "campaign-code/theory386/successor-prep", "other Theory387 contents", "new corpus suggestions"],
                   "manual_caveat": "The required search-manual.md contains an unopened-successor inventory count in its final paragraph. No successor artifact or proposed conclusion was opened or used; the count has no role in this packet.",
                   "new_corpus_reads": 0},
    "scope": "Cheap blind sentinel for the eight exact standing obligations; identify useful baseline partials, missing original producers, guard failures and conditional reopening.",
    "success_criteria": ["Every obligation has an exact expected type and retained discharge test.", "Queries and outputs are frozen with configuration/source pins.", "Written scoped results, separately callable checkers and native producers remain distinguished."],
    "non_claims": ["No benchmark discharge, atlas/grammar mutation, general mathematical impossibility, original receiver inference, or fresh theorem certification.", "No old computation replay was run merely to trust it. Qualified evidence-pin verification is search admission, not re-proving its mathematics."],
    "search_bounds": {"reviewed_initial_queries": 8, "reviewed_exact_address_followups": 4, "max_reviewed_results": 4,
                      "native_output_sort_queries_planned": 8, "native_queries_started": 4, "native_queries_completed": 2,
                      "native_queries_resource_stopped": 2, "native_queries_not_started": 4,
                      "native_limit": 16, "given": [], "catalogue": False,
                      "native_checker_calls": 0, "search_mode": "reviewed lexical retrieval plus exact registered output-sort discovery",
                      "not_run": ["abductive path execution", "spectral ranking", "automata search", "corpus retrieval", "source checker replay"]},
    "retrieval_caution": "Broad words return lexical false leads (finite/free/comparison, rank/two, lattice); exact record-address followups locate the receiver-specific baseline partials. Top-4 retrieval is not an absence theorem. Only EquivariantChainMap and MeasurableBoundaryMap completed exact native discovery (zero matches, not truncated). The two interrupted and four unstarted native probes have UNKNOWN reachability; they are not no-path results.",
    "runtime": {"recommended_conda_python": "absent at /home/ogi-agent/miniforge3/envs/apoly/bin/python", "reviewed_driver": "system python3", "native_driver": "existing campaign361 launcher through local Sage10.9/glibc-runtime", "prepared_view": "../.poly-complex-theory386-search-view", "view_inputs_mutated": False},
    "trace_pins": [pin((OUT/name).relative_to(ROOT)) for name in trace_files],
    "mathematical_evidence_pins": [pin(p) for p in [
        "campaign-code/theory386/integral-history/primary-proofs-v1.md",
        "campaign-code/theory386/integral-history/building-cone-v1.json",
        "campaign-code/theory386/root/prismatic/solid-witt-and-galois-proof-v1.md",
        "campaign-code/theory386/root/prismatic/witt2-target-twist-correction-v1.md"]],
    "native_returncodes": [r["returncode"] for r in native["traces"]],
    "clients": [lie, cond],
    "normalized_residuals_preserved": {c: spec(c)["normalized_residuals"] for c in ["discrete-lie", "condensed-perfectoid"]},
    "closure": "Blind packet only. Conditioned comparison requires a later root-approved typed frontier delta; no fresh deep attack has been launched. All eight original standing obligations remain open."
}
data = (json.dumps(packet, indent=2, sort_keys=True) + "\n").encode()
(OUT/"advisory-packet-v1.json").write_bytes(data)
manifest = {"schema": "BlindArithmeticFreezeManifest-v1", "baseline_commit": packet["baseline_commit"],
            "automatic_promotions": 0, "packet": pin((OUT/"advisory-packet-v1.json").relative_to(ROOT)),
            "artifacts": [pin(p.relative_to(ROOT)) for p in sorted(OUT.iterdir()) if p.is_file() and p.name!="freeze-manifest-v1.json"]}
(OUT/"freeze-manifest-v1.json").write_text(json.dumps(manifest, indent=2, sort_keys=True)+"\n")
print(json.dumps(manifest["packet"], indent=2))
