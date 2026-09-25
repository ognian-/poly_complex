"""Fresh Theory263 coordinate source-role review, not theorem recertification.

Only the frozen 47-row allocation is accepted. Sources are read-only snapshots;
all scalar projections below were individually inspected. No historical
generator, Lean build, corpus query, or old coordinate verdict is executed.
"""
from __future__ import annotations

import argparse
from collections import Counter
from copy import deepcopy
import gzip
import hashlib
import json
import re

from theory257_adjudication import ROOT, digest, file_sha, install, json_data
from theory257_interfaces import json_pointer
from theory257_role_kernels import SnapshotSources, require
from theory263_bulk_selection import BASELINE, MANIFEST, RECORDS, selected

OUT = "adjudication/theory263/coordinate-role-decisions-v1.jsonl.gz"
SUMMARY = "theory263-coordinate-review.json"
ARGUMENT = "theory263-coordinate-review.md"

# Kind, individually reviewed operative meaning, retained debt. These are fresh
# contracts for this allocation, not imports of earlier campaign verdicts.
CONTRACTS = {
    "coord-graph-index-orbits": ("graph", "Seven C2 orbit sizes of multiplication-graph indices -6..6 under second-factor inversion n -> -n; integer cardinalities, not cycle-class dimensions.", "The finite index window does not classify all curves or infer an equivariant algebraic-cycle constructor."),
    "coord-theta-curve-hodge": ("theta", "Complex Hodge dimensions h^(p,q) of the smooth genus-seven transverse theta-translate intersection in a principally polarized abelian threefold, p,q=0,1.", "Smooth transverse center required; these are not rational Hodge-class ranks or a genus-one small diagonal."),
    "coord-sp4-lagrangian-groupoid": ("sp4", "Integer counts [objects, arrows, components, isotropy order] for the Sp4(F3) action on its 40 Lagrangian planes; all group elements, including stabilizers, are retained as arrows.", "The coarse one-point orbit quotient does not preserve the 1296-element isotropy or an action-compatible higher-rank comparison."),
    "coord-t197-small-diagonal-invariant-chow": ("chow", "Codimensions 0..3 of the rational S3-invariant tautological Chow/Hodge packet of Bl_Delta(E^3); simultaneous inversion is +1 on this algebraic packet, so S3 x C2 gives [1,3,3,1].", "E is complex and End(E)_Q=Q; this is the non-CM receiver, not the Gaussian-CM packet, and not the entire Chow ring."),
    "coord-t197-rdic-b2-lazy-ollivier": ("ollivier", "Pairs [rational Ollivier curvature, integer edge multiplicity] on B2=P3 square at laziness 1/2: 4 edges at 1/12 and 8 at 1/6.", "Half-lazy Ollivier, nonlazy Ollivier, Forman, and Bakry-Emery observers are different; no observer interchange."),
    "coord-rdic-forman-d8": ("forman8", "Pairs [unweighted Forman edge curvature, multiplicity] for the 8-dimensional divisor box P3^8, with 34992 total edges.", "Finite d=8 distribution is not an arbitrary graph curvature law; the missing second-field axis must be restored in interpretation."),
    "coord-t3-ball-r2": ("tree", "Pairs [induced-graph vertex degree, multiplicity] in the radius-two ball of the 3-regular tree: six leaves and four degree-three vertices.", "The finite ball has boundary and is not itself 3-regular; no transfer of the infinite-tree curvature law."),
    "coord-t199-rdic-curvature-d4": ("forman4", "Pairs [Forman edge curvature, multiplicity] for the 4-dimensional divisor box P3^4, with 216 total edges.", "This is the finite d=4 specialization, not proof of a new all-dimensional law or an Ollivier observer."),
    "coord-t199-psl2-betti": ("psl2", "Von Neumann dimensions b0^(2)=0,b1^(2)=1/6 for the cellular Bass-Serre complex of PSL2(Z)=C2*C3, with stabilizer-weighted group trace.", "Not bare quotient Betti/Euler data; the same mathematical result recurs in coord-t201-bass-kernel and is not independent evidence."),
    "coord-t199-fano-degree": ("fano", "Common point and line incidence degrees [3,3] in the bipartite Fano building PG(2,2).", "Type-specific finite incidence degrees do not determine an arbitrary building or measurable overlap."),
    "coord-t199-fano-vertex-overlap": ("overlap", "Pairs [shared vertex count, unordered apartment-pair multiplicity] among 28 Fano apartments; the multiplicities sum to choose(28,2)=378.", "Vertex overlap differs from edge overlap; degree or spectral agreement does not recover apartment incidence."),
    "coord-t199-padic-p2": ("padic2", "Vertex counts at radii 0..4 in the valence-three Bruhat-Tits tree for PGL2(Q2).", "Finite balls retain the prime and radius and do not furnish a global higher-rank building comparison."),
    "coord-t199-padic-p3": ("padic3", "Vertex counts at radii 0..4 in the valence-four Bruhat-Tits tree for PGL2(Q3).", "Finite balls retain the prime and radius and do not furnish a global higher-rank building comparison."),
    "coord-t199-valuation-12": ("valuation", "Pairs [prime, valuation] for 12: v2=2,v3=1, a rank-one root-evaluation coordinate.", "The valuation packet is not a complete building point or a primality classifier."),
    "coord-t201-bass-kernel": ("bass", "Kernel von Neumann dimensions [0,1/6] of dd* on C0 and d*d on C1 in the C2*C3 cellular complex, with trace dimensions 5/6 and 1.", "These are not bare adjacency kernels; same result as coord-t199-psl2-betti, not independent evidence or a determinant-approximation theorem."),
    "coord-t201-tl-bar": ("tl", "Rows TL2(delta=2),TL2(delta=0),TL3(delta=2),TL3(delta=0); columns are rational normalized augmentation-bar homology dimensions in positive degrees 1,2,3.", "Integer-valued dimensions do not assert integral torsion-freeness; finite diagram-counting augmented algebras are not a full tube completion or subfactor standard invariant."),
    "coord-t201-dl-points": ("dl", "Point counts over F_(2^r), r=1..6, of the A1 open Deligne-Lusztig curve P1 minus P1(F2): 2^r-2.", "Use compact-support cohomology and ell-adic coefficients ell !=2 for trace interpretation; not a full local Langlands packet."),
    "coord-t201-a2-tower": ("a2", "Proper complete-flag counts for GL3 over F_(2^r), r=1..6; each is (q^2+q+1)(q+1) at q=2^r.", "This is the proper flag variety, not the open Coxeter A2 Deligne-Lusztig variety or an affine-flag sheaf equivalence."),
    "coord-t202-annular-rotation": ("annular", "Trace character of powers 0..5 of rotation on the five-dimensional delta=2 six-point link-pattern Gram quotient.", "Finite Gram radical is zero here; this is an annular module, not the entire annular category or standard invariant."),
    "coord-t202-residuals": ("residuals", "Historical governance counts: 32 listed rejected hostile controls and 12 listed successor residuals in the Theory202 campaign.", "Counts measure records, not mathematical theorems or current remaining debt; the residual list needs a separate companion source."),
    "coord-t228-sen-cusp": ("sen", "Finite cotangent pilot over Q[t]/(t^4), u=t^2,v=t^3: [target dimension4,image rank3,cokernel dimension1,smooth-control rank4].", "This truncated cusp separator is not a perfectoid or geometric Sen theorem; perfectoidness does not force the cotangent map surjective."),
    "coord-t228-positroid-duality": ("positroid", "F3 point counts 4 and 8 in the n=3,4 rank-one open positroid pilots and their orthogonal-complement images.", "Finite point bijections do not construct the schober, Radon functor, or categorical duality; inverse-transpose variance must persist."),
    "coord-t228-lean": ("lean", "Historical Lean receipt metadata: 47 declarations,16 theorems,0 unexpected axioms in the recorded build.", "This does not kernel-check every geometric claim represented by the campaign; no build is replayed here."),
    "coord-t229-normalizer": ("normalizer", "Finite full-normalizer order32, visible D8 order8, pointwise kernel order4, and ambient H1 kernel traces9,81 with gap72.", "Visible chamber action loses normalizer isotropy; finite trace separation is not an ambient measurable/building comparison."),
    "coord-t230-isotropy-character": ("character", "Characteristic-zero H1 character restricted to the residual C2 isotropy: [identity81,involution9,trivial multiplicity45,sign multiplicity36,trace gap72].", "This two-character decomposition is of the residual C2 action, not of the full order16 normalizer quotient. The H1 observer-minimal quotient is not universal."),
    "coord-t230-search": ("search", "Historical proposal counts:176 inherited+39 new=215 rules,33 retained candidates,6 masked recoveries,7 rejected erasure controls.", "Search counts and recovered expressions do not prove native constructions or make the masked examples independent training families."),
    "coord-t233-corpus": ("corpus233", "Historical pinned corpus-index metadata:38471 papers,2006 mirrored versions,2019 extractions,36 candidate cards.", "Not current mirror size, independent-source count, theorem count, or authority to ingest candidates automatically."),
    "coord-t235-U-congruence": ("congruence", "Finite U first congruence lift over Z/9 -> F3: group order6561,target order81,kernel order81.", "One finite congruence stage does not provide the entire p-adic inverse-limit comparison."),
    "coord-t235-periodic": ("periodic", "Formal orbit's numerical shadow: transvection on (Z/24)^2 has recorded period24 and its displayed 2x2 matrix has4 entries.", "Kernel-checked attribution is not a kernel proof of a native dg/Kahler enhancement, spherical monad, cut descent, or orbit universal property."),
    "coord-t235-base-change": ("basechange", "For A with non-zero-divisor pi and k=A/(pi), the special fibre of K(pi) has H0=k,H1=k and Tor1^A(k,k)=k, all rank-one free k-modules.", "Dimension axes require k to be a field; over general quotient rings interpret free rank. No arbitrary solid/perfectoid or inverse-limit comparison."),
    "coord-t236-semidirect": ("semidirect", "Finite difference-observer pilot:2 sets preserve the compared direct/dihedral difference multiset;1 hostile set does not.", "Observer equality on these sets does not identify group laws or prove a universal semidirect transfer."),
    "coord-t236-trajectories": ("trajectories", "Dataset metadata:306 raw records,1108 steps,368 rules,241 environment-valid records,65 preserved invalid records.", "Validity is typed execution, not proof; companion receipts are correlated and the 306 count is not effective independent sample size."),
    "coord-t236-lean": ("lean", "Historical Lean receipt metadata:87 declarations,41 theorems,0 unexpected axioms in the recorded build.", "Counts do not certify all native geometric receiver claims; no build or theorem reproof is performed here."),
    "coord-t237-hierarchy": ("hierarchy", "Frozen evaluation metadata:61 test records,179 test steps,hierarchical recovery50 versus flat51,delta -1.", "Retain the negative comparative result; the temporal test is not an independent whole-lineage holdout or proof of policy superiority."),
    "coord-t237-adjudication": ("adjud237", "Historical manual-ledger counts:59 candidate decisions,53 retrospective route reviews,1 retained flat-only counterexample,2 unrecovered censored routes.", "Review counts and repeated routes are not 112 independent mathematical proofs or current coverage."),
    "coord-t238-frozen-deck": ("deck", "Frozen16-client outcomes:7 exact-local,1 guarded-local,1 negative-control,6 conditional residual,1 unrecovered.", "Do not erase guards or count conditional/negative outcomes as unconditional construction successes."),
    "coord-t238-append": ("append", "Finite append-resolvent panel:16 clients,11 nonnormal,2 bases (2,3),8 moduli (2..9) per base.", "No uniform pseudospectral/asymptotic bound follows; common row-sum eigenvalues do not identify their resolvents."),
    "coord-t239-adjudication": ("adjud239", "Manual-ledger metadata:49 candidate decisions,3 macro decisions,0 automatic promotions.", "No theorem count, automatic admission, or independence inference from those record counts."),
    "coord-t241-higher": ("higher", "Ordered semistable boundary profile:ambient128,naive rank78,target49,joint127,intersection0,49 decomposable uniformizer boundary generators.", "Integral ordered-cover cycles and Q representation splitting are distinct; not descent, a singular regulator computation, or an indecomposable mixed sweep."),
    "coord-t241-corpus": ("corpus241", "Historical source-intake metadata:12 sources,5 source-scope resolutions,4 surprise adapters,4 false friends.", "These overlap in meaning and are neither independent-source evidence nor12 theorem verifications."),
    "coord-t246-exceptional": ("exceptional", "Fixed Fermat-octic dual-join residual:two multisets each90 character addresses,45 four-element rational Galois orbits,2 admissible 3+3 splits per address.", "Character support counts are not equations for all45 divisors, arbitrary-octic span, integral saturation, or a period comparison."),
    "coord-t246-benchmark": ("benchmark", "Historical v24 benchmark governance:15 standing hard obligations open,0 hard discharges,1 completed scoped Fermat instance.", "The three locally strengthened Hodge tests concern one child instance, not three standing discharges; no retrospective current-client status change."),
    "coord-t247-wave-intake": ("wave", "Wave33 inventory metadata:532 mined opportunity rows indexed,12 deep packets,0 automatic promotions.", "532 is not532 deep reads, independent mathematical discoveries, or promoted theorems."),
    "coord-t248-relative-graph": ("relative", "For one smooth split-sum octic pencil over its finite etale parameter cover:quotient degree8,genus3,4 central character lines,selected tangent kernel2,and671 common-annihilator monomials for the whole orbit.", "Degree/genus need the native geometric note, not its JSON alone. The old constant-unit zero-boundary guard applies to that old class, not Theory262's new variable-unit class; no nonsplit/global/full-orbit spread."),
    "coord-t250-residual-q-screen": ("qscreen", "Necessary first-IVHS screen of45 rational residual orbits:15 wholly killed,30 obstructed by a surviving multiplication target.", "First-order annihilation is not all-order integrability, a period comparison, or a cycle producer."),
    "coord-t251-contract-families": ("contracts", "Reviewed proposal-catalog metadata:v1/v2 contract counts29/30 and family counts25/26, retaining the pinned parent link.", "Contracts and families are proposal mechanisms, not automatically proved executable constructions or independent theorems."),
    "coord-t252-filtered-hensel": ("hensel", "Finite rational simple-root jet receiver Q[t]/(t^A):maximum tested A8,depth A-1 at most7,uniform gain1,2 positive polynomial families,3 hostile families.", "Branch constant a and derivative unit are essential. Lean is a conditional prefix kernel, not formalized concrete Hensel; no completion-level Q[[t]] root, PDE realization, or quadratic Newton rate."),
}


