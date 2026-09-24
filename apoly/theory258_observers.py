"""Theory258 advisory residual/coordinate semantics, never theorem promotion.

The authored contracts in theory258-observer-review.md distinguish source-role
review from mathematical verification. Static declarations are inspected without
importing or executing historical generators. Unknown applicability is rejected.
"""
from __future__ import annotations

import argparse
import ast
from collections import Counter
from functools import lru_cache
from fractions import Fraction
import json
from pathlib import Path
import re

from theory257_adjudication import ROOT, digest, file_sha, install
from theory257_role_kernels import SnapshotSources, require
from theory257_interfaces import json_pointer
from theory257_canonical_declarations import CanonicalDeclarations
from theory258_bulk_selection import selected, RECORDS, BASELINE

OUTPUT = "adjudication/theory258/observer-review-v1.jsonl"
PRIOR = "theory257-observer-frame-v2.jsonl"
COLLECTIONS = {"residual_signatures", "coordinates"}


class ObserverSources(SnapshotSources):
    def path(self, relative):
        require(not re.search(r"theory258-(blind|development|corpus)", relative),
                "sealed/development/corpus campaign inputs forbidden in observer lane")
        return super().path(relative)


def walk(value, pointer=""):
    yield pointer, value
    if isinstance(value, dict):
        for key, child in value.items():
            yield from walk(child, pointer + "/" + str(key).replace("~", "~0").replace("/", "~1"))
    elif isinstance(value, (list, tuple)):
        for i, child in enumerate(value):
            yield from walk(child, pointer + "/" + str(i))


def contains(value, needle):
    return any(v == needle for _, v in walk(value))


def shape(value):
    if not isinstance(value, list):
        return []
    child = [shape(v) for v in value]
    require(not child or all(s == child[0] for s in child), "ragged coordinate")
    return [len(value)] + (child[0] if child else [])


