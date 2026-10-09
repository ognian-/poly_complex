"""Register advisory discoveries immediately, before mathematical promotion."""
from pathlib import Path
from hashlib import sha256
import importlib.util
import json

R = Path(__file__).resolve().parents[3]


def read(path):
    return json.loads((R / path).read_text())


def pin(path):
    data = (R / path).read_bytes()
    return dict(path=path, bytes=len(data), sha256=sha256(data).hexdigest())


scope = read("campaign-code/theory365/execution-scope-v1.json")
spec = importlib.util.spec_from_file_location("continuity", R / "campaign-code/theory365/discovery-prep/common.py")
common = importlib.util.module_from_spec(spec)
spec.loader.exec_module(common)
parents, inherited, _, _ = common.inventory(scope)
facets = []


def add(identity, requested, question, tests, guards, lines, query):
    resolved = []
    for label in requested:
        if label in parents:
            resolved.append(label)
        elif label in inherited:
            resolved.extend(inherited[label]["parents"])
        else:
            raise ValueError("Unknown requested parent/facet: " + label)
    facets.append(dict(
        facet_id=identity, parents=sorted(set(resolved)), requested_parent_or_facet_labels=requested,
        question=question, tests=tests, guards=guards, watch_lines=lines, watch_query=query,
        watch_inputs=[identity, "theory365-publication.json", "theory365-source-context-manifest-v1.json"],
        status="pending root receiver-local adjudication", authority="Accepted persistent research question; no theorem or native construction admitted",
        automatic_promotions=0,
    ))


geometry = read("campaign-code/theory365/geometry/prospective-leads-v2.json")
for lead in geometry["leads"]:
    add(lead["facet_id"], lead["parents"], lead["question"],
        ["Construct the literal source and target with exact coefficient, field and marking data.",
         "Prove or falsify the proposed comparison, retaining geometric versus rational/integral/native distinctions.",
         "Preserve all broader target obligations and useful alternate routes."],
        ["Named actual receiver and source maps required; rank/eigenvalue agreement is insufficient.",
         "The C5 primitive CM receiver is an inherited input, not new work; C7 remains a separate proposed receiver.",
         "Nonphysical integral lattice calculations do not provide physical native84/GL10 markings or algebraic surfaces."],
        ["compiler", "hodge", "poly", "integral"],
        "primitive cyclotomic genus three integral deck discriminant gluing actual target correspondence " + lead["facet_id"].replace("-", " "))
add("t365-full-deck-common-resolution-question",
    ["compiler-global-retained-choice", "retained-splitting-parallel-transfer", "poly-snc-integral-weight-comparison", "hodge-kuga-satake-tensor"],
    "Can blowing up the actual six Eckardt points and nine strict Fermat orbit lines produce a smooth full81-deck-equivariant common resolution dominating the retained line blowup, with exact Chow comparisons and retained choices?",
    ["Verify all orbit intersections and separation of strict transforms in exact local charts.",
     "Prove principalization of each original line ideal and the actual domination maps.",
     "Retain over-Q Artin–Tate versus over-K split Tate data, and correct motive/nilpotence bounds in any projector repair."],
    ["Actual nine-line orbit and six-point centers, not an arbitrary invariant resolution.",
     "Over Q the proposed exceptional rank15 object is Artin–Tate, with nine trivial and six quadratic-sign summands; verify this before admission.",
     "Rational averaging and fullG smooth carrier do not provide integral/native/MHS markings or a standing target correspondence."],
    ["compiler", "hodge", "poly"], "Fermat Eckardt orbit line blowup equivariant common resolution Artin Chow projectors")

clock_parents = ["object-variety-law-adapter", "object-jacobian-metric-gamma-rdic", "gamma-stein-jump", "gamma-stein-charts", "foxh-positive-heat-producer", "eml-generator-laws"]
add("t365-original-selected-total-variation-question", clock_parents,
    "Can actual Gamma log-scale smoothing upgrade the same original-clock GEM truncation to geometric total variation, including the genuinely selected law and its exact normalization?",
    ["Prove an exact L1 scale-derivative bound on the actual Gamma density.", "Control the actual correlated remaining stick mass divided by the retained mixing scale, without a false Beta tail law.", "Transport through the bounded actual selection weight, retaining the heavy-tail and parameter domains."],
    ["Same original Levy clock and actual Gamma–GEM realization.", "Open fractional moment range and required inverse mixing moments; no finite first moment.", "Approximation is distinct from finite algebraic law equality or entropy continuity."],
    ["gamma", "foxh", "object-per-dimension", "eml"], "Gamma scale smoothing Dirichlet mean GEM total variation correlated stick tail")
