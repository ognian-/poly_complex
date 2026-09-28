"""Run six frozen Theory303 questions against predecessor Theory302 data.

The question artifact is installed separately before this script runs.
Source contacts are not native inputs, theorem promotions, or discovery credit.
"""
import json
import time
from datetime import datetime, timezone

from theory257_adjudication import ROOT, install, json_data, file_sha
from theory302_live_search_current import AtlasObjectBoundSearch, CURRENT


QUESTIONS = [["chow-projector","Fermat rational Chow orbit projector finite dimensional motive nilpotence"],["compact-hilbert","orthogonal Grassmannian compact Hilbert complete intersection opposite components Chow"],["uniform-probe","uniform negative frequency response conditioning equal stiffness optimal probe pole gap"],["prefix-curvature","native prefix localized coefficient curvature commutator forbidden inverse"],["pairing-calibration","rational intrinsic intersection pairing cycle coordinates not numerical periods"],["completion-boundary","complete free word algebra coefficient field section K solid realization"]];
BACKEND = "theory302_live_search_current"
QUESTION_PATH = "theory303-search-questions.json"
PROBE_PATH = "theory303-source-probes.json"
ARMS = ("metadata", "reviewed_roles")


def build():
    if (ROOT / PROBE_PATH).exists():
        raise ValueError("frozen Theory303 source probes already exist; do not replay")
    frozen = json.loads((ROOT / QUESTION_PATH).read_text())
    expected = [{"id": key, "text": value} for key, value in QUESTIONS]
    if (frozen["questions"] != expected or frozen["configuration"] != CURRENT
            or frozen["backend"] != BACKEND or frozen["per_arm_limit"] != 3
            or frozen["arms"] != list(ARMS)
            or frozen["automatic_promotions"] != 0):
        raise ValueError("question/configuration freeze does not match this run")
    question_sha = file_sha(ROOT / QUESTION_PATH)
    configuration_pins = {path: file_sha(ROOT / path) for path in CURRENT.values()}
    rows = []
    started = datetime.now(timezone.utc).isoformat()
    live = AtlasObjectBoundSearch(use_catalogue=False, config=CURRENT)
    try:
        for key, value in QUESTIONS:
            if file_sha(ROOT / QUESTION_PATH) != question_sha:
                raise ValueError("question artifact changed during retrieval")
            begin = time.perf_counter()
            result = live.source.query(value, limit=3)
            for arm in ARMS:
                if len(result[arm]["portfolio"]) > 3:
                    raise AssertionError("per-arm review budget exceeded")
            rows.append({"question": {"id": key, "text": value},
                         "result": result, "seconds": time.perf_counter() - begin})
            print(key, {arm: len(result[arm]["portfolio"]) for arm in ARMS},
                  round(rows[-1]["seconds"], 2), flush=True)
    finally:
        live.close()
    for path, sha in configuration_pins.items():
        if file_sha(ROOT / path) != sha:
            raise ValueError("predecessor data changed during retrieval: " + path)
    contacts = sum(len(row["result"][arm]["portfolio"])
                   for row in rows for arm in ARMS)
    install(PROBE_PATH, json_data({
        "schema": "Theory303SourceProbes-v1",
        "questions": {"path": QUESTION_PATH, "sha256": question_sha},
        "backend": BACKEND, "configuration": CURRENT,
        "configuration_pins": configuration_pins,
        "producer": {"path": "apoly/theory303_source_probe.py",
                     "sha256": file_sha(ROOT / "apoly/theory303_source_probe.py")},
        "started_at_utc": started,
        "queries": rows, "source_contact_count": contacts,
        "review_budget": {"per_arm": 3, "questions": 6, "maximum_contacts": 36},
        "source_record_bindings": 0, "autonomous_new_constructions": 0,
        "automatic_promotions": 0}))
    print("FROZEN", contacts, "source contacts", flush=True)


if __name__ == "__main__":
    build()
