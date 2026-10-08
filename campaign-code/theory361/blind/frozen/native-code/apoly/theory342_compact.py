"""Lossless compact ingress for the unchanged Theory342 native 3D checker.

Only carrier_models is replaced.  The recipe is checked against freshly
regenerated canonical occurrence data, then the original analyzer receives
the complete original packet.  No digest grants admission or authority.
"""
from argparse import ArgumentParser
from copy import deepcopy
import json

import theory342_overlap as native

SCHEMA = native.SCHEMA
OUTPUT_INTERFACE = native.OUTPUT_INTERFACE
MODES = native.MODES
RECIPE_SCHEMA = "Theory342CanonicalCarrierOccurrenceRecipe-v1"
GENERATOR = "static-theory342_overlap.fixture-carrier_models"


def _canonical(packet):
    """Use only the already imported native constructor and its old bounds."""
    native.literal.literal(packet)
    if type(packet) is not dict or type(packet.get("axes")) is not list or type(packet.get("stages")) is not list:
        raise ValueError("literal native three-dimensional input required for compact ingress")
    return native.fixture(packet.get("mode"), packet.get("axes"), packet.get("stages"),
                          packet.get("secondary_gauge"), packet.get("route_budget"))


def _recipe(canonical):
    models = canonical["carrier_models"]
    occurrences = [{"occurrence": i, "axes": deepcopy(model["axes"]),
                    "cell_counts": [len(level) for level in native.cells(model)],
                    "model_sha256": native.digest(model)}
                   for i, model in enumerate(models)]
    return {"schema": RECIPE_SCHEMA, "generator": GENERATOR,
            "native_schema": native.SCHEMA, "native_baseline": native.BASELINE,
            "native_foundation": native.FOUNDATION,
            "axes": deepcopy(canonical["axes"]), "stages": deepcopy(canonical["stages"]),
            "model_occurrence_count": len(models), "ordered_model_occurrences": occurrences,
            "canonical_carrier_models_sha256": native.digest(models)}


def encode(packet):
    """Compress canonical FULL carriers; preserve every other field verbatim.

    This encodes geometry, not admission.  Other fields (including hostile or
    unknown fields) remain for the unchanged native checker to adjudicate.
    """
    canonical = _canonical(packet)
    models = packet.get("carrier_models")
    if type(models) is not list or models != canonical["carrier_models"]:
        raise ValueError("only exactly regenerated canonical full carrier occurrences can be compressed")
    result = deepcopy(packet)
    result["carrier_models"] = _recipe(canonical)
    return result


def decode(packet):
    """Reconstruct and verify ALL carrier occurrences, leaving other guards.

    Full packets remain supported.  Compact recipes have no lookup paths,
    dynamic imports, discovery or user-supplied generator execution.
    """
    canonical = _canonical(packet)
    entered = packet.get("carrier_models")
    if type(entered) is list:
        if entered != canonical["carrier_models"]:
            raise ValueError("full carrier data differ from the unchanged canonical native constructor")
    elif type(entered) is dict:
        # Structural equality includes EVERY tag, key, occurrence position,
        # count, axis, cell count and regenerated digest.  The literal guard
        # above prevents bool/int and float/int equality aliases.
        expected = _recipe(canonical)
        if entered != expected:
            raise ValueError("stale, altered, reordered or incomplete canonical carrier recipe")
    else:
        raise ValueError("full carrier occurrence list or exact tagged carrier recipe required")
    result = deepcopy(packet)
    result["carrier_models"] = deepcopy(canonical["carrier_models"])
    return result


def fixture(mode="tertiary-comparison", *args, **kwargs):
    return encode(native.fixture(mode, *args, **kwargs))


def receive_packet(packet):
    # Decode does not whitelist or discard outer scalar fields.  The exact
    # old checker owns admission, cochain guards, maps, signs and authority.
    return native.analyze(decode(packet))


execute = receive_packet
analyze = receive_packet


def certificate():
    return native.certificate()


_certificate = certificate


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=MODES)
    args = parser.parse_args()
    print(json.dumps(receive_packet(fixture(args.mode)) if args.mode else certificate(), sort_keys=True))


if __name__ == "__main__":
    main()