add("t365-selected-compact-score-question", clock_parents,
    "Can bounded compact-support selected-density score tests characterize the actual selected clock law among all probabilities on the positive half-line without the earlier inverse-selection-weight integrability premise?",
    ["Use the actual positive smooth selected density and derive its compact-test operator.", "Prove arbitrary-probability distributional uniqueness and identify endpoint/domain exclusions.", "Preserve the prior exponential-test theorem and its guard as a distinct valid receiver."],
    ["Actual selected density, actual normalization, C1 compact tests in (0,infinity).", "No atom at zero, negative-domain cast or hidden inverse-weight assumption.", "Density-score characterization is not a finite-jet/native identifiability certificate."],
    ["gamma", "object-per-dimension", "eml"], "positive selected density compact support Stein score probability distributional uniqueness flux")
add("t365-clock-channel-cb-approximation-question",
    ["gamma-native-finite-ancilla", "gamma-diffuse-torus-subordination", "rdic-normalized-diffuse-gamma", "ricci-spectral-rdic-bridge", "semigroup-difference-regularity", "object-jacobian-metric-gamma-rdic"],
    "Does the new actual-law total-variation bound give a uniform completely bounded approximation of the same heat-subordinated normal channels with arbitrary von Neumann ancillas?",
    ["Define both actual law-integrated UCP channels on the same heat carrier.", "Prove the uniform amplification bound with the explicit probability-TV convention.", "Supply a hostile demonstrating why small TV/cb error alone does not grant relative-entropy continuity."],
    ["Same normal spatial carrier and heat semigroup; no clock replacement.", "Strong/ultraweak integration and all amplification domains stated.", "No entropy-continuity or optimal-decay claim follows merely from channel norm."],
    ["gamma", "rdic", "spectral", "object-per-dimension"], "subordinated heat channel total variation completely bounded normal ancilla approximation")
add("t365-full-metric-variational-question",
    ["ricci-normalized-spectral-trace-choice", "ricci-spectral-rdic-bridge", "gamma-relative-optimal-entropy", "object-jacobian-metric-gamma-rdic", "poly-affine-metric-distortion", "metric-attachment-response"],
    "Can actual full graph metric and weighted Dirichlet form supply addressed variational spectral/entropy bounds with full metric data, rather than flat-coordinate eigenpairs or determinant-only objects?",
    ["Use the actual graph metric, inverse, volume and independent test functions.", "Derive valid Rayleigh/entropy inequalities with exact domains and direction of bounds.", "Retain absent exact eigenpairs, optimal constants and original native realization obligations."],
    ["Full tensor and declared normalized trace; determinant equality does not imply isometry.", "Original clock, actual semigroup and receiver-local norm/constants.", "Finite arithmetic enclosures do not prove arbitrary analytic regularity."],
    ["rdic", "spectral", "poly", "object-per-dimension"], "full graph metric variational Rayleigh Ritz weighted Dirichlet spectral entropy")
add("t365-finite-FoxH-pole-multiplicity-question", clock_parents,
    "Can the nonzero s log s term of the actual original clock force unbounded integer pole multiplicity in original and selected moment continuations, excluding a single finite Gamma-ratio Mellin/Fox-H family while retaining positive mixtures?",
    ["Prove controlled all-order actual small-s logarithmic asymptotics with branch and remainder estimates.", "Derive genuine meromorphic moment continuation and exact nonzero highest pole coefficients; verify reciprocal-Gamma cancellation.", "Compare with the bounded pole multiplicity of the literal finite Gamma quotient under allowed scaling/prefactors, separately treating selected weighting."],
    ["Positive u and the actual original clock; no moment outside its literal convergence strip is claimed finite.", "Continuation, density and Laplace Mellin conventions must be distinguished.", "Finite Gamma-ratio exclusion does not exclude mixtures, infinite limits, convolutions or broader multivariate Fox-H representations."],
    ["gamma", "foxh", "object-per-dimension", "eml"], "Mellin continuation logarithmic asymptotic pole multiplicity finite Fox H Gamma quotient")

add("t365-free-Magnus-history-question",
    ["376-fold-full-tail-history", "376-object-retained-transition", "group-tree-path-presentation", "ordered-circuit-work2-relift", "recorder-native-chain-forcing-observer"],
    "Can a coherent free-word/ordered-series prefix observer give a faithful updateable port on actual full-tail recorder states while keeping initialized reachability separate?",
    ["Compare the actual admitted xyyx/yxxy pair through Magnus degrees zero to three.", "Prove finite-word faithfulness and exact update composition.", "Supply full-tail prefix compatibility and distinguish its inverse limit from an unweighted infinite product."],
    ["No fixed truncation is universally faithful.", "Actual admitted histories versus initialized reachable states remain distinct.", "Free-history observation does not itself give original group/exterior/native machine maps."],
    ["fold", "object-per-dimension", "work2", "poly", "compiler"], "free Magnus ordered history prefix inverse limit faithful finite word recorder")
