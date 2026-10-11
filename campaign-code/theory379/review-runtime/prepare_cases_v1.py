"""Independent bounded questions and literal receivers, frozen before dispatch."""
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
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


def write(path, value):
    assert not path.exists(), path
    path.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n")


families = [
    dict(id="nodal-unit-gluing", lineage="nodal-gluing", description="Normalize unit gluing on an oriented nodal graph while retaining loop coordinates", implementation="review-runtime/geometry_public_v3.py", arguments=["--kind", "gluing", "--input", "{input}"], environment="python",
         positive=dict(schema="NodalGluingInput-v1", vertex_genera=[1, 2], edges=[[0, 1], [1, 0], [1, 1]], gluing=["2", "3", "5"], spanning_tree=[0], require_product=False)),
    dict(id="compact-toric-moment-level", lineage="compact-toric-moment", description="Compute exact moment level strata with orientation and freeness guards", implementation="review-runtime/geometry_public_v3.py", arguments=["--kind", "moment", "--input", "{input}"], environment="python",
         positive=dict(schema="ToricMomentInput-v1", weights=[1, -1], areas=[2, 3], level=0, cotangent_sign=1, moment_sign=-1, require_free_regular=True)),
    dict(id="finite-rational-exterior-resolution", lineage="rational-exterior-resolution", description="Compute finite minimal syzygy covers over a rational exterior algebra", implementation="integral-history/exterior_resolution_v1.py", arguments=["--input", "{input}"], environment="sage",
         positive=dict(schema="FiniteRationalExteriorResolutionInput-v1", variables=2, target_rank=1, columns=[[0, 1, 1, 0]], steps=2)),
    dict(id="initialized-reversible-tag", lineage="initialized-reversible-history", description="Reconstruct a finite marker-retained tag run from initialized reversible history", implementation="review-integral/initialized_tag_v2.py", arguments=["--input", "{input}"], environment="python",
         positive=dict(schema="InitializedRetainedTagInput-v1", alphabet_size=2, deletion=2, productions=[[], []], initial_word=[1, 0, 1, 1], step_budget=4)),
    dict(id="fixed-partition-Gamma-simplex", lineage="fixed-partition-Gamma", description="Compute total-simplex coordinates with retained labels and exact pullback metrics", implementation="review-runtime/gamma_simplex_public_v2.py", arguments=["--input", "{input}"], environment="python",
         positive=dict(schema="Theory379GammaSimplexInput-v1", masses=["2/5", "8/5"], shapes=["3/4", "5/4"], rate=3, labels=["left", "right"])),
    dict(id="rational-Gamma-marginal", lineage="rational-Gamma-enclosure", description="Enclose a finite rational-shape Gamma sum while retaining error and randomness guards", implementation="review-analytic/gamma_marginal_review_v2.py", arguments=["--input", "{input}"], environment="sage",
         positive=dict(schema="Theory379GammaMarginalInput-v1", components=[dict(shape=2, rate=3, label="left"), dict(shape=1, rate=7, label="right")], seed=2026, absolute_error="1/100000", max_attempts=128)),
    dict(id="finite-free-derived-homotopy", lineage="finite-derived-homotopy", description="Decide a supplied finite free cochain map's nullhomotopy over a prime power ring", implementation="root/finite-derived/finite_homotopy_v1.py", arguments=["--input", "{input}"], environment="sage",
         positive=dict(schema="FiniteFreeHomotopyInput-v1", prime=7, exponent=2, source_dimensions=[1, 1], target_dimensions=[1, 1], source_differentials=[[[7]]], target_differentials=[[[7]]], map=[[[14]], [[14]]])),
]
cases = []
for family in families:
    pos = family.pop("positive")
    changed, hostile = deepcopy(pos), deepcopy(pos)
    key = family["id"]
    if key == "nodal-unit-gluing":
        changed["gluing"] = ["3/2", "7/3", "-2"]
        hostile["gluing"] = "235"
    elif key == "compact-toric-moment-level":
        changed.update(weights=[2, 3], areas=[1, 1], require_free_regular=False)
        hostile = dict(changed, require_free_regular=True)
    elif key == "finite-rational-exterior-resolution":
        changed["columns"] = [[0, "2/3", "-5/7", 0]]
        hostile["columns"][0][1] = True
    elif key == "initialized-reversible-tag":
        changed.update(alphabet_size=3, productions=[[1], [2], [0]], initial_word=[0, 2, 1, 1, 0], step_budget=10)
        hostile["step_budget"] = True
    elif key == "fixed-partition-Gamma-simplex":
        changed.update(masses=["1/2", "3/2", 2], shapes=[1, 2, 3], rate=2, labels=["a", "b", "c"])
        hostile["masses"] = "12"
    elif key == "rational-Gamma-marginal":
        changed.update(components=[dict(shape="3/5", rate=2, label="first"), dict(shape="7/4", rate=5, label="second")], seed=12345, absolute_error="1/1000000")
        hostile["components"][0]["rate"] = 0
    elif key == "finite-free-derived-homotopy":
        changed["map"] = [[[7]], [[0]]]
        hostile["map"] = [[[1]], [[0]]]
    family["input_schema"] = pos["schema"]
    family["implementation"] = pin(CAMPAIGN / family["implementation"])
    for role, data in (("positive", pos), ("changed", changed), ("hostile", hostile)):
        path = HERE / "inputs" / (key + "--" + role + ".json")
        path.parent.mkdir(exist_ok=True)
        write(path, data)
        cases.append(dict(id=key + "--" + role, family=key, lineage=family["lineage"], role=role, question=family["description"], input=pin(path), expected_status="guard-rejected" if role == "hostile" else "checked"))

