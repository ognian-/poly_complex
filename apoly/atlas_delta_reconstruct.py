#!/usr/bin/env python3
"""Fresh-process atlas reconstruction from a manifest, parent, and deltas."""
from __future__ import annotations

import argparse
import json

from atlas_delta_adapter import COLLECTIONS, digest_value, reconstruct


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest")
    args = parser.parse_args()
    atlas = reconstruct(args.manifest)
    print(json.dumps({
        "semantic_digest": digest_value(atlas),
        "counts": {name: len(atlas[name]) for name in COLLECTIONS},
    }, sort_keys=True))