# These are exact extractions, not proofs of the source's underlying theorem.
# Each key is deliberately enumerated: new coordinates cannot enter by schema.
COORDINATES = {
 "coord-sp4-isotropy-character-distribution": ("/coordinates/4/values", "Siegel-stabilizer rank-one character counts, not character reconstruction from dimension; character labels +1,-1 retained."),
 "coord-small-diagonal-betti": ("/coordinates/3/values", "Betti diagonal sums for Bl_Delta(E^3), using the smooth codimension-two small diagonal; neither arbitrary blowup nor categorical equivalence."),
 "coord-mbar08-chow-dim": ("/dimensions", "Identity trace of rational S8 action on A^d(Mbar_0,8), d=0..5; finite-field trace reconstruction requires the stated integral trace bound."),
 "coord-mbar08-s8-fixed-dim": ("/invariant_dimensions", "S8-invariant subspaces over Q, not the full Chow ranks or invariants in modular characteristic dividing 8!."),
 "coord-s8-class-sizes": ("/class_sizes", "Conjugacy-class sizes in the displayed partition order; these are class counts, despite the historical GradedDimension label."),
 "coord-untilt-stage-valuation": ("valuation", "v_3(3)=1 and pi_n^(3^n)=3, n=0..6. Stage valuations do not by themselves construct a completed perfectoid comparison."),
 "coord-t197-k3tensor-mod3-homology": ("/derived_residue_fiber/homology_dimensions", "The differential becomes zero after base change O_K to k=O_K/(3); homology ranks are degree 0,1,2, not an integral quasi-isomorphism."),
 "coord-t197-k3tensor-mod3-exterior": ("/comparison/common_hilbert_profile", "Exterior graded algebra on two degree-one generators over k, after a basis choice; the matching Hilbert profile alone is not an algebra isomorphism."),
 "coord-t197-elliptic-euler": ("euler", "Euler specialization 1-2+1=0 forgets Hodge bidegrees, integral lattice and basis; it does not identify the Koszul and geometric objects."),
 "coord-t197-rdic-b3-cd-three-halves": ("b3", "Least-root intervals for CD(3/2) on the four vertex orbits of {0,1,2}^3. Curvature dimension parameter is not cell dimension; endpoints 0 and 3 sharpen to -5/2 and -11/2."),
 "coord-weight-semantic-forman-cell-weight": ("weight", "One-hot code for FormanCellWeight, not a linear identification of length, conductance and incidence curvature."),
 "coord-t199-rdic-curvature-d8": ("/dimensions/7/formula/distribution", "Unweighted Forman edge curvature on B8; curvature_class is the row axis and each row also contains multiplicity. No intrinsic fractional cell degree."),
 "coord-t199-cartan-wrong-ray": ("cartan", "Euclidean Cartan norm for diag(exp(t),1,exp(-t)) against the wrong zero map; unboundedness is a single hostile ray, not a superrigidity theorem."),
 "coord-t199-hostiles": ("controls", "Twenty declared rejected governance casts, not twenty independently proved mathematical counterexamples."),
 "coord-t200-cyclic-cdf-n64": ("cyclic64", "Recorded floating CDF/heat/log-pseudodeterminant diagnostics for C64; machine heat error is not an exact zero or a certified analytic error bound."),
 "coord-t200-observer-betti": ("betti", "Capability ladder code for the Betti observer; [0,0] means level zero and unguarded in that taxonomy, not vanishing homology."),
 "coord-t202-weil-traces": ("weil", "Five floating trace diagnostics of the selected unramified Weil quotient at powers 0..4; tiny imaginary parts are roundoff, not exact complex invariants."),
 "coord-t228-cyclic-source": ("cyclic_source", "Finite 24-address curved source: arrow/theta ranks and lower kernel bounds refer to different maps. No missing harmonic/cyclic transport is created."),
 "coord-t228-necklace-collapse": ("necklace", "Length-four C4 addressed orbits and three forgetful quotients. Counts retain basepoint, shade and degree; token equality is not native history equality."),
 "coord-t228-beta-weight4": ("beta", "Formal weight-four Gamma-beta coefficients in commuting a,b and formal zeta symbols; mixed-Hodge/associator theorem remains separately source-scoped."),
 "coord-t228-w33-residue": ("w33", "Sp4(F3) finite spherical C2 residue counts, not an affine building, motivic Hecke realization or measurable boundary map."),
 "coord-t229-koszul": ("koszul", "On the one-dimensional odd-input test the ordinary projector has rank 0, Koszul projector rank 1. Parity and invertibility of 2 are essential."),
 "coord-t229-adjudication": ("adjudication229", "27 reviewed candidate decisions: 19 scoped admissions, 8 blocked, and 7 separately listed false-identification controls. Controls are not a disjoint fourth candidate status."),
 "coord-t230-finite-tor": ("finite_tor", "Length-one Q[x] to Q[x]/(x) Koszul control and nine truncations; the unbounded source theorem needs adic analytic and finite-Tor hypotheses."),
 "coord-t230-adjudication": ("adjudication230", "33 candidate decisions partition into 26 admitted, 6 blocked/proposal and 1 rejected control; the 12 false-identification tests are a separate list."),
 "coord-t231-hecke-extended": ("hecke", "Finite rank product 128*8*3=3072. Newton labels are external pointwise multipliers; actual B(G,mu), sheaf-function and global trace attachment remain missing."),
 "coord-t232-nuclear": ("nuclear", "Differential ranks of the augmented three-point Cech control in degrees -1..3, followed by maximum displayed homology. This is not arbitrary object-level nuclear duality."),
 "coord-t232-halo": ("halo232", "Fifteen standing obligations, ten structural advances, zero hard discharges; advisory advances do not close the benchmarks."),
 "coord-t233-building-spectrum": ("spectrum", "Squared-singular top multiplicity 1, each signed sqrt(6) adjacency multiplicity 24, NNt nullity 15, adjacency nullity 30. The signs are not to be combined into multiplicity 24."),
 "coord-t234-finite-CK": ("ck", "Four finite Boolean/BSC clients, with 4 and 6 dictators/complements for n=2,3. Outward-rounded finite comparisons are not a replay of the universal external proof."),
 "coord-t234-periodic": ("periodic", "Numerical transvection on rank-two K0 modulo 24 has order 24; this is not an order-24 categorical autoequivalence on integral K0."),
 "coord-t235-MF-degrees": ("mf", "Internal generator degrees of the split-octic Koszul matrix factorization; internal grading and parity are distinct from Chow/cohomological degree."),
 "coord-t235-lean": ("lean", "Historical export receipt: 112 declarations, 58 theorems, no unexpected axioms. Counts do not certify geometry or analytic claims; build not replayed."),
 "coord-t236-eml-dag": ("eml", "The order-six finite Taylor jet agrees between shared and unfolded evaluation. This does not remove logarithm branch/domain guards or prove arbitrary analytic DAG equivalence."),
 "coord-t236-append": ("append", "Finite full-digit append graph, characteristic and reversibility test populations are different bounded client sets, not 5636 independent constructions."),
 "coord-t237-append": ("pseudospectrum", "A 4x4 nonnormal R(2,4) resolvent has Frobenius norm squared 8 and operator norm squared at least 2; lower bound is not an equality or a uniform theorem."),
 "coord-t238-hodge": ("hodge", "Very-general separated-variable octic only: primitive rank 343, determinant exponent 2499 for 64(I7+J7)^tensor3, full middle Hodge rank 344. No arbitrary variety or integral saturation."),
 "coord-t238-solid": ("solid", "The named K_syn(3) in the solid syntomic receiver has special-fibre H0=H1=1 and is dualizable. Receiver identification and coefficient/global extension remain guarded."),
 "coord-t238-corpus": ("corpus_count", "Historical native intake packet records 16 pins, 16 candidates, 4 rejections and 3 reader roles. This lane reads the native count packet only, not the external corpus."),
 "coord-t238-halo": ("halo238", "15 obligations split into 6 local/interface advances and 9 unchanged, with 0 hard discharges; no automatic benchmark promotion."),
 "coord-t238-lean": ("lean", "Historical export receipt: 67 declarations, 27 theorems, no unexpected axioms; no fresh Lean execution or imported geometric authority."),
 "coord-t243-lines": ("lines", "192 Fermat octic surface lines span primitive rank 127 across three pairings, versus 49 in one pairing; 78 extra line directions and 48 nonline Hodge directions remain distinct."),
 "coord-t243-search": ("search243", "18 rules and 21 depth-five frozen-slice routes, 10 guard-free and 11 guarded syntactic outcomes; not 21 newly native maps."),
 "coord-t244-edge-integral": ("edge_integral", "Actual exceptional D1 Chow packet: 64 occurrences, rank 49, 15 relations, index exponents 42/48/90 and known determinant exponent 205. Last three require equation (6) of the MD proof, absent from cited JSON."),
 "coord-t244-search": ("search244", "12 rules and 12 depth-four frozen-slice routes, 7 receiver-local and 5 conditional; no unrestricted search-completeness claim."),
 "coord-t249-etp-routes": ("etp249", "Archived n=3,4 Matrix-Schubert S-pair fibres retain 256 ordered paths, 34 higher cells, 46 parallel pairs; 151-141=10 traversal savings, zero false merges, no FilteredSPC speedup."),
 "coord-t253-etp-paths": ("etp253", "One addressed ETP fibre has 4 prefixes, 2 complete histories, 1 archived higher comparison, 0 false merges, 12 divisibility checks and 3 reductions. Post-enumeration path grading is not ambient ETP gain."),
}


