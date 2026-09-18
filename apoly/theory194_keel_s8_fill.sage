"""Fill exceptional Mbar_0,8 support normal forms by exact S_8 transport.

The direct libSingular pass is deliberately authoritative wherever it
terminates quickly.  This companion reconstructs adjacent-transposition
actions from full-rank pairs of already reduced strata and transports only
the small exceptional residue.  Every transport is exact over Q and is
checked on held-out direct pairs before use.
"""
import gc
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path("/home/ogi-agent/github/poly_complex")
sys.path.insert(0, str(ROOT / "apoly"))
from theory194_common import load, seal, write_json

CHECKPOINT = Path("/tmp/theory194-mbar08-support-checkpoint.jsonl")
OUTPUT = ROOT / "theory194-keel-s8-transport.json"


def line(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def canonical_subset(items):
    values = set(items)
    universe = set(range(8))
    return min(tuple(sorted(values)), tuple(sorted(universe - values)))


def decode(encoded):
    return {int(index): QQ(value[0]) / value[1] for index, value in encoded if value[0]}


def encode(vector):
    answer = []
    for index, value in sorted(vector.items()):
        value = QQ(value)
        if value:
            answer.append([int(index), [int(value.numerator()), int(value.denominator())]])
    return answer


def add_scaled(target, source, scale):
    for key, value in source.items():
        updated = target.get(key, QQ(0)) + scale * value
        if updated:
            target[key] = updated
        elif key in target:
            del target[key]


class ExactTransport:
    """A linear map certified by a source basis and paired target vectors."""
    def __init__(self, dimension, pairs):
        self.dimension = int(dimension)
        pairs = list(pairs)
        prime = 1009
        field = GF(prime)
        modular_entries = {}
        for column, (_identifier, source, _target) in enumerate(pairs):
            for row, value in source.items():
                modular_entries[(int(row), int(column))] = (
                    field(value.numerator()) / field(value.denominator()))
        selector = matrix(field, self.dimension, len(pairs), modular_entries, sparse=True)
        chosen = list(selector.pivots())
        if len(chosen) != self.dimension:
            raise AssertionError(f"transport rank {len(chosen)} != {self.dimension}")
        selected = [pairs[index] for index in chosen]
        self.basis_pairs = [int(row[0]) for row in selected]

        def exact_matrix(position):
            entries = {}
            for row, packet in enumerate(selected):
                for column, value in packet[position].items():
                    entries[(int(row), int(column))] = value
            return matrix(QQ, self.dimension, self.dimension, entries, sparse=False)

        source_basis = exact_matrix(1)
        target_basis = exact_matrix(2)
        self.matrix = source_basis.solve_right(target_basis)

    def apply(self, source):
        row = vector(QQ, self.dimension, source)
        image = row * self.matrix
        return {int(index): value for index, value in enumerate(image) if value}


def main():
    basis_packet = load("theory194-mbar08-standard-bases.json")
    dimensions = [len(basis_packet["bases"][str(degree)]) for degree in range(6)]
    rooted = load("theory193-mbar08-stable-splits.json")
    atlas = load("theory193-mbar08-stable-tree-atlas.json")["strata"]
    splits = [canonical_subset(row["root-free-side"]) for row in rooted["splits"]]
    keys = [tuple(sorted(splits[index] for index in row["splits"])) for row in atlas]
    lookup = {key: index for index, key in enumerate(keys)}

    checkpoint_lines = CHECKPOINT.read_text().splitlines()
    if not checkpoint_lines:
        raise AssertionError("support checkpoint is empty")
    header = json.loads(checkpoint_lines[0])
    known = {}
    direct_offsets = set()
    pretransported_offsets = set()
    for raw in checkpoint_lines[1:]:
        try:
            packet = json.loads(raw)
        except json.JSONDecodeError:
            continue
        for local, support in enumerate(packet["supports"]):
            index = int(packet["offset"]) + local
            known[index] = support
            if packet.get("method") == "exact-S8-transport":
                pretransported_offsets.add(index)
            else:
                direct_offsets.add(index)
    vectors = {index: decode(row["normal_form"]) for index, row in known.items()}

    neighbors = {}
    for generator in range(7):
        def permute(label):
            if label == generator:
                return generator + 1
            if label == generator + 1:
                return generator
            return label
        neighbors[generator] = [lookup[tuple(sorted(
            canonical_subset(permute(label) for label in divisor) for divisor in key
        ))] for key in keys]

    transport_records = []
    heldout_records = []
    depth = {index: 0 for index in direct_offsets}
    unresolved = set(range(len(atlas))) - set(known)
    generator_order = [4, 5, 6]
    transport_cache = {}

    def make_transport(generator, degree):
        candidates = [index for index in sorted(direct_offsets)
                      if atlas[index]["codimension"] == degree
                      and neighbors[generator][index] in direct_offsets]
        pairs = [(index, vectors[index], vectors[neighbors[generator][index]])
                 for index in candidates]
        transport = ExactTransport(dimensions[degree], pairs)
        selected = set(transport.basis_pairs)
        heldout = [index for index in candidates if index not in selected][:64]
        for index in heldout:
            if transport.apply(vectors[index]) != vectors[neighbors[generator][index]]:
                raise AssertionError("held-out S8 transport mismatch")
        transport_records.append({"generator": [int(generator), int(generator + 1)], "degree": int(degree),
                                  "rank": int(transport.dimension),
                                  "basis_pair_strata": transport.basis_pairs})
        heldout_records.append({"generator": [int(generator), int(generator + 1)], "degree": int(degree),
                                "checked": int(len(heldout)), "strata": [int(value) for value in heldout]})
        return transport

    def get_transport(generator, degree):
        key = (int(generator), int(degree))
        if key not in transport_cache:
            transport_cache[key] = make_transport(generator, degree)
        return transport_cache[key]

    checkpoint_stream = CHECKPOINT.open("a")
    try:
        for generator in generator_order:
            degrees = sorted({atlas[index]["codimension"] for index in unresolved
                              if neighbors[generator][index] in known})
            for degree in degrees:
                transport = get_transport(generator, degree)
                candidates = [index for index in sorted(unresolved)
                              if atlas[index]["codimension"] == degree
                              and neighbors[generator][index] in known]
                for index in candidates:
                    source_index = neighbors[generator][index]
                    vector = transport.apply(vectors[source_index])
                    row = atlas[index]
                    support = {"stratum": int(row["id"]), "codimension": int(row["codimension"]),
                               "rooted_splits": [int(value) for value in row["splits"]],
                               "normal_form": encode(vector)}
                    known[index] = support
                    vectors[index] = vector
                    unresolved.remove(index)
                    checkpoint_stream.write(line({"offset": int(index), "supports": [support],
                                                  "method": "exact-S8-transport",
                                                  "source_stratum": int(source_index),
                                                  "generator": [int(generator), int(generator + 1)]}) + "\n")
                checkpoint_stream.flush()
                gc.collect()
    finally:
        checkpoint_stream.close()
    if unresolved:
        raise AssertionError(f"unresolved supports after S8 transport: {sorted(unresolved)}")

    # Recover a minimal provenance forest for both resumed and newly filled
    # rows, then cross-check every transported row whenever a used-generator
    # neighbor was directly reduced.
    transported = set(range(len(atlas))) - direct_offsets
    provenance = {}
    pending = set(transported)
    while pending:
        progress = False
        for index in sorted(tuple(pending)):
            for generator in generator_order:
                neighbor = neighbors[generator][index]
                if neighbor in depth:
                    depth[index] = depth[neighbor] + 1
                    provenance[index] = (generator, neighbor)
                    pending.remove(index)
                    progress = True
                    break
        if not progress:
            raise AssertionError("transport provenance forest did not reach the direct locus")
    filled_records = [{"stratum": int(index), "source_stratum": int(provenance[index][1]),
                       "generator": [int(provenance[index][0]), int(provenance[index][0] + 1)],
                       "depth": int(depth[index])} for index in sorted(transported)]
    crosschecks = 0
    for generator in generator_order:
        for degree in sorted({atlas[index]["codimension"] for index in transported}):
            transport = get_transport(generator, degree)
            for index in sorted(transported):
                neighbor = neighbors[generator][index]
                if atlas[index]["codimension"] == degree and neighbor in direct_offsets:
                    if transport.apply(vectors[index]) != vectors[neighbor]:
                        raise AssertionError("transported-row involution cross-check failed")
                    crosschecks += 1
            gc.collect()

    certificate = seal({
        "schema": "Theory194-keel-s8-transport-v1",
        "group": "S8",
        "generators_used": [[int(value), int(value + 1)] for value in generator_order],
        "core_digest": header["core_digest"],
        "direct_supports": len(direct_offsets),
        "transported_supports": len(filled_records),
        "transported_degree_profile": {str(key): int(value) for key, value in
                                       sorted(Counter(atlas[row["stratum"]]["codimension"]
                                                      for row in filled_records).items())},
        "maximum_transport_depth": int(max(depth[index] for index in transported)),
        "transport_bases": transport_records,
        "heldout_checks": heldout_records,
        "heldout_total": int(sum(row["checked"] for row in heldout_records)),
        "transported_involution_crosschecks": int(crosschecks),
        "filled_rows": filled_records,
        "logic": "full-rank exact support pairs determine each adjacent-transposition action uniquely over Q",
        "automatic_promotion": False,
    })
    write_json(OUTPUT, certificate)
    print(certificate["digest"])


main()
