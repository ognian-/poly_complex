"""Build root-reviewed mathematical publication inputs; does not publish."""
import json
from pathlib import Path
from hashlib import sha256

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "campaign-code/theory441/root"
BASE = "campaign-code/theory441/"


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def save(name, value):
    path = OUT / name
    raw = (json.dumps(value, indent=2, ensure_ascii=False, sort_keys=True) + "\n").encode()
    if path.exists() and path.read_bytes() != raw:
        raise ValueError("Immutable conflict: " + str(path))
    path.write_bytes(raw)


def pins(*paths):
    return [pin(BASE + p) for p in paths]


k3ev = pins("k3/manuscript-v2.md", "k3/CLAIMS.md",
            "k3-source/receiver-comparison-v1.md", "k3-source/source-anchors-v1.json",
            "review-k3/manifest-v2.json")
thetaev = pins("k3-source/manifest-v2.json", "k3-source/adapter-receipt-v1.json",
               "k3-source/service-candidate-v2.json", "review-k3/manifest-v2.json")
oev = pins("octic/manuscript-v3.md", "octic/partition-arithmetic-proof-v1.md",
           "octic/partition-arithmetic-output-v1.json",
           "review-octic-independent/manifest-v2.json")
hev = pins("octic/partition-witness-output-v1.json",
           "review-octic-independent/partition-reconstruction-output-v1.json",
           "octic/service-contract-v2.json")
mev = pins("octic/manuscript-v3.md", "octic/prior-art-v1.md",
           "octic/source-pins-v1.json", "review-octic-independent/whole-paper-review-v1.md")
families = {
    "k3": ("paper-detour-k3-explicit-nikulin-abelian-bridge", "t435-k3-paper-family"),
    "octic": ("paper-detour-octic-orbit-lattice-marking", "t435-octic-paper-family"),
    "moving": ("paper-detour-curved-octic-integral-descent-extension", "t435-moving-paper-family"),
}
records = []


def record(ident, line, statement, receiver, authority, guards, residual, test, evidence, services=()):
    parent, family = families[line]
    records.append(dict(
        id=ident, statement=statement, actual_receiver=receiver,
        authority_class=authority, guards=guards, remaining_operand=residual,
        next_exact_test=test, evidence=evidence, callable_services=list(services),
        parents=["hodge-kuga-satake-tensor", "compiler-definable-algebraization"],
        paper_commitment_id=parent, paper_commitment_ids=[parent],
        canonical_family=family, record_kind="scoped-result", root_adjudicated=True,
        semantic_executable=False, native_ports=0, automatic_promotions=0,
        full_parent_closed=False))


record("t441-k3-actual-one-three-polarization", "k3",
       "Theory441: the actual cyclic-three quotient A=(E_a x Eminus)/<(P,Q)> has factor divisors F,G with F.G=3 and ample L=F+G of type(1,3). Under Hom(E_a,Eminus)=0, NS(A)=U(3) excludes the exceptional HNS quartic cases, placing Km(A) in their known smooth Heisenberg-quartic construction.",
       "The actual smooth K3 carrier Y_a and its cyclic-three abelian carrier, a != 0,+1,-1.",
       "proved-receiver-local-source-adaptation",
       ["Polarization exists also at CM; the stated NS and generic smooth-quartic exclusion use nonisogeny.",
        "HNS corrects Hunt's conflation of polarization class, symmetric line bundle and two covers.",
        "Known model class; exact-formula priority unresolved; no explicit theta-to-Y coordinate map."],
       "Actual theta elimination to quartic equations and coordinate comparison; exact-object priority; full arithmetic divisor descent.",
       "Eliminate the four odd theta coordinates on the actual marked period substitution, with an explicit field and comparison graph.",
       k3ev, ["t441-k3-polarization-theta-checked-v1"])
record("t441-k3-marked-period-theta-adapter", "k3",
       "Theory441: the actual quotient period lattice has polarization D=diag(1,3) and symmetric tau=[[3t,-3t],[-3t,3(t+s)]]. Its marked HNS substitution and four odd theta combinations admit exact finite lattice and Heisenberg-representation checks.",
       "Marked elliptic periods t,s in the upper half-plane and the actual order-three quotient basis; supplied rational smooth parameter for finite checks.",
       "independently-reconstructed-finite-and-written-comparison",
       ["Positive imaginary determinant9 Im(t) Im(s); period symbols are not numerical period measurements.",
        "Finite theta-index action only: no analytic theta convergence or algebraic elimination.",
        "Public checks do not certify nonisogeny, CM quartic smoothness, descent or novelty."],
       "Certified analytic periods, polynomial quartic equations, and their map to Y.",
       "Compute exact algebraic equations after retaining the marked theta characteristic and establish a geometric comparison.",
       k3ev + thetaev, ["t441-k3-polarization-theta-checked-v1"])
