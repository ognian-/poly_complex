"""Common exact finite data for the translated-torus Morse continuation gate."""
from __future__ import annotations

import json

from cotangent_ramification_common import root


SOURCE_PATH = "evidence/torus-Morse-flow-cell-v1.json"
PHASE = ("pi/3", "pi/5")


def source_datum():
    data = json.loads((root() / SOURCE_PATH).read_text())
    return {
        "objects": tuple(data["objects"]),
        "arrows": tuple(data["rank_one_trajectories"]),
        "cells": tuple(data["rank_two_cells"]),
    }


def target_name(identifier): return f"{identifier}@a,b"


def translated_datum():
    source = source_datum()
    object_points = {
        "M": "(a,b)", "X": "(a+pi,b)",
        "Y": "(a,b+pi)", "m": "(a+pi,b+pi)",
    }
    objects = tuple({"id": target_name(row["id"]), "point": object_points[row["id"]],
                     "Morse_index": row["Morse_index"]} for row in source["objects"])
    arrows = tuple({
        "id": target_name(row["id"]), "source": target_name(row["source"]),
        "target": target_name(row["target"]), "orientation": row["orientation"],
    } for row in source["arrows"])
    cells = tuple({
        "id": target_name(row["id"]), "source": target_name(row["source"]),
        "target": target_name(row["target"]), "relative_index": row["relative_index"],
        "moduli_dimension": row["moduli_dimension"],
        "boundary": tuple({
            "coefficient": endpoint["coefficient"], "limit": endpoint["limit"],
            "broken_path": tuple(target_name(name) for name in endpoint["broken_path"]),
        } for endpoint in row["boundary"]),
    } for row in source["cells"])
    return {"objects": objects, "arrows": arrows, "cells": cells}


def transport_maps():
    source = source_datum()
    return {
        "objects": tuple((row["id"], target_name(row["id"])) for row in source["objects"]),
        "arrows": tuple((row["id"], target_name(row["id"])) for row in source["arrows"]),
        "cells": tuple((row["id"], target_name(row["id"])) for row in source["cells"]),
    }


def boundary_chain(cell):
    return {tuple(endpoint["broken_path"]): endpoint["coefficient"] for endpoint in cell["boundary"]}