class ObserverReview:
    def __init__(self):
        self.s = ObserverSources()
        self.old = self.s.data(PRIOR)
        self.canonical = None

    @lru_cache(maxsize=None)
    def python_literals(self, path):
        raw = self.s.text(path)
        tree = ast.parse(raw)
        literals = []
        for node in ast.walk(tree):
            if not isinstance(node, (ast.Tuple, ast.List, ast.Dict, ast.Constant)):
                continue
            try:
                value = ast.literal_eval(node)
            except (ValueError, TypeError, SyntaxError):
                continue
            atoms = frozenset(x for _,x in walk(value) if isinstance(x,str))
            literals.append((node.lineno, node.end_lineno, value, atoms))
        return literals

    def native_bindings(self, row):
        """Find real literal declarations, preserving the matching field names.

        A matching literal is evidence of a declaration only. It is never a
        mathematical checker or inferred producer. Full selected payload remains
        the authoritative scope of the declaration role being reviewed.
        """
        p = row["payload"]
        m = re.match(r"(?:T|RRSJ-R-)(\d+)", p["id"])
        n = int(m[1]) if m else None
        if p["id"].startswith("RRSJ-"):
            paths = ["apoly/residual_relift_grammar.py", "apoly/residual_relift_atlas.py"]
        elif n:
            paths = sorted(str(f.relative_to(ROOT)) for f in (ROOT/"apoly").glob(f"theory{n}_*.py")
                           if not f.name.startswith("test_") and not any(x in f.name for x in ("blind", "search_evaluation")))
        else:
            return []
        needles = {k:p[k] for k in ("observer", "kernel", "carrier", "id") if isinstance(p.get(k),str)}
        hits = []
        for path in paths:
            raw = self.s.text(path)
            if not any(v in raw for v in needles.values()):
                continue
            for first,last,value,atoms in self.python_literals(path):
                matched = [k for k,v in needles.items() if v in atoms]
                if "kernel" in matched or "id" in matched or ("observer" in matched and "carrier" in matched):
                    size = len(json.dumps(value))
                    if size < 18000:
                        hits.append((-len(matched), size, path, first,last,value,matched))
        if not hits:
            return self.dynamic_binding(row, paths)
        hits.sort(key=lambda h:h[:4])
        best = hits[0]
        return [{**self.s.ref(best[2], line=best[3], end_line=best[4]),
                 "matched_payload_fields": best[6], "native_literal": best[5],
                 "authority": "static declaration, not executed mathematical construction"}]

    def dynamic_binding(self, row, python_paths):
        p=row["payload"];rid=p["id"];n=int(re.match(r"T(\d+)",rid)[1])
        if rid=="T165-SIDECAR-REJECT-NoCycle":
            path="theory165-signed-arithmetic-panel.json"
            r=self.s.data(path)["signed_atlas"]
            require(p["kernel"]==f"{r['counts']['no-cycle']} no-cycle" and r["incidence_bounds"]==[3,12],"sidecar scope mismatch")
            return [{**self.s.ref(path,json_pointer="/signed_atlas"),
                     "native_literal":{"counts":r["counts"],"incidence_bounds":r["incidence_bounds"],"manifest":r["manifest"]},
                     "authority":"inherited bounded endpoint-nullspace census; not semantic higher-cell construction"},
                    {**self.s.ref("apoly/theory165_dynamics.py",line=28,end_line=70),
                     "native_literal":{"no-cycle":"zero rational nullity of endpoint boundary","bounds":[3,12]},
                     "authority":"source classifier read, historical census not replayed"}]
        if isinstance(p["kernel"],str) and p["kernel"].endswith("-axis-retained"):
            axis=p["kernel"][:-len("-axis-retained")]
            for path in python_paths:
                text=self.s.text(path)
                if 'controls[f"{axis}-axis-retained"] = True' in text:
                    tree=ast.parse(text)
                    loops=[x for x in ast.walk(tree) if isinstance(x,ast.For) and isinstance(x.target,ast.Name) and x.target.id=="axis"]
                    for loop in loops:
                        try: axes=ast.literal_eval(loop.iter)
                        except (ValueError,TypeError):continue
                        if axis in axes:
                            return [{**self.s.ref(path,line=loop.lineno,end_line=loop.end_lineno),
                                     "native_literal":{"axis":axis,"allowed_axes":axes,"assignment":"literal True"},
                                     "authority":"governance declaration, not mathematical counterexample"}]
        if "BENCHMARK" in rid:
            key=rid.split("-BENCHMARK-",1)[1]
            for path in sorted((ROOT/"benchmark-clients").glob("*-v31.json")):
                relative=str(path.relative_to(ROOT));d=self.s.data(relative)
                for i,ob in enumerate(d.get("hard_obligations",[])):
                    if ob["id"]==key:
                        require(p["kernel"] in (key,ob["statement"]),"benchmark statement changed")
                        return [{**self.s.ref(relative,json_pointer=f"/hard_obligations/{i}"),
                                 "native_literal":ob,"authority":"standing obligation declaration, not discharge"}]
        # Dynamic publications project pinned source rows, rather than embedding
        # their literal values. Locate the actual row, retaining all its fields.
        hits=[]
        for f in sorted(ROOT.glob(f"theory{n}-*.json")):
            if any(x in f.name for x in ("blind","heldout","corpus","coordinate","atlas")):
                continue
            relative=str(f.relative_to(ROOT));raw=self.s.text(relative)
            needles=[p[k] for k in ("kernel","observer") if isinstance(p[k],str)]
            if not any(x in raw for x in needles):continue
            d=self.s.data(relative)
            for pointer,value in walk(d):
                if not isinstance(value,(dict,list)):continue
                size=len(json.dumps(value))
                if size>12000:continue
                fields=[k for k in ("kernel","observer","carrier") if contains(value,p[k])]
                if "kernel" in fields or ("observer" in fields and "carrier" in fields):
                    hits.append((-len(fields),size,relative,pointer,value,fields))
        if hits:
            hits.sort(key=lambda h:h[:4]);h=hits[0]
            return [{**self.s.ref(h[2],json_pointer=h[3]),"native_literal":h[4],
                     "matched_payload_fields":h[5],"authority":"native source row projected by publication; not executed"}]
        return []

    def residual(self, row):
        p, occurrence = self.s.selected_occurrence(row)
        require(all(k in p for k in ("carrier","observer","kernel","zero_means")), "missing residual contract")
        refs = [occurrence]
        bindings = self.native_bindings(row)
        refs += [{k:v for k,v in b.items() if k not in ("native_literal","authority","matched_payload_fields")} for b in bindings]
        boundary = "The zero_means field describes a conditional target criterion, not an assertion that the criterion holds."
        kernel = p["kernel"]
        rid = p["id"]
        if row["stratum"] == "canonical-base":
            if self.canonical is None:
                self.canonical = CanonicalDeclarations()
                self.canonical.s = self.s
            refs += self.canonical.ancestry(row["source_address"]["path"], "residual_signatures", p)
            node = self.canonical.nodes.get(p.get("born_at"))
            rules = [r for r in self.canonical.rules.values() if r.get("name")==p["observer"]]
            lineage = {"born_at": node, "exact_observer_named_productions": rules,
                       "name_match_supplies_native_instance": False}
            role = "canonical-information-loss-declaration"
            if kernel in ("rejected-implication", "prospective hostile control", "adjudication boundary"):
                role = "canonical-forbidden-inference-declaration"
            elif "open" in str(kernel) or "heuristic" in str(kernel):
                role = "canonical-open-or-search-boundary"
            else:
                role = "canonical-scoped-residual-declaration"
        else:
            lineage = None
            require(bindings, f"no native residual declaration binding: {rid}")
            if "NEGATIVE" in rid or "SIDECAR-REJECT" in rid:
                role = "negative-polarity-source-control"
                boundary = "The kernel names the forbidden implication/cast. Its rejection is retained; the Boolean source status is not an independently reconstructed counterexample."
            elif "BENCHMARK" in rid:
                role = "benchmark-native-input-obligation"
            elif "CANDIDATE" in rid:
                role = "unpromoted-candidate-residual"
                boundary = "The kernel is a candidate content address when hash-shaped, not a computed mathematical kernel or theorem certificate."
            elif "RES-RESULT" in rid or rid.startswith("RRSJ-"):
                role = "source-scoped-operation-loss-contract"
            else:
                role = "named-open-construction-obligation"
        contract = {k:p[k] for k in p if k != "id"}
        return {"kernel_id":role, "record_contract":contract,
                "native_declaration_bindings":bindings, "native_lineage_binding":lineage,
                "retained_claim":{"carrier":p["carrier"], "observer":p["observer"],
                                  "named_loss_or_debt":kernel, "conditional_zero_criterion":p["zero_means"],
                                  "polarity_and_scope":boundary},
                "exact_applicability":"Exact native occurrence, payload digest and all retained contract fields checked; static native literals/ancestry locate the declaration. This review knows what that declaration asserts, without converting names or zero criteria into realizations.",
                "remaining_debt":[boundary, {"native_input_or_limitation":kernel},
                                  "Instantiate the actual carrier/map, coefficient, degree, variance, branch/domain, locality and naturality before mathematical use; source theorem authority is not recertified.",
                                  "A historically open row is preserved as a historical obligation; current discharge requires a separately pinned successor proof, not this role classifier."],
                "support_sources":refs}

    def coordinate(self, row):
        p, occurrence = self.s.selected_occurrence(row)
        require(p["id"] in COORDINATES, "unreviewed coordinate")
        extract, meaning = COORDINATES[p["id"]]
        path = p["provenance"]["path"]
        raw = self.s.raw(path)
        data = self.s.data(path) if path.endswith(".json") else None
        expected = p["provenance"].get("source_sha256", p["provenance"].get("source_digest"))
        pin_kind = "raw-byte-sha256" if expected == self.s.pins[path] else "embedded-semantic-digest" if data and expected == data.get("digest") else None
        require(pin_kind is not None, "coordinate provenance mismatch")
        require(shape(p["values"]) == p["shape"], "coordinate shape mismatch")
        shape_candidates=[p["shape"],{"type":p["coordinate_type"],"shape":p["shape"],"symmetry":p["symmetry"]},
                          {"coordinate_type":p["coordinate_type"],"shape":p["shape"],"symmetry":p["symmetry"]}]
        require(digest(p["values"])==p["raw_value_hash"] and p["shape_hash"] in {digest(x) for x in shape_candidates}, "coordinate value/shape hash mismatch")
        refs = [occurrence, self.s.ref(path)]
        if extract.startswith("/"):
            value = json_pointer(data, extract)
            anchors = [extract]
        else:
            value, anchors, extra = extract_coordinate(extract, data, p, self.s)
            refs += extra
        require(value == p["values"], f"coordinate extraction mismatch: {p['id']}: {value}")
        fixes = []
        if extract == "edge_integral":
            fixes.append({"kind":"additional-proof-provenance", "path":"theory244-edgepair.md",
                          "anchor":"A further native half-difference overlattice, equation (6)",
                          "values_unchanged":True})
        if extract == "b3":
            fixes.append({"kind":"exact-value-refinement", "orbits":{"0":"-5/2","3":"-11/2"},
                          "intervals_remain_valid":True, "cell_dimensions_unchanged":True,
                          "proof":"(x-3/2)^2(x+5/2) and (x-1/2)^3(x-5/2)^2(x+11/2) are the respective displayed characteristic polynomials; the other factors have larger roots."})
        if extract == "betti":
            fixes.append({"kind":"additional-definition-provenance","path":"apoly/theory200_campaign.py",
                          "anchor":"transform_names and coordinate append, lines 852-861",
                          "values_unchanged":True,"reason":"level is transform_names index; cited JSON uses a different seven-term ladder and does not encode guarded"})
        if extract in ("cyclic64","weil"):
            fixes.append({"kind":"authority-refinement","declared_authority":p["authority"],
                          "reviewed_authority":"floating-computational-observer",
                          "values_unchanged":True,"reason":"native floating evaluation is not exact real/complex arithmetic"})
        return {"kernel_id":"individually-reviewed-coordinate-extraction",
                "retained_claim":meaning, "coordinate_contract":p,
                "source_provenance":{"cited_digest":expected,"interpretation":pin_kind,
                                     "value_anchors":anchors},
                "exact_applicability":"Compared named axes, coefficient, carrier, normalization and the exact source extraction; numerical equality does not promote a source theorem or identify carriers. "+meaning,
                "remaining_debt":[meaning, "Underlying analytic, geometric, formal or source-scoped authority remains attributed, not rebuilt or promoted by this extraction."],
                "advisory_refinements":fixes,"support_sources":refs}

    def adjudicate(self, row):
        require(row["collection"] in COLLECTIONS, "outside observer allocation")
        judgment = self.coordinate(row) if row["collection"]=="coordinates" else self.residual(row)
        if not isinstance(judgment["retained_claim"],str):
            judgment["retained_claim_fields"]=judgment["retained_claim"]
            q=judgment["retained_claim"]
            judgment["retained_claim"]=f"Declared observer {q['observer']!r} on {q['carrier']!r}; named loss/debt {q['named_loss_or_debt']!r}. {q['polarity_and_scope']}"
        judgment["retained_debt"]=judgment["remaining_debt"]
        return {"schema":"Theory258ObserverReview-v1", "baseline_commit":BASELINE,
                "record_id":row["record_id"], "collection":row["collection"],
                "stratum":row["stratum"], "payload_sha256":row["payload_sha256"],
                "original_selected_row":row, "source_ref":{**row["source_address"],**row["source_locator"]}, **judgment,
                "semantic_review_complete":True, "review_complete":True,
                "record_role_verified":True, "mathematical_claim_verified":False,
                "fresh_mathematical_result":False,
                "authority":"advisory source-role/source-scoped interpretation; exact refinements separately identified",
                "main_adjudication_status":"pending", "historical_full_computation_replayed":False,
                "automatic_promotions":0}