record("t441-octic-signed-partition-arithmetic-contrast", "octic",
       "Theory441: on the literal signed octic, plane partitions (01)(23)(45) and (01)(25)(34) have arithmetic fixed ranks35 and43. Their64 reduced orbit-cycle images have quotients0 and Z/2 plus Z/8 respectively.",
       "x0^8+x1^8-x2^8+x3^8+x4^8-x5^8=0 overQ; slopes in Q(zeta16); actual ideal conjugation.",
       "proved-computer-assisted-independently-reconstructed",
       ["The two specified signed partitions only; all512 planes and arithmetic group laws checked.",
        "Rank344 and primitivity are source-known Degtyarev-Shimada Corollary1.6.",
        "Orbit unions descend as ideals with inclusion; fixed-lattice rank is not itself integral cycle-image equality.",
        "No full Chow descent image, mixed Aoki saturation, integral Hodge counterexample or exhaustive novelty."],
       "Other partitions and actual additional rational cycles; mixed integral gluing with the Aoki sector.",
       "Test whether extra rational cycle generators kill the explicit residual quotient on the same marked integral receiver.",
       oev, ["t441-octic-partition-cycle-checked-v1"])
record("t441-octic-orbit-plus-hyperplane-obstruction", "octic",
       "Theory441: for partition(01)(25)(34), h^2 has order8 modulo the64-orbit image. Adjoining this actual Q-defined class reduces image index16 to2; the supplied-target checker constructs exact coefficients for the least positive multiple in either displayed image.",
       "Rank43 arithmetic fixed lattice of the three-same-sign partition, optionally enlarged by the actual hyperplane-square generator.",
       "proved-computer-assisted-independently-reconstructed",
       ["Target coordinates use the pinned integral fixed basis; strict bounded integer inputs.",
        "The remaining index2 belongs to this specified generating subgroup, not all rational cycles.",
        "Finite cycle coefficients are separately callable; no native atlas constructor."],
       "An actual extra rational cycle hitting the residual coset and a receiver-local norm/Tate-cohomology interpretation.",
       "Construct a geometric generator in the remaining index2 coset; compare the norm quotient without inferring a general Work2 or Chow theorem.",
       oev + hev, ["t441-octic-partition-cycle-checked-v1"])
record("t441-moving-graph-first-reconstruction-source-boundary", "moving",
       "Theory441: the marked moving-plane construction with16terms and coefficient bound128 is a graph-first inverse with verified marked cohomology class and integral-lattice comparison. Comparison with Movasati-Sertoz isolates the missing general period-annihilator-to-ideal criterion rather than treating a period kernel as equations.",
       "The existing smooth retained moving octic plane, actual marked graph recipe and normalized period receiver.",
       "source-scoped-comparison-with-reviewed-written-construction",
       ["Bound128 and geometric recipe inherited fromTheory439; no new denominator improvement.",
        "Fake-cycle source examples are degrees3,4,6 and do not supply a degree8 counterexample here.",
        "The selected24-sector4096 bound remains pointwise existence, without equations for its divisor inputs.",
        "No general reconstruction criterion, optimal denominator or integral Chow equality."],
       "Effective geometric criterion beyond the marked graph-first domain; actual divisor equations for the larger inverse; priority comparison.",
       "Use the exact source reconstruction hypotheses on a non-complete-intersection marked target and verify ideal, multiplicities and class.",
       mev)
save("selected-records-v3.json", dict(schema="Theory441RootRecordSelection-v1",
     root_adjudicated=True, automatic_promotions=0, records=records))

