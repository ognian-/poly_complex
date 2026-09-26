"""Exact supplied rational skyscraper-action probe; no global native binding."""
from fractions import Fraction
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def projective_class(actions):
    """Three maps between chosen one-dimensional Q fibres, modulo basis changes."""
    if not isinstance(actions, list) or len(actions) != 3:
        raise ValueError("three multiplication maps are required")
    if any(type(x) not in (int, str) for x in actions):
        raise ValueError("literal exact rational entries required")
    values = [Fraction(x) for x in actions]
    pivot = next((x for x in values if x), None)
    if pivot is None:
        raise ValueError("zero triple is not a projective point")
    return [str(x / pivot) for x in values]


def main():
    inputs_path = ROOT / "theory274-search-probe-inputs.json"
    inputs = json.loads(inputs_path.read_text())
    results = []
    for case in inputs["cases"]:
        try:
            actual = projective_class(case["maps"])
            assert actual == case["expected_projective_class"]
            results.append({"id": case["id"], "class": actual, "status": "computed-exact"})
        except ValueError as error:
            if not case.get("expect_rejection"):
                raise
            results.append({"id": case["id"], "status": "rejected", "reason": str(error)})
    classes = {r["id"]: r.get("class") for r in results}
    assert classes["p"] == classes["p-rescaled"] != classes["q"]
    result = {"schema": "Theory274EnhancedSkyscraperProbe-v1",
              "inputs_sha256": hashlib.sha256(inputs_path.read_bytes()).hexdigest(),
              "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "coefficient": "Q", "cases": results, "checker_calls": len(results),
              "equal_value_only_tuples": {"p": [1, 1, 1], "q": [1, 1, 1]},
              "enhanced_action_separates_supplied_points": True,
              "authority": "exact finite arithmetic plus separately stated elementary derivation",
              "global_native_binding": False, "automatic_promotions": 0,
              "non_claim": "No arbitrary sheaf reconstruction, full diagonal implementation, Chow pairing, solid or perfectoid adapter."}
    with (ROOT / "theory274-search-probe.json").open("x") as stream:
        json.dump(result, stream, indent=2, sort_keys=True)
        stream.write("\n")
    print(json.dumps({"cases": len(results), "passed": True}))


if __name__ == "__main__":
    main()
