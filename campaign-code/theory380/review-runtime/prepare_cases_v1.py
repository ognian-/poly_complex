"""Independent literal questions frozen before Theory380 public dispatch."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
CAMPAIGN = HERE.parent

def pin(path):
    path = Path(path)
    path = path if path.is_absolute() else ROOT / path
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())

def write(path, value):
    assert not path.exists(), path
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")

families = []
cases = []
def family(key, lineage, description, implementation, environment, positive, changed, hostile):
    families.append(dict(id=key, lineage=lineage, description=description,
        implementation=pin(CAMPAIGN / implementation), arguments=["--input", "{input}"],
        environment=environment, input_schema=positive["schema"]))
    for role, data in (("positive", positive), ("changed", changed), ("hostile", hostile)):
        case(key, lineage, role, description, data, "guard-rejected" if role == "hostile" else "checked")

def case(key, lineage, role, question, data, status, terminal=None):
    path = HERE / "inputs" / (key + "--" + role + ".json")
    write(path, data)
    cases.append(dict(id=key + "--" + role, family=key, lineage=lineage, role=role,
        question=question, input=pin(path), expected_status=status,
        expected_terminal=terminal or ("invalid" if status == "guard-rejected" else "validated")))

cm = dict(schema="CM11TateWeightInput-v1", prime=67, copies=3,
          exponents=[2, 1, 0, 0, 0, 0, 0, 0, 1, 2])
cmchange = dict(cm, prime=23, exponents=[2, 1, 0, 0, 0, 0, 0, 0, 0, 1])
family("CM11-Tate-weight", "CM11-Tate", "Check exact Frobenius Tate weights and paired multiplicities on declared finite field powers",
       "geometry/cm11_tate_weights_v2.py", "sage", cm, cmchange, dict(cm, prime=True))
toric = dict(schema="ToricResponseFloerInput-v1", action="independent-standard-torus",
    brane="standard-toric-spin-with-declared-sign-local-system", hemisphere_areas=["3/2", "5/2"],
    levels=[0, 0], holonomies_after_first_factor_conjugation=[1, -1, -1, 1])
family("toric-response-Floer", "toric-response-Floer", "Calculate retained toric response disc areas, brane curvature and Floer data",
    "review-geometry/toric_response_floer_v2.py", "python", toric,
    dict(toric, levels=["1/3", "-2/5"], holonomies_after_first_factor_conjugation=[-1, 1, 1, -1]),
    dict(toric, hemisphere_areas=["1e1000000000", "5/2"]))
cubical = dict(schema="CubicalPowerHomotopyInput-v1", power=2, left_degree=1, right_degree=1,
    left_character=3, right_character=12, left=[[0, 2], [17, -1]], right=[[5, 3], [23, -2]])
family("integral-cubical-power-homotopy", "integral-cubical-power", "Verify the integral cubical multiplicative power homotopy with retained characters",
    "integral-history/cubical_power_homotopy_v1.py", "python", cubical,
    dict(cubical, power=3, left_degree=0, right_degree=2, left=[[1, 2], [7, -3]], right=[[4, 1], [44, 2]]),
    dict(cubical, power=True))
henon = dict(schema="EMLHenonRecorderInput-v1", state=["1/3", "-2/5"], coefficient=-2, steps=2, bit_budget=512)
family("EML-real-Henon-recorder", "retained-EML-Henon", "Reconstruct exact retained real Henon states with derivative and full pullback metric",
    "review-integral/eml_henon_recorder_v3.py", "python", henon,
    dict(henon, state=["-3/7", "2/9"], coefficient=3, steps=3, bit_budget=1024), dict(henon, state=[True, 0]))
exterior = dict(schema="IntegralExteriorPowerInput-v1", variables=2, through_degree=3, power=-3)
family("integral-exterior-power-resolution", "integral-exterior-power", "Compute saturated integral exterior augmentation resolution and semilinear power maps",
    "integral-history/integral_exterior_power_v1.py", "sage", exterior,
    dict(exterior, variables=3, through_degree=2, power=0), dict(exterior, through_degree=True))
gamma = dict(schema="Theory380FixedBitGammaInput-v1", components=[
    dict(label="retained-first", shape=1, rate=2), dict(label="retained-second", shape="4/3", rate=3)],
    bits=256, cutoff_bits=32, max_attempts=128, absolute_error="1/100000", seed=831)
family("fixed-bit-rational-Gamma", "rational-Gamma", "Enclose fixed bit rational Gamma components retaining cutoff, coupling and failure guards",
    "review-analytic/gamma_fixed_bits_v2.py", "sage", gamma,
    dict(gamma, components=[dict(label="changed-a", shape="7/5", rate="3/2"), dict(label="changed-b", shape="5/2", rate=4)], seed=2380),
    dict(gamma, absolute_error="1e-1000000000"))
bridge = dict(schema="Theory380IntegerGammaBridgeInput-v1", total="17/3", shapes=[2, 3, 1],
    labels=["left", "middle", "right"], bits=48, seed=838)
family("retained-integer-Gamma-bridge", "integer-Gamma-bridge", "Retain the total and ordered Gamma bridge spacings with exact sum and coupling error",
    "review-analytic/integer_gamma_bridge_v2.py", "python", bridge,
    dict(bridge, total="29/7", shapes=[1, 4, 2], bits=64, seed=839), dict(bridge, total="1e1000000000"))
lift = dict(schema="RetainedFilteredHomotopyLiftInput-v1", prime=7, lower_exponent=1,
    source_dimensions=[1, 1], target_dimensions=[1, 1], source_differentials=[[[7]]],
    target_differentials=[[[7]]], map=[[[14]], [[14]]], lower_homotopy=[[[2]]],
    source_filtration_weights=None, target_filtration_weights=None, source_operator=None, target_operator=None)
lift_changed = dict(lift, source_filtration_weights=[[0], [0]], target_filtration_weights=[[0], [0]],
    source_operator=[[[3]], [[3]]], target_operator=[[[3]], [[3]]], map=[[[21]], [[21]]], lower_homotopy=[[[3]]])
family("retained-filtered-homotopy-lift", "retained-filtered-homotopy", "Lift supplied retained filtered equivariant homotopies across a consecutive prime power extension",
    "root/retained-lift/retained_homotopy_lift_v1.py", "sage", lift, lift_changed,
    dict(lift, lower_homotopy=[[[True]]]))
padic = dict(schema="IntegralPresentedPadicLinearInput-v1", prime=7, matrix=[[3, 0], [0, 7]],
    right_side=[2, 14], minimum_valuations=[0, 0], retained_exponent=0, retained_solution=None)
padic_changed = dict(padic, matrix=[[3, 0], [0, 14]], right_side=[3, 28], retained_exponent=1, retained_solution=[1, 2])
family("integer-presented-padic-lift", "integer-presented-padic", "Solve exact integer presented p-adic equations while retaining valuation and residue data",
    "root/retained-lift/padic_linear_v1.py", "sage", padic, padic_changed, dict(padic, prime=49))
case("EML-real-Henon-recorder", "retained-EML-Henon", "partial", "Retain an invertible prefix and exact metric after a finite Henon orbit reaches its state budget",
    dict(henon, state=[1, 1], coefficient=2, steps=12, bit_budget=64), "checked-partial", "useful-partial")
case("fixed-bit-rational-Gamma", "rational-Gamma", "partial", "Retain an enclosure for a completed Gamma component when the next uniform reaches the cutoff",
    dict(gamma, components=[dict(label="completed", shape=1, rate=2), dict(label="unfinished", shape=1, rate=3)],
        bits=64, cutoff_bits=1, max_attempts=1, absolute_error=1, seed=3), "checked-partial", "useful-partial")
case("retained-filtered-homotopy-lift", "retained-filtered-homotopy", "separator", "Certify exact failure to lift this retained homotopy despite a valid lower witness",
    dict(lift, lower_homotopy=[[[0]]]), "checked", "separator")
case("integer-presented-padic-lift", "integer-presented-padic", "separator", "Certify a finite congruence obstruction to retaining an integer presented p-adic solution",
    dict(padic, matrix=[[7]], right_side=[7], minimum_valuations=[0], retained_exponent=1, retained_solution=[0]), "checked", "separator")
case("missing-native-producer", "native-construction-boundary", "hostile", "Construct an unsupplied native geometric producer and compose the checked responses",
    dict(schema="UnsuppliedNativeSourceConstruction-v1", request="Construct missing native geometric source"), "bounded-no-path", "bounded-no-path")
baseline = json.loads((ROOT / "theory380-baseline.json").read_text())
write(HERE / "case-freeze-v1.json", dict(schema="Theory380RuntimeQuestionFreeze-v1", status="FROZEN-BEFORE-EXECUTION",
    evaluator=pin(Path(__file__)), repository_commit=subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
    campaign_baseline=pin("theory380-baseline.json"), current_search=baseline["current_search"], inherited_registry=baseline["checked_services"],
    atlas=baseline["written_atlas"], grammar=baseline["written_grammar"], coordinates=baseline["coordinates"], families=families, cases=cases,
    policies=["typed-schema-then-id", "lexical-overlap-then-id"], checker_budget_per_question=2, automatic_promotions=0,
    no_learning=True, native_runtime_rules=427, native_runtime_interfaces=439,
    Gamma_partial_design="Seed3's first64bit prefix is above1/2 and second below1/2, inspected with Python Random only before freeze; completed first component must be retained. No Gamma checker ran before freeze.",
    non_claims=["native Source composition", "mathematical promotion from ranking", "learned generalization", "independence of related variants"]))
print(json.dumps(dict(status="FROZEN", families=len(families), cases=len(cases))))
