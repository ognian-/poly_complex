#!/usr/bin/env python3
"""Pinned engineering wrapper; no fifth campaign is opened by preparation."""
from hashlib import sha256
from pathlib import Path
import importlib.util
import json
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def main():
    manifest = json.loads((HERE/"dependencies-v1.json").read_bytes())
    if not (manifest["campaign"] == 385 and manifest["five_campaign_ordinal"] == 5
            and manifest["automatic_promotions"] == 0):
        raise ValueError("Wrong fifth-campaign engineering dependency manifest")
    for ref in manifest["dependencies"]:
        file=ROOT/ref["path"]
        if file.is_symlink() or not file.resolve().is_relative_to(ROOT):
            raise ValueError("Unconfined engineering dependency")
        raw=file.read_bytes()
        if len(raw)!=ref["bytes"] or sha256(raw).hexdigest()!=ref["sha256"]:
            raise ValueError("Pinned migration dependency changed: "+ref["path"])
    if any(a=="--campaign" or a.startswith("--campaign=") for a in sys.argv[1:]):
        raise ValueError("This wrapper selects Theory385; do not supply another campaign")
    path=ROOT/manifest["dependencies"][0]["path"]
    spec=importlib.util.spec_from_file_location("pinned_campaign_migration",path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.main([*sys.argv[1:],"--campaign","385"])


if __name__=="__main__":
    main()