add("t365-simultaneous-history-prism-question",
    ["recorder-simultaneous-routing", "recorder-native-chain-forcing-observer", "376-compiler-swept-prism", "376-poly-whole-box-map", "t356-true-recorder", "dispatch-recorder-native-compiler-adapter"],
    "Can the actual guarded-history mean-corrected vertical transport be reconstructed simultaneously on all frozen branches with a common smooth route, singular prism and chosen-force identity?",
    ["Verify actual source and target rectangle separation across mixed prefix lengths.", "Construct common planar envelope, separated height cutoffs and all branchwise path conditions.", "Derive complete singular prism and forcing identities, retaining native address, all-time precision and prescribed-force debt."],
    ["All actual frozen branches, not a renamed branch161 test.", "Geometric neighborhood separation, endpoint floor and full history guards.", "Chosen force is not prescribed or unforced; native cubical seam addresses require their own maps."],
    ["fold", "compiler", "poly", "rdic", "object-per-dimension"], "guarded history simultaneous vertical transport disjoint rectangles smooth route singular prism")
add("t365-original-cubical-exterior-question",
    ["exterior-schreyer-general-transfer", "poly-work2-polynomial-extension", "t356-source-filtration", "compiler-general-higher-fillers"],
    "Can the actual integral quadratic exterior segment (2e01,e12) enter the original cubical coordinate cup algebra through literal cell addresses and Serre signs, retaining the coefficient2 Smith defect and polynomial extension?",
    ["Construct literal native coordinate cochains and their cup products with exact differential signs.", "Compare the genuine integral segment and its coefficient2 torsion through actual original cells.", "Prove or falsify polynomial coefficient extension and independently check noncommuting-generator restrictions."],
    ["Actual original cubical cells and integral coefficients, not a changed Heis graph.", "Source field Groebner machinery alone does not provide integral descent.", "Exterior commutativity does not preserve a faithful nonabelian generator map."],
    ["poly", "work2", "integral", "exterior", "compiler"], "cubical Serre cup exterior integral coefficient two Smith polynomial extension")
add("t365-Heisenberg-central-killing-comparison-question",
    ["t361-heis-native-filtered-comparisons", "group-tree-path-presentation", "poly-work2-polynomial-extension", "compiler-general-higher-fillers", "t356-affine-native-chain", "exterior-schreyer-general-transfer"],
    "Does the actual Heisenberg mapping-torus projection to T2 give a genuine integral chain comparison into the original subdivided cubical receiver, explicitly killing the central generator and higher homology?",
    ["Prove the actual projection respects the shear gluing and original cell coordinates.", "Check the full untruncated group-ring chain map, variance and multiplication order.", "Compute actual H1/H2/H3 effects and preserve the obstruction to faithful noncommuting transport."],
    ["Actual central-killing quotient z to1, not a faithful Heis embedding.", "Actual original3x3 subdivision and retained Serre/boundary conventions.", "Changed source higher carrier and original target remain distinct objects."],
    ["poly", "work2", "integral", "discrete-lie", "compiler"], "Heisenberg mapping torus projection torus Koszul cubical integral central killing chain map")

target = "campaign-code/theory365/root/persistent-discovery-questions-v1.json"
document = dict(schema="Theory365PersistentDiscoveryQuestions-v1", facets=facets,
                inherited_complete_scope=pin("campaign-code/theory365/execution-scope-v1.json"),
                geometry_origin=[pin("campaign-code/theory365/geometry/prospective-leads-v1.json"), pin("campaign-code/theory365/geometry/prospective-leads-v2.json")],
                authority="Immediate persistent questions from advisory source/search discoveries; no promotion.", automatic_promotions=0)
assert not (R / target).exists()
(R / target).write_text(json.dumps(document, sort_keys=True, indent=2, ensure_ascii=False) + "\n")
ledger = R / "discovery-frontier/commitments-v1.jsonl"
count = len(ledger.read_bytes().splitlines())
assert count == 635
event = dict(schema="ResearchCommitmentEvent-v1", sequence=count + 1, event="change",
             scope_id=scope["scope_id"], reason="Register every accepted new source-led cross-line question immediately; all remain pending root mathematics.",
             persistent_candidate_extensions=facets,
             changes=dict(commitment_ids=sorted({p for f in facets for p in f["parents"]}), inputs=[f["facet_id"] for f in facets], lines=sorted({line for f in facets for line in f["watch_lines"]})),
             evidence=[pin(target)], automatic_promotions=0)
with ledger.open("a") as handle:
    handle.write(json.dumps(event, sort_keys=True) + "\n")
print("Registered", len(facets), "new pending facets at event", count + 1)