def shape(value):
    if not isinstance(value, list):
        return []
    require(not value or all(shape(x) == shape(value[0]) for x in value), "ragged coordinate")
    return [len(value)] + (shape(value[0]) if value else [])


class CoordinateReview:
    def __init__(self):
        self.s = SnapshotSources()

    def extract(self, kind, p):
        path = p["provenance"]["path"]
        anchors, extras, refinements = [], [], []
        operands = {}

        def native(filename, pointer):
            value = json_pointer(self.s.data(filename), pointer)
            ref = self.s.ref(filename, json_pointer=pointer)
            (anchors if filename == path else extras).append(ref)
            operands[filename + "#" + pointer] = value
            return value

        def at(pointer):
            return native(path, pointer)

        def text_anchor(filename, needle):
            contents = self.s.text(filename)
            require(needle in contents, "missing text anchor: " + filename + ": " + needle)
            start = contents.index(needle)
            ref = self.s.ref(filename, exact_text=needle, line=contents[:start].count("\n") + 1,
                             passage_sha256=hashlib.sha256(needle.encode()).hexdigest())
            (anchors if filename == path else extras).append(ref)
            return contents

        def refinement(kind, reason, **fields):
            refinements.append({"kind": kind, "reason": reason, **fields})

        if kind == "graph":
            value = at("/coordinates/1/values")
            require(at("/coordinates/1/carrier") == "Gamma_n,-6<=n<=6", "graph window")
            orbits = native("theory196-multiplication-graph-equivariance.json", "/orbits")
            require(value == list(map(len, orbits)), "orbit count")
            text_anchor("apoly/theory196_equivariant_cycles.py", "Second-factor inversion sends Gamma_n to Gamma_{-n}.")
        elif kind == "theta":
            value = at("/center_hodge")
            require(native("theory195-ppav-theta-curve.json", "/genus") == 7, "theta genus")
            native("theory195-ppav-theta-curve.json", "/center")
            require(at("/rational_Hodge_classes_inferred_from_Hodge_numbers") is False, "Hodge-rank firewall")
        elif kind == "sp4":
            value = [at("/" + key) for key in ("objects", "arrows", "components", "isotropy_order")]
            require(value[1] == value[0] * at("/acting_group_order"), "action groupoid arrows")
        elif kind == "chow":
            value = at("/S3_invariant_profile")
            require("End(E)_Q=Q for the stated full rational Hodge-class rank" in at("/guards"), "non-CM guard")
            require(at("/full_Chow_ring_claimed") is False and at("/C2_inversion_on_algebraic_packet") == "+1 in every codimension", "tautological C2 guard")
            refinement("receiver-guard-refinement", "Non-CM End(E)_Q=Q, not the distinct Gaussian-CM receiver; retain only the invariant tautological packet.")
        elif kind == "ollivier":
            require(at("/boxes/1/dimension") == 2, "B2")
            value = at("/boxes/1/ollivier_half_lazy_distribution")
        elif kind == "forman8":
            require(at("/enumerated_checks/7/dimension") == 8, "d8")
            value = at("/enumerated_checks/7/distribution")
        elif kind == "tree":
            require(at("/balls/1/radius") == 2, "radius2")
            value = at("/balls/1/degree_distribution")
            at("/conclusion")
        elif kind == "forman4":
            require(at("/dimensions/3/dimension") == 4, "d4")
            value = at("/dimensions/3/formula/distribution")
            require(value == at("/dimensions/3/enumeration/distribution"), "native reconstruction agrees")
        elif kind in ("psl2", "bass"):
            base = "/free_product_betti" if kind == "psl2" else "/l2_betti"
            value = [at(base + "/" + key) for key in ("b0", "b1")]
            at("/chain_trace_dimensions")
            if kind == "bass": at("/operator")
            refinement("shared-mathematical-family", "The Theory199 and Theory201 coordinates retain the same C2*C3 L2 Betti result, not independent confirmations.", related_ids=["coord-t199-psl2-betti", "coord-t201-bass-kernel"])
        elif kind == "fano":
            value = []
            for key in ("point_degrees", "line_degrees"):
                degrees = at("/" + key)
                require(set(degrees.values()) == {3} and len(degrees) == 7, "Fano type degrees")
                value.append(next(iter(degrees.values())))
        elif kind == "overlap":
            value = at("/vertex_overlap_distribution")
            n = at("/apartments")
            require(sum(pair[1] for pair in value) == n * (n - 1) // 2, "unordered apartment pairs")
        elif kind.startswith("padic"):
            prime = int(kind[-1]); clients = at("/clients")
            relevant = [r for r in clients if r["prime"] == prime]
            require([r["radius"] for r in relevant] == list(range(5)), "p-adic radii")
            require(all(r["valence"] == prime + 1 for r in relevant), "p-adic valence")
            value = [r["vertices"] for r in relevant]
        elif kind == "valuation":
            require(at("/clients/1/number") == 12, "valuation input")
            value = at("/clients/1/valuations"); at("/not")
        elif kind == "tl":
            value = [[at(base + "/" + str(degree)) for degree in (1, 2, 3)] for base in
                     ("/positive_controls/TL2_delta2", "/wall_separator/TL2_delta0", "/positive_controls/TL3_delta2")]
            value.append([native("theory201-tl3-bar-delta0.json", "/homology_dimensions/" + str(degree)) for degree in (1, 2, 3)])
            native("theory201-tl3-bar-delta0.json", "/receiver_guard")
            native("theory201-tl3-bar-delta0.json", "/inner_product_guard")
            text_anchor("apoly/theory201_campaign.py", 'tl_bar_packet(3,0,3)["homology_dimensions"]')
            text_anchor("apoly/theory201_math.py", "from fractions import Fraction as Q")
            text_anchor("apoly/theory201_math.py", "def rank_q(matrix):")
            refinement("additional-definition-provenance", "The cited theorem JSON does not contain the fourth homology row; the named TL3-delta0 native companion supplies it.")
            refinement("coefficient-refinement", "Z records integer dimensions; no integral bar-homology torsion statement follows.")
        elif kind == "dl":
            require(at("/rows/0/q") == 2, "DL q2")
            tower = at("/rows/0/point_tower")
            require([r["r"] for r in tower] == list(range(1, 7)), "DL r1..6")
            value = [r["points"] for r in tower]
        elif kind == "a2":
            tower = at("/q2")
            require([r["r"] for r in tower] == list(range(1, 7)), "A2 r1..6")
            value = [r["flags"] for r in tower]
        elif kind == "annular":
            value = at("/rotation_character"); at("/guard")
            require(at("/delta") == 2 and at("/gram_rank") == 5 and at("/gram_radical_dimension") == 0, "annular receiver")
        elif kind == "residuals":
            controls = at("/controls")
            require(all(r["rejected"] for r in controls), "hostiles rejected")
            value = [len(controls), len(native("theory202-successor-residuals.json", "/open"))]
            refinement("additional-definition-provenance", "The open12 count is absent from the cited hostile JSON; its explicit native residual-list companion supplies it.")
        elif kind == "sen":
            base = "/counterobserver_clients/perfectoid_sen/exact_pilot"
            value = [at(base + "/" + key) for key in ("target_dimension", "image_rank", "cokernel_dimension", "smooth_control_rank")]
            require(at(base + "/truncation") == "Q[t]/(t^4)", "finite Sen pilot")
        elif kind == "positroid":
            pilots = at("/schober_cut_adapter/finite_exact_pilots")
            require([r["n"] for r in pilots] == [3, 4] and all(r["field"] == "F_3" for r in pilots), "positroid receiver")
            value = [r["source_count"] for r in pilots]
        elif kind == "lean":
            value = [at("/declaration_count"), at("/theorem_count"), len(at("/unexpected_axioms"))]
            refinement("authority-metadata-only", "Declaration/theorem/axiom counts describe a recorded Lean build, not kernel proof of each campaign coordinate or native realization.")
        elif kind == "normalizer":
            base = "/normalizer_Hecke_separator"
            traces = at(base + "/kernel_H1_traces")
            value = [at(base + "/" + key) for key in ("full_normalizer_order", "visible_D8_order", "pointwise_kernel_order")]
            value += [min(traces), max(traces), at(base + "/trace_gap")]
        elif kind == "character":
            base = "/LinkRestrictionWithNormalizerIsotropy"
            traces = at(base + "/action_groupoid/kernel_H1_traces")
            total = at(base + "/action_groupoid/ambient_H1_rank")
            decomp = at(base + "/observer_relative_minimum/H1_character_decomposition_over_Q")
            require(at(base + "/observer_relative_minimum/residual_isotropy_order") == 2, "C2 isotropy character")
            value = [total, min(traces), decomp["trivial_multiplicity"], decomp["sign_multiplicity"], total - min(traces)]
            require(value[2] + value[3] == total and value[2] - value[3] == min(traces), "character normalization")
        elif kind == "search":
            value = [at("/" + key) for key in ("inherited_rule_count", "new_rule_count", "rule_count", "retained_candidate_count")]
            masked, controls = at("/masked_recovery"), at("/hostile_erasure_controls")
            require(all(r["recovered"] for r in masked) and all(r["verdict"] == "reject" for r in controls), "search outcome counting")
            value += [len(masked), len(controls)]
        elif kind == "corpus233":
            value = [at("/corpus_index/" + key) for key in ("papers", "mirrored_versions", "extractions", "candidate_cards")]
        elif kind == "congruence":
            value = [at("/U_F3_CayleyCongruence/first_congruence_lift/" + key) for key in ("order", "reduction_target_order", "kernel_order")]
        elif kind == "periodic":
            numerical = at("/PeriodicDGOrbitReceiver/numerical_shadow")
            require(numerical == "(Z/24)^2 with transvection [[1,0],[1,1]]", "numerical matrix")
            matrix = json.loads(numerical[numerical.index("[["):])
            value = [at("/PeriodicDGOrbitReceiver/numerical_order"), sum(map(len, matrix))]
            at("/PeriodicDGOrbitReceiver/native_debt")
            refinement("authority-refinement", "Historical kernel-checked label is not native dg enhancement authority; numerical matrix entry count and formal orbit are the retained roles.")
        elif kind == "basechange":
            require(at("/UniversalKPiSquare/homology/after") == {"H0": "k", "H1": "k"}, "special fibre modules")
            require(at("/UniversalKPiSquare/universal_coefficient_residual") == "Tor_1^A(k,k)=k", "Tor module")
            at("/UniversalKPiSquare/base")
            value = [1, 1, 1]
            refinement("axis-refinement", "For general k=A/(pi), replace dimension by rank of the displayed free k-module; dimension is valid after specifying k is a field.", reviewed_labels=["free-k-rank-H0", "free-k-rank-H1", "free-k-rank-Tor1"])
        elif kind == "semidirect":
            base = "/exact_pilots/SemidirectDifferenceTransfer"
            clients = at(base + "/preserved_clients"); hostile = at(base + "/hostile")
            require(all(r["observer_preserved"] for r in clients) and hostile["observer_preserved"] is False, "difference observer outcomes")
            value = [len(clients), int(not hostile["observer_preserved"])]; at(base + "/guard")
        elif kind == "trajectories":
            value = [at("/statistics/" + key) for key in ("raw_records", "steps", "rules", "environment_valid_records")]
            value += [value[0] - value[3]]
        elif kind == "hierarchy":
            value = [at("/split/" + key) for key in ("test-records", "test-steps")]
            value += [at("/equal-checker-budget-planning/summary/" + key + "/recovered") for key in ("hierarchical", "flat")]
            value += [at("/assessment/hierarchical-recovery-delta-versus-flat")]
            require(value[-1] == value[2] - value[3], "negative hierarchy delta")
        elif kind == "adjud237":
            value = [len(at("/" + key)) for key in ("candidate_adjudications", "retrospective_route_reviews")]
            value += [at("/route_review_counts/" + key) for key in ("retain-flat-only-counterexample", "retain-unrecovered-censored")]
        elif kind == "deck":
            value = [len(at("/clients"))] + [at("/outcome_counts/" + key) for key in ("recovered-exact-local", "recovered-guarded-local", "recovered-negative-control", "conditional-residual", "unrecovered")]
            require(sum(value[1:]) == value[0], "deck outcomes")
        elif kind == "append":
            clients = at("/AppendResolventFamily/clients")
            bases = sorted({r["base"] for r in clients})
            require(bases == [2, 3] and all(sorted(r["modulus"] for r in clients if r["base"] == b) == list(range(2, 10)) for b in bases), "append finite domain")
            value = [len(clients), sum(r["nonnormal"] for r in clients), len(bases), len(clients) // len(bases)]
            require(value[:2] == [at("/AppendResolventFamily/client_count"), at("/AppendResolventFamily/nonnormal_count")], "append totals")
            at("/AppendResolventFamily/guard")
        elif kind == "adjud239":
            value = [len(at("/" + key)) for key in ("candidate_adjudications", "macro_adjudications")] + [at("/automatic_promotions")]
        elif kind == "higher":
            value = [at("/finite_exact_test/" + key) for key in ("ambient_coordinates", "naive_rank", "target_rank", "joint_rank", "intersection_rank")]
            construction = at("/uniformizer_boundary_construction/augmentation")
            require("0<=b,c<7, gives 49 boundary classes" in construction, "constructed49")
            value += [int(re.search(r"gives (\d+) boundary classes", construction).group(1))]
            at("/uniformizer_boundary_construction/branch"); at("/uniformizer_boundary_construction/coefficient_scope")
        elif kind == "corpus241":
            value = [len(at("/" + key)) for key in ("sources", "source_resolutions", "surprise_adapters", "false_friends")]
        elif kind == "exceptional":
            value = [at("/exceptional_multisets/" + str(i) + "/address_count") for i in (0, 1)]
            passage = "They form 45 four-element Galois\norbits."
            text_anchor("theory246-fermat-join-closure.md", passage)
            incidence = at("/exceptional_split_incidence")
            require(incidence == {"2": sum(value)}, "split incidence")
            value += [int(re.search(r"form (\d+) four-element", passage).group(1)), int(next(iter(incidence)))]
            refinement("additional-definition-provenance", "The two multiset counts and split incidence are in the JSON; the named join-closure note explicitly supplies the45 four-element Galois-orbit count.")
        elif kind == "benchmark":
            contents = text_anchor(path, "**completed special-fibre instance** but **zero standing hard discharges**")
            hodge = len(re.findall(r"^\| Classical Hodge:", contents, re.M))
            other = len(re.findall(r"Four unchanged-open sentinels\.", contents))
            require(hodge == 3 and other == 3, "standing benchmark rows")
            text_anchor(path, "We record\nthat success as a scoped child instance")
            value = [hodge + 4 * other, 0, 1]
            refinement("metadata-scope", "One completed scoped child instance is not a hard discharge; this is historical v24 governance, not current benchmark evaluation.")
        elif kind == "wave":
            value = [at("/" + key) for key in ("mined_opportunity_count", "deep_packet_count", "automatic_promotions")]
        elif kind == "relative":
            text_anchor("theory248-relative.md", "has a degree-eight\nanti-diagonal quotient")
            text_anchor("theory248-relative.md", "The quotient has genus three.")
            value = [8, 3, len(at("/relative_H_projected_Hodge_addresses")), at("/relative_tangent/kernel_on_orbit_complex_span"), at("/single_orbit_common_annihilator_monomials")]
            text_anchor("theory248-relative.md", "log(2)\\operatorname{cl}(\\mathcal S_t)")
            refinement("additional-definition-provenance", "Native MD supplies quotient degree8/genus3; JSON alone supplies only4,2,671.")
            refinement("historical-guard-scope", "The selected historical constant-unit collision-boundary guard is about S_t dot{2}; it is not a no-go for the later variable-unit graph construction.")
        elif kind == "qscreen":
            value = [at("/" + key) for key in ("rational_orbit_count", "first_order_kernel_count", "first_order_obstructed_count")]
            require(value[1] + value[2] == value[0], "first order partition")
        elif kind == "contracts":
            parent = at("/parent_path"); expected = at("/parent_sha256")
            self.s.raw(parent, expected)
            value = [native(parent, "/audit/contracts"), at("/audit/contracts"), native(parent, "/audit/families"), at("/audit/families")]
        elif kind == "hensel":
            contents = text_anchor(path, "an **exact fixed point in `R_A` after at most `A−1` returns**")
            text_anchor(path, "with saturation at `t^A=0`")
            start, end = contents.index("| Equation and branch |"), contents.index("The `A=8` square-root vector")
            table = contents[start:end]
            rows = [line for line in table.splitlines() if line.startswith("| `x")]
            targets = [int(n) for row in rows for n in re.search(r"\| `([0-9,]+)` \|", row).group(1).split(",")]
            text_anchor(path, "Three hostiles are kept distinct:")
            text_anchor(path, "Lean does **not** prove the Hensel polynomial evaluator")
            maximum = max(targets)
            value = [maximum, maximum - 1, 1, len(rows), 3]
            refinement("conditional-formal-boundary", "Finite jet theorem and exact examples are separate from the conditional Lean prefix kernel; no unrestricted Causal instantiation or completion-level Hensel claim.")
        else:
            raise ValueError("unreviewed extraction kind")

        field_labels = {"forman8": ["curvature", "multiplicity"], "tree": ["degree", "multiplicity"], "forman4": ["curvature", "multiplicity"], "overlap": ["vertex-overlap", "unordered-pair-multiplicity"], "valuation": ["prime", "valuation"]}
        if kind in field_labels:
            refinement("axis-refinement", "Historical row-pair axis is absent or incomplete; retain both fields explicitly.", axis=1, reviewed_labels=field_labels[kind])
        if kind == "tl":
            refinement("axis-refinement", "Second axis must specify positive bar homology degrees1,2,3.", axis=1, reviewed_labels=[1, 2, 3])
        if kind in {"residuals", "search", "corpus233", "trajectories", "hierarchy", "adjud237", "deck", "adjud239", "corpus241", "wave", "contracts"}:
            refinement("metadata-scope", "Counts describe a pinned historical inventory/evaluation/ledger; not independent mathematical evidence or theorem authority.")
        return value, anchors, extras, operands, refinements

    def adjudicate(self, row):
        p, occurrence = self.s.selected_occurrence(row)
        require(row["collection"] == "coordinates" and p["id"] in CONTRACTS, "unallocated coordinate")
        kind, meaning, debt = CONTRACTS[p["id"]]
        path = p["provenance"]["path"]
        source = self.s.text(path) if path.endswith(".md") else self.s.data(path)
        cited = p["provenance"].get("source_sha256", p["provenance"].get("source_digest"))
        pin_kind = "raw-byte-sha256" if cited == self.s.pins[path] else "embedded-semantic-digest" if isinstance(source, dict) and cited == source.get("digest") else None
        require(pin_kind is not None, "cited native source digest mismatch")
        require(shape(p["values"]) == p["shape"] and digest(p["values"]) == p["raw_value_hash"], "value shape/hash mismatch")
        require(p["shape_hash"] in (digest(p["shape"]), digest({"type": p["coordinate_type"], "shape": p["shape"], "symmetry": p["symmetry"]}), digest({"coordinate_type": p["coordinate_type"], "shape": p["shape"], "symmetry": p["symmetry"]})), "unrecognized historical shape-hash convention")
        value, anchors, extras, operands, refinements = self.extract(kind, p)
        require(value == p["values"], "selected value differs from native projection: " + p["id"])
        return {"schema": "Theory263CoordinateSourceRole-v1", "baseline_commit": BASELINE,
                "record_id": row["record_id"], "collection": "coordinates", "stratum": row["stratum"],
                "payload_sha256": row["payload_sha256"], "selected_payload": p,
                "theory263_review_stage": "CoordinateReview", "kernel_id": "individually-reviewed-coordinate-extraction",
                "review_complete": True, "record_role_verified": True,
                "disposition": "source-role-verified-with-retained-guards",
                "reviewed_claim": meaning, "retained_claim": meaning, "operative_claim": meaning,
                "retained_debt": [debt, "Underlying mathematical authority is historical attribution, not recertified or promoted by this review."],
                "reviewed_carrier": p["carrier"], "original_coefficient": p["coefficient"], "original_axes": p["axes"],
                "axes_and_coefficient_interpretation": meaning, "original_authority": p["authority"],
                "underlying_claim_authority": "historical attribution only: " + p["authority"],
                "native_operands": operands, "source_provenance": {"cited_digest": cited, "interpretation": pin_kind, "value_anchors": anchors},
                "support_sources": [occurrence, self.s.ref(path)] + anchors + extras,
                "advisory_refinements": refinements, "mathematical_claim_verified": False, "math_claim_verified": False,
                "fresh_mathematical_result": False, "automatic_promotions": 0, "historical_full_computation_replayed": False,
                "authority": "advisory source-role review only, not theorem verification", "main_adjudication_status": "pending"}


def run(write=False):
    rows = [r for r in selected() if r["collection"] == "coordinates"]
    require(len(rows) == 47 and {r["record_id"] for r in rows} == set(CONTRACTS), "fresh47 allocation mismatch")
    reviewer = CoordinateReview(); records, errors = [], []
    for row in rows:
        try:
            records.append(reviewer.adjudicate(row))
        except (ValueError, KeyError, FileNotFoundError, TypeError, IndexError, AttributeError) as error:
            errors.append({"record_id": row["record_id"], "error": str(error), "status": "unsupported-withheld"})
    hostiles = []
    for key, value in (("values", [7]), ("carrier", "K3 surface"), ("coefficient", "F2"), ("axes", []), ("authority", "formally verified")):
        changed = deepcopy(rows[0]); changed["payload"][key] = value
        try:
            reviewer.adjudicate(changed)
        except ValueError:
            hostiles.append("reject-tampered-" + key)
        else:
            raise ValueError("changed selected payload accepted")
    require(all(reviewer.s.verify_unchanged().values()), "source changed during review")
    summary = {"schema": "Theory263-coordinate-source-role-summary-v1", "baseline_commit": BASELINE,
               "allocated": len(rows), "completed": len(records), "record_role_verified": sum(r["record_role_verified"] for r in records),
               "exceptions": errors, "reviewed_role_rejections": [], "mathematical_claims_verified": 0,
               "fresh_mathematical_results": 0, "automatic_promotions": 0,
               "selection_manifest_sha256": file_sha(ROOT / MANIFEST), "selected_records_sha256": file_sha(ROOT / RECORDS),
               "exact_selected_coordinate_ids": sorted(CONTRACTS), "source_pins": reviewer.s.pins,
               "advisory_refinement_rows": sum(bool(r["advisory_refinements"]) for r in records),
               "advisory_refinement_kinds": dict(Counter(f["kind"] for r in records for f in r["advisory_refinements"])),
               "hostile_rejections": hostiles, "historical_generators_executed": 0, "Lean_builds_replayed": 0,
               "reviewer_context": "Fresh allocation source readings; prior261 implementation pattern inspected, no prior coordinate verdicts used; Theory263 corpus/Hodge lane completed before this source-role assignment.",
               "main_adjudication_status": "pending"}
    if write:
        install(OUT, gzip.compress("".join(json.dumps(r, sort_keys=True) + "\n" for r in records).encode(), mtime=0))
        summary.update(decision_records=OUT, decision_records_sha256=file_sha(ROOT / OUT),
                       code_pins={p: file_sha(ROOT / p) for p in ("apoly/theory263_coordinates.py", "apoly/theory263_bulk_selection.py", "apoly/theory257_role_kernels.py", "apoly/theory257_interfaces.py", "apoly/theory257_adjudication.py")},
                       argument_pins={ARGUMENT: file_sha(ROOT / ARGUMENT)})
        install(SUMMARY, json_data(summary))
    print(json.dumps({k: v for k, v in summary.items() if not k.endswith("pins") and k != "exact_selected_coordinate_ids"}, indent=2))
    return records, summary, reviewer


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
