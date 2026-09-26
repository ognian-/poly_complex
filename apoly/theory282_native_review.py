"""Guard-only native adapter review. Does not execute live search probes."""
import hashlib
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
FILES = ("apoly/theory282_native.py", "apoly/theory282_spectral.py",
         "apoly/test_theory282_native.py", "apoly/theory282_search_probes.py",
         "apoly/theory282_live_search_current.py", "apoly/theory282_native_review.py",
         "search-examples/t282-free-matrix-goal.json", "search-examples/t282-free-matrix-inputs.json",
         "theory282-spectral-review.json")


def design():
    return {"schema": "Theory282NativeGuardReviewDesign-v1",
            "pins": {name: hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in FILES},
            "live_search_probes": 0, "automatic_promotions": 0}


def run():
    from theory258_constructors import GuardError
    from theory282_native import free_matrix, engine
    import test_theory282_native as tests
    frozen = json.loads((ROOT/"theory282-native-review-design.json").read_text())
    assert frozen == design()
    result = unittest.TextTestRunner(verbosity=1).run(unittest.defaultTestLoader.loadTestsFromTestCase(tests.NativeTests))
    assert result.wasSuccessful()
    expected = json.loads((ROOT/"theory282-spectral-review.json").read_text())["exact_moments"]
    valid = []
    from fractions import Fraction
    for row in expected:
        packet = {"c": row["c"], "moment_order": row["p"], "coefficient": "Z"}
        output = free_matrix([packet])
        value = output["value"]
        q = value["moment"]
        assert output["status"] == "constructed"
        assert Fraction(q["numerator"], q["denominator"]) == Fraction(row["moment"])
        assert value["group"] == "F2"
        assert not any(value[k] for k in ("source_record_binding", "analytic_limit_executed", "finite_cover_supplied"))
        valid.append({"packet": packet, "moment": row["moment"]})
    hostile = []
    base = {"c": 2, "moment_order": 2, "coefficient": "Z"}
    for field, values in (("c", (True, False, 0, -1, 5, 1.0, "1", None)),
                          ("moment_order", (True, False, -1, 5, 1.0, "1", None)),
                          ("coefficient", ("Q", "R", True, None))):
        for value in values:
            packet = {**base, field: value}
            try:
                free_matrix([packet])
            except GuardError:
                hostile.append({"field": field, "value": value})
            else:
                raise AssertionError("hostile accepted")
    for packet in ({"c": 2, "coefficient": "Z"}, {**base, "source_id": "claimed-binding"}, []):
        try:
            free_matrix([packet])
        except GuardError:
            hostile.append({"shape": packet})
        else:
            raise AssertionError("hostile shape accepted")
    native = engine([])
    assert len(native._rules) == 85 and len(native._interfaces) == 91
    assert "dihedral-trace-exact" in native._rules
    return {"schema": "Theory282NativeGuardReview-v1", "status": "passed",
            "design_sha256": hashlib.sha256((ROOT/"theory282-native-review-design.json").read_bytes()).hexdigest(),
            "tests": {"run": result.testsRun, "errors": len(result.errors), "failures": len(result.failures)},
            "valid_grid": valid, "hostile_rejections": hostile,
            "counts": {"rules": 85, "interfaces": 91}, "live_search_probes": 0,
            "prospective_probes_read": ["matrix-second", "half-moment", "unit-moment", "boolean", "wrong-order"],
            "authority": "guard-only review plus independent exact moment comparison; not source casting",
            "automatic_promotions": 0}


if __name__ == "__main__":
    import sys
    print(json.dumps(design() if sys.argv[1] == "design" else run(), indent=2, sort_keys=True))
