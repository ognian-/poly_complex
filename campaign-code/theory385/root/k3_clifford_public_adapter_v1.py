"""Strict public transport for the frozen finite Clifford constructor.

Matrix archives are generated in a temporary directory. Public execution never
adds files to the frozen primary packet. Mathematical admission is separate.
"""
from pathlib import Path
import argparse
import json
import runpy
import signal
import tempfile

ROOT = Path(__file__).resolve().parents[3]
INPUT_SCHEMA = "Theory385K3CliffordPublicInput-v1"
OUTPUT_SCHEMA = "Theory385K3CliffordPublicOutput-v1"


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate key")
        result[key] = value
    return result


def execute(value):
    if type(value) is not dict or set(value) != {"schema", "d", "t", "u", "epsilon"}:
        raise ValueError("exact schema, d, t, u, epsilon keys required")
    if value["schema"] != INPUT_SCHEMA:
        raise ValueError("input schema")
    if type(value["d"]) is not int or not 1 <= value["d"] <= 32:
        raise ValueError("d must be an integer from 1 to 32")
    if type(value["t"]) is not list or len(value["t"]) != 18:
        raise ValueError("t must contain 18 integers")
    if any(type(x) is not int or abs(x) > 32 for x in value["t"]):
        raise ValueError("t coordinate bound")
    if type(value["u"]) is not int or abs(value["u"]) > 32:
        raise ValueError("u integer bound")
    if type(value["epsilon"]) is not int or value["epsilon"] not in (-1, 1):
        raise ValueError("epsilon must be an integer sign")
    primary = ROOT / "campaign-code/theory385/geometry/k3_clifford_v1.py"
    module = runpy.run_path(str(primary))
    constructor = module["certify"]
    try:
        with tempfile.TemporaryDirectory(prefix="poly-theory385-clifford-") as work:
            constructor.__globals__["P"] = Path(work)
            result = constructor(value["d"], value["t"], value["u"], value["epsilon"])
            result.pop("matrix_archive")
            result["matrix_archive_storage"] = "temporary computation; digest retained, archive removed"
            result["constructed_kernel_subspace_dimension"] = result.pop("kernel_dimension")
            result["full_kernel_equality"] = "requires the separately reviewed source commutant argument"
            return dict(schema=OUTPUT_SCHEMA, status="accepted", result=result,
                        repository_files_written=False, native_ports=0, automatic_promotions=0)
    finally:
        signal.alarm(0)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    arguments = parser.parse_args()
    try:
        raw = Path(arguments.input).read_bytes()
        if len(raw) > 16384:
            raise ValueError("input exceeds 16384 bytes")
        value = json.loads(raw, object_pairs_hook=unique_keys)
        result = execute(value)
    except (ValueError, TypeError, AssertionError, KeyError, IndexError, OSError,
            UnicodeError, RecursionError, TimeoutError) as error:
        print(json.dumps(dict(schema=OUTPUT_SCHEMA, status="guard-rejected",
                              reason=str(error), automatic_promotions=0)))
        raise SystemExit(2)
    print(json.dumps(result, default=int, sort_keys=True))


if __name__ == "__main__":
    main()
