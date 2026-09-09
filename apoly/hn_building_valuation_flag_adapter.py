#!/usr/bin/env python3
"""Work 2244: exact slope/flag/parabolic adapter for log weights."""
from __future__ import annotations

import argparse
from itertools import permutations

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2244-hn-building-valuation-flag-adapter/v1"
ARCHIVE = "evidence/HN-building-valuation-flag-adapter-v1.json"


def packet(beta, address):
    slopes = tuple(sorted(beta, reverse=True))
    blocks = []
    for value in slopes:
        if not blocks or blocks[-1][0] != value: blocks.append([value, 1])
        else: blocks[-1][1] += 1
    # ``address`` assigns the ordered slope positions to coordinate labels.
    # On a wall, labels carrying an equal slope form an unordered block.
    flag = []
    offset = 0
    for _, size in blocks:
        flag.append(tuple(sorted(address[offset:offset + size])))
        offset += size
    flag = tuple(flag)
    return slopes, flag, tuple((v, n) for v, n in blocks)


def build(write: bool = False):
    addresses = tuple(permutations(range(3)))
    regular = (2, 0, -2); wall = (1, 1, -2)
    regular_packets = tuple(packet(regular, p) for p in addresses)
    wall_packets = tuple(packet(wall, p) for p in addresses)
    slope_fold = {p[0] for p in regular_packets}
    flagged = {(p[0], p[1]) for p in regular_packets}
    wall_partitions = {p[2] for p in wall_packets}
    checks = {
        "all_regular_addresses_share_one_slope_multiset": len(slope_fold) == 1,
        "regular_flag_residual_has_six_values": len(flagged) == 6,
        "flagged_packet_reconstructs_address": len({p[1] for p in regular_packets}) == 6,
        "wall_partition_is_two_plus_one": wall_partitions == {((1, 2), (-2, 1))},
        "wall_has_nontrivial_equal_slope_stabilizer": packet(wall, (0, 1, 2))[1] == packet(wall, (1, 0, 2))[1],
        "regular_and_wall_types_distinct": regular_packets[0][2] != wall_packets[0][2],
        "zero_sum_condition_retained": sum(regular) == sum(wall) == 0,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteValuationHNFlagAdapter",
        "packet": ("sorted slope multiset", "coordinate flag", "equal-slope parabolic blocks"),
        "regular_slope_fibre": len(flagged), "wall_partition": tuple(wall_partitions)[0],
        "authority": "exact combinatorial adapter, not a building-realization theorem",
        "reopened_frontier": "HN/building realization of valuation response",
        "historical_work_replays": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