services = []
for line, ident, implementation, input_schema, output_schema, positive, changed, deps, evidence, guards in [
    ("k3", "t441-k3-polarization-theta-checked-v1", "k3-source/polarization_service_v2.py",
     "Theory441PolarizationRequest-v1", "Theory441PolarizationServiceResult-v1",
     "k3-source/requests-v2/positive.json", "k3-source/requests-v2/changed.json",
     ["k3-source/polarization_service_v1.py", "k3-source/polarization_theta_adapter_v1.py"],
     thetaev, records[1]["guards"]),
    ("octic", "t441-octic-partition-cycle-checked-v1", "octic/partition_cycle_checker_v2.py",
     "Theory441PartitionCycleRequest-v1", "Theory441PartitionCycleResult-v1",
     "octic/requests/positive.json", "octic/requests/changed-partition-h.json",
     ["octic/partition-arithmetic-output-v1.json", "octic/runtime-data-v1.json",
      "octic/checker-dependencies-v1.json"],
     oev + hev, records[3]["guards"]),
]:
    if line == "k3":
        candidate = json.loads((ROOT / (BASE+"k3-source/service-candidate-v2.json")).read_text())
        valid = [BASE+"k3-source/"+r["input"] for r in candidate["validation"] if r["exit_code"] == 0]
        hostile = [BASE+"k3-source/"+r["input"] for r in candidate["validation"] if r["exit_code"] == 2]
    else:
        candidate = json.loads((ROOT / (BASE+"octic/service-contract-v2.json")).read_text())
        valid, hostile = candidate["valid_requests"], candidate["hostile_requests"]
    services.append(dict(id=ident, name="Theory441 "+ident, capability="checked-instance",
        authority="Root-reviewed exact finite supplied-input checker; geometric proof separately admitted.",
        implementation=pin(BASE+implementation), dependencies=pins(*deps), evidence=evidence,
        arguments=["--input", "{input}"], environment="python", input_schema=input_schema,
        output_schema=output_schema, max_input_bytes=65536, timeout_seconds=90,
        positive=pin(BASE+positive), changed=pin(BASE+changed),
        additional_valid=[pin(p) for p in valid if p not in [BASE+positive, BASE+changed]],
        hostiles=[pin(p) for p in hostile], guards=guards, root_adjudicated=True,
        automatic_promotions=0, native_source_port=False, native_composable=False))
save("selected-services-v3.json", dict(schema="Theory441RootServiceSelection-v1",
     root_adjudicated=True, automatic_promotions=0, services=services))

refinements = []
for ident, recindex in [
    ("t439-k3-actual-cyclic-three-abelian-carrier", 0),
    ("t440-k3-explicit-sextic-kummer-field", 0),
    ("t440-octic-integral-Q-plane-orbit-descent", 2),
    ("t439-moving-geometric-stabilizer-denominator128", 4),
    ("t440-moving-full-e-integral-multiple4096", 4),
]:
    row = records[recindex]
    refinements.append(dict(record_id=ident, new_statement=row["statement"],
        new_guards=row["guards"], new_evidence=row["evidence"],
        current_remaining_operand=row["remaining_operand"],
        current_next_exact_test=row["next_exact_test"]))
save("qualification-refinements-v3.json", dict(refinements=refinements))

save("mathematical-adjudication-v3.json", dict(
    schema="Theory441RootMathematicalAdjudication-v1", status="ADMITTED-SCOPED-WITH-GUARDS",
    adjudicated_by="root", root_adjudicated=True, automatic_promotions=0,
    papers=pins("k3/manuscript-v2.md", "octic/manuscript-v3.md"),
    independent_reviews=pins("review-k3/manifest-v2.json", "review-octic-independent/manifest-v2.json"),
    decisions=[dict(record_id=r["id"], authority=r["authority_class"],
                    decision="admit-with-stated-guards", evidence=r["evidence"]) for r in records],
    root_review=[
        "Reviewed actual cyclic quotient, integral cohomology normalization, source exception exclusions, and symbolic period substitution.",
        "Consolidated direct degree-three isogeny argument, fixed-field sextic proof, ADE good-reduction charts and arithmetic count obstruction.",
        "Reviewed literal signed plane coordinates, trace ranks, saturated fixed lattices, independent Smith reconstruction and h^2 image enlargement.",
        "Reviewed moving graph-first comparison; preserved classical algebraicity/primitivity attribution and exact source degree restrictions.",
        "Reconciled whole-paper findings and bounded mathematical and publication readiness; no external or priority certification."
    ],
    full_parents_closed=0, novelty_certified=False, external_peer_review=False,
    user_paper_acceptance=False, new_native_ports=0))
print(json.dumps(dict(records=len(records), services=len(services), qualifications=len(refinements))))