partial = dict(schema="InitializedRetainedTagInput-v1", alphabet_size=2, deletion=2, productions=[[0, 1, 0], [1, 0, 1]], initial_word=[0, 1], step_budget=3)
path = HERE / "inputs/initialized-reversible-tag--partial.json"
write(path, partial)
cases.append(dict(id="initialized-reversible-tag--partial", family="initialized-reversible-tag", lineage="initialized-reversible-history", role="partial", question="Retain the reconstructible prefix of a bounded reversible tag simulation", input=pin(path), expected_status="checked-partial"))
path = HERE / "inputs/rational-Gamma-marginal--partial.json"
write(path, json.loads((CAMPAIGN / "analytic/marginal-budget-input-v1.json").read_text()))
cases.append(dict(id="rational-Gamma-marginal--partial", family="rational-Gamma-marginal", lineage="rational-Gamma-enclosure", role="partial", question="Report a rejection budget stop for a finite Gamma enclosure without a termination claim", input=pin(path), source_fixture=pin(CAMPAIGN / "analytic/marginal-budget-input-v1.json"), expected_status="checked-partial"))
path = HERE / "inputs/missing-native-producer--hostile.json"
write(path, dict(schema="UnsuppliedNativeSourceConstruction-v1", request="Construct a missing geometric source and compose it into the native grammar"))
cases.append(dict(id="missing-native-producer--hostile", family="missing-native-producer-control", lineage="native-construction-boundary", role="hostile", question="Construct a missing geometric source and compose it into the native grammar", input=pin(path), expected_status="bounded-no-path"))

baseline = json.loads((ROOT / "theory379-baseline.json").read_text())
write(HERE / "case-freeze-v1.json", dict(schema="Theory379RuntimeQuestionFreeze-v1", status="FROZEN-BEFORE-EXECUTION", evaluator=pin(Path(__file__)), repository_commit=subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(), campaign_baseline=pin(ROOT / "theory379-baseline.json"), current_search=pin(ROOT / "theory378-search-current-v3.json"), inherited_registry=baseline["checked_services"], atlas=baseline["written_atlas"], grammar=baseline["written_grammar"], coordinates=baseline["coordinates"], families=families, cases=cases, policies=["typed-schema-then-id", "lexical-overlap-then-id"], checker_budget_per_question=2, automatic_promotions=0, no_learning=True, native_runtime_rules=427, native_runtime_interfaces=439, non_claims=["native Source composition", "new mathematical authority from ranking", "general learned-policy performance", "independent training samples from related examples"]))
print(json.dumps(dict(status="FROZEN", families=len(families), cases=len(cases))))