def extract_coordinate(kind, d, p, s):
    """Explicit reviewed coordinate recipes. Reject absent or changed data."""
    extra=[]; a=[]
    if kind=="valuation": a=["/stages/*/valuation"]; v=[r["valuation"] for r in d["stages"]]
    elif kind=="euler": a=["/euler_specialization"]; v=[d["euler_specialization"]]
    elif kind=="b3":
        a=["/boxes/2/bakry_emery_vertex_orbits/*/CD_three_halves/isolating_interval"]
        v=[r["CD_three_halves"]["isolating_interval"] for r in d["boxes"][2]["bakry_emery_vertex_orbits"]]
        require(d["boxes"][2]["dimension"]==3 and d["cell_dimensions_changed"] is False,"B3 scope changed")
    elif kind=="weight":
        a=["/types/*/type"]; v=[int(r["type"]=="FormanCellWeight") for r in d["types"]]
    elif kind=="cartan": a=["/wrong_zero_map_ray/defect_norm"]; v=[d["wrong_zero_map_ray"]["defect_norm"]]
    elif kind=="controls": a=["/controls"]; v=[len(d["controls"])]
    elif kind=="cyclic64":
        r=next(r for _,r in walk(d) if isinstance(r,dict) and r.get("n")==64)
        a=["native C64 row"]
        v=[r["cdf_sup_grid_error"],max(x["error"] for x in r["heat"]),r["normalized_log_pseudodeterminant"]]
    elif kind=="betti":
        text=s.text("apoly/theory200_campaign.py")
        require('transform_names = ["Betti", "CDF", "heat", "Novikov-Shubin", "determinant", "torsion"]' in text,"transform order changed")
        require('[index, int(name in ("determinant", "torsion"))]' in text,"capability projection changed")
        a=["apoly/theory200_campaign.py:850-860; transform_names index, not ladder index"]
        extra=[s.ref("apoly/theory200_campaign.py",line=852,end_line=861)];v=[0,0]
    elif kind=="weil": a=["/clients/2/frobenius_rows/8..12/trace"]; v=[d["clients"][2]["frobenius_rows"][8+i]["trace"] for i in range(5)]
    elif kind=="cyclic_source":
        a=["/C24_induced_source","/target_interface/faithful_endpoint_kernel_lower_bounds"]
        r=d["C24_induced_source"];v=[r[k] for k in ("carrier_dimension","address_count","arrow_rank","theta_rank")]+d["target_interface"]["faithful_endpoint_kernel_lower_bounds"]
    elif kind=="necklace":
        r=d["hostile_forgetful_quotients"];a=["/hostile_forgetful_quotients"]
        v=[r[k] for k in ("true_addressed_orbits","token_necklaces","token_necklaces_with_shade","token_necklaces_with_degree_and_shade")]
    elif kind=="beta":
        r=d["C030_hodge_defect"]["beta_weight_four"];a=["/C030_hodge_defect/beta_weight_four"]
        v=[r[k] for k in ("(0, 0, 0, 0, 0)","(1, 1, 1, 0, 0)","(1, 2, 0, 1, 0)","(1, 3, 0, 0, 1)","(2, 1, 0, 1, 0)","(2, 2, 0, 0, 1)","(2, 2, 2, 0, 0)","(3, 1, 0, 0, 1)")]
    elif kind=="w33":
        r=d["w33_parahoric_adapter"]["finite_exact"];a=["/w33_parahoric_adapter/finite_exact"]
        v=[r[k] for k in ("Sp4_F3_order","points","lagrangians","incidences","apartments")]
    elif kind=="koszul":
        r=d["Koszul_hostile_control"];a=["/Koszul_hostile_control"]
        v=[r["ordinary_projector_rank_on_odd_line"],r["Koszul_projector_rank_on_odd_line"]]
    elif kind.startswith("adjudication"):
        r=d["summary"];a=["/summary", "/decisions", "/false_identifications"]
        v=([len(d["decisions"]),r["admitted_scoped_or_theorem"],r["retained_blocked"],len(d["false_identifications"])] if kind.endswith("229") else
           [len(d["decisions"]),r["admitted"],r["blocked_or_proposal"],r["rejected_controls"],len(d["false_identifications"])])
    elif kind=="finite_tor":
        r=d["FiniteTorCompletedBaseChange"]["exact_amplitude_control"];a=["/FiniteTorCompletedBaseChange/exact_amplitude_control"];v=r["Tor_amplitude"]+[len(r["truncations"])]
    elif kind=="hecke":
        a=["/FullToMinimalConvolution/minimal/arrows","/TameWeilReceiver/order","/ExternalNewtonLabelReceiver/labels","/ParahoricWeilNewtonContract/finite_control_rank_for_three_labels"]
        v=[d["FullToMinimalConvolution"]["minimal"]["arrows"],d["TameWeilReceiver"]["order"],len(d["ExternalNewtonLabelReceiver"]["labels"]),d["ParahoricWeilNewtonContract"]["finite_control_rank_for_three_labels"]]
    elif kind=="nuclear":
        r=d["ThreePointCechControl"];a=["/ThreePointCechControl"]
        v=[r["differential_ranks"][str(i)] for i in range(-1,4)]+[max(r["augmented_homology_dimensions_0_through_3"].values())]
    elif kind=="halo232": r=d["summary"];a=["/summary"];v=[r[k] for k in ("hard_obligations","structural_advances","hard_discharges")]
    elif kind=="spectrum":
        r=d["FiniteBuilding"];a=["/FiniteBuilding/squared_singular_spectrum","/FiniteBuilding/bipartite_adjacency_spectrum"]
        v=[r["squared_singular_spectrum"]["16"],r["bipartite_adjacency_spectrum"]["+sqrt(6)"],r["squared_singular_spectrum"]["0"],r["bipartite_adjacency_spectrum"]["0"]]
    elif kind=="ck":
        r=d["independent_finite_clients"];a=["/independent_finite_clients"]
        counts={x["dimension"]:x["dictator_count"] for x in r}
        v=[len(r),counts[2],counts[3]];require(set(counts)=={2,3},"finite CK dimensions changed")
    elif kind=="periodic":
        r=d["PeriodicSphericalReceiver"];a=["/PeriodicSphericalReceiver/twist_order","/PeriodicSphericalReceiver/twist"]
        v=[r["twist_order"],len(r["twist"])]
    elif kind=="mf":
        r=d["GradedPlaneMatrixFactorization"];a=["/GradedPlaneMatrixFactorization/even_generator_degrees","/GradedPlaneMatrixFactorization/odd_generator_degrees"]
        v=r["even_generator_degrees"]+r["odd_generator_degrees"]
    elif kind=="eml":
        r=d["NestedEMLDAG"];a=["/NestedEMLDAG/order","/NestedEMLDAG/shared_unfolded_max_error"]
        v=[r["order"],r["shared_unfolded_max_error"]]
    elif kind=="append":
        r=d["DirectedResidueTheorem"];a=["/DirectedResidueTheorem"]
        v=[r["clients"],r["FourierFunctionalGraph"]["characteristic_clients"],r["FourierFunctionalGraph"]["reversibility_clients"],r["nonreversible_clients"]]
    elif kind=="pseudospectrum":
        r=d["AppendPseudospectrum"];a=["/AppendPseudospectrum"]
        v=[len(r["resolvent"]),r["resolvent_frobenius_squared"],r["operator_two_norm_squared_lower_bound"]]
    elif kind=="lean": a=["/declaration_count","/theorem_count","/unexpected_axioms"];v=[d["declaration_count"],d["theorem_count"],len(d["unexpected_axioms"])]
    elif kind=="hodge":
        r=d["restricted_hodge"];a=["/restricted_hodge"];v=[r[k] for k in ("rank","determinant_exponent","full_middle_Hodge_rank_with_hyperplane_square")]
    elif kind=="solid":
        r=d["packet"];a=["/packet/special_fibre_cohomology","/packet/dualizability"]
        v=[r["special_fibre_cohomology"]["H0_rank"],r["special_fibre_cohomology"]["H1_rank"],int(r["dualizability"]["dualizable"])]
    elif kind=="corpus_count": a=["/source_pins","/candidates","/rejections","/role_order"];v=[len(d[k]) for k in ("source_pins","candidates","rejections","role_order")]
    elif kind=="halo238":
        r=d["status_counts"];a=["/obligations","/status_counts","/hard_discharges"]
        v=[len(d["obligations"]),sum(n for k,n in r.items() if k!="unchanged-open"),r["unchanged-open"],d["hard_discharges"]]
    elif kind=="lines":
        r=d["surface_line_packet"];a=["/surface_line_packet"]
        v=[r[k] for k in ("line_count","one_pairing_primitive_rank","three_pairings_primitive_rank","additional_relative_to_one_pairing","nonline_rational_Hodge_directions")]
    elif kind.startswith("search"):
        v=p["values"];a=["/rule_count","/routes"]
        require(d["rule_count"]==v[0] and len(d["routes"])==v[1],"search count mismatch")
        statuses=Counter(r.get("status","guarded" if r["guard_debt"] else "guard-free") for r in d["routes"])
        a.append({"status_counts":dict(statuses)})
        require(v[2]==sum(not r["guard_debt"] for r in d["routes"]),"search partition mismatch")
    elif kind=="edge_integral":
        proof=s.text("theory244-edgepair.md");extra=[s.ref("theory244-edgepair.md",anchor="equations (4)-(6)")]
        require("2^{48}" in proof and "2^{90}" in proof and "2^{205}" in proof,"missing half-difference proof")
        v=[64,d["rank"],d["relation_rank"],42,48,42+48,d["raw_D_span"]["determinant_exponent_two"]-2*48]
        a=["/rank","/relation_rank","/inclusion","/raw_D_span", "theory244-edgepair.md equations (4)-(6)"]
    elif kind=="etp249":
        r=d["matrix"];c=d["comparison"];a=["/matrix","/comparison"]
        v=[len(r["paths"]),len(r["higher_cells"]),r["parallel_path_pairs"],c["raw_path_arm_edge_expansions"]-c["reversible_prefix_arm_edge_expansions"],c["false_semantic_merges"]]
    elif kind=="etp253":
        text=s.text(p["provenance"]["path"])
        require(all(x in text for x in ("four addressed","2/2","1/1","zero false merges","12 divisibility","three reductions")),"ETP source scope changed")
        v=[4,2,1,0,12,3];a=["Addressed ETP fibre"]
    else: raise ValueError("unreviewed extraction "+kind)
    return v,a,extra


def scalar_fields(data, names):
    out=[]
    for name in names:
        values=[v[name] for _,v in walk(data) if isinstance(v,dict) and name in v]
        require(len(values)==1,"missing/ambiguous scalar field "+name)
        out.append(values[0])
    return out


def root_refinement_receipt():
    """Fresh tiny Q-polynomial identities supporting two exact refinements.

    This checks only the supplied characteristic polynomials, not reconstruction
    of Bakry--Emery matrices, Sturm isolation, or any geometric theorem.
    """
    path="theory197-rdic-curvature-observers.json"
    data=json.loads((ROOT/path).read_text())
    rows=data["boxes"][2]["bakry_emery_vertex_orbits"]
    cases=[]
    for orbit,roots in ((0,[-Fraction(5,2),Fraction(3,2),Fraction(3,2)]),
                        (3,[-Fraction(11,2),Fraction(1,2),Fraction(1,2),Fraction(1,2),Fraction(5,2),Fraction(5,2)])):
        coefficients=[Fraction(1)]
        for root in roots:
            product=[Fraction(0)]*(len(coefficients)+1)
            for i,c in enumerate(coefficients):
                product[i]+=c;product[i+1]-=root*c
            coefficients=product
        source=rows[orbit]["CD_three_halves"]
        require(coefficients==list(map(Fraction,source["characteristic_polynomial"])),"root factorization mismatch")
        lower,upper=map(Fraction,source["isolating_interval"])
        require(lower<min(roots)<upper,"exact root lies outside historical interval")
        require(roots.count(min(roots))==1,"least root not simple")
        cases.append({"vertex_orbit_index":orbit,"vertex_orbit":rows[orbit]["orbit"],
                      "roots_with_multiplicity":list(map(str,roots)),
                      "expanded_characteristic_coefficients":list(map(str,coefficients)),
                      "least_root":str(min(roots)),"historical_interval":source["isolating_interval"],
                      "strictly_inside_historical_interval":True,"identity_verified_over":"Q"})
    return {"schema":"Theory258B3ExactRootRefinement-v1","record_id":"coord-t197-rdic-b3-cd-three-halves",
            "source":{"path":path,"sha256":file_sha(ROOT/path)},"cases":cases,
            "proof":"Factor the displayed polynomials into the enumerated real linear factors. Their least roots are the unique negative listed factors. Exact interval comparisons preserve the old interval evidence.",
            "authority":"independently reconstructed exact polynomial/interval identities; underlying curvature matrix attribution remains source-scoped",
            "mathematical_claim_verified":True,"fresh_mathematical_result":True,
            "nonclaims":["no fresh curvature-matrix reconstruction","no change to the other two orbit intervals","no change to integral cell dimension","no historical coordinate rewrite"],
            "automatic_promotions":0,"main_adjudication_status":"pending"}


def run(write=False):
    rows=[r for r in selected() if r["collection"] in COLLECTIONS]
    require(Counter(r["collection"] for r in rows)=={"residual_signatures":500,"coordinates":47},"allocation changed")
    review=ObserverReview();out=[];errors=[]
    for row in rows:
        try: out.append(review.adjudicate(row))
        except (ValueError,KeyError,StopIteration,TypeError,IndexError) as e:
            errors.append({"record_id":row["record_id"],"exception":str(e),"semantic_review_complete":False})
    print(json.dumps({"reviewed":len(out),"roles":dict(Counter(r["kernel_id"] for r in out)),"errors":errors,"source_pins":len(review.s.pins)},indent=2))
    if write:
        require(not errors,"exceptions must receive source-local review before publication")
        require(all(review.s.verify_unchanged().values()),"source changed")
        for r in out:
            r["review_argument"]={"path":"theory258-observer-review.md","sha256":file_sha(ROOT/"theory258-observer-review.md")}
            r["selection_records_sha256"]=file_sha(ROOT/RECORDS)
        install(OUTPUT,("".join(json.dumps(r,sort_keys=True)+"\n" for r in out)).encode())
        receipt=root_refinement_receipt()
        install("adjudication/theory258/observer-root-refinement-v1.json",
                (json.dumps(receipt,indent=2,sort_keys=True)+"\n").encode())
        corrections={"schema":"Theory258CoordinateAdvisoryRefinements-v1",
                     "baseline_commit":BASELINE,"automatic_promotions":0,
                     "main_adjudication_status":"pending","historical_rows_rewritten":0,
                     "fresh_exact_identity_receipt":"adjudication/theory258/observer-root-refinement-v1.json",
                     "records":[{"record_id":r["record_id"],"original_payload_sha256":r["payload_sha256"],
                                 "original_coordinate":r["coordinate_contract"],
                                 "advisory_refinements":r["advisory_refinements"],
                                 "support_sources":r["support_sources"],"retained_claim":r["retained_claim"],
                                 "remaining_debt":r["remaining_debt"],"mathematical_claim_verified":False}
                                for r in out if r.get("advisory_refinements")]}
        install("adjudication/theory258/observer-coordinate-refinements-v1.json",
                (json.dumps(corrections,indent=2,sort_keys=True)+"\n").encode())
    return out,errors,review


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true")
    run(parser.parse_args().write)
