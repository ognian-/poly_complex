#!/usr/bin/env python3
"""Verify the frozen advisory packet without changing its evidence."""
import hashlib
import json
from pathlib import Path


def main():
    folder = Path(__file__).resolve().parent
    seal = json.loads((folder / "seal-v1.json").read_text())
    expected = {entry["path"]: entry for entry in seal["files"]}
    actual = {
        str(path.relative_to(folder))
        for path in folder.rglob("*")
        if path.is_file()
        and path.name != "seal-v1.json"
        and "__pycache__" not in path.parts
    }
    assert actual == set(expected), {
        "missing": sorted(set(expected) - actual),
        "unsealed": sorted(actual - set(expected)),
    }
    for name, entry in expected.items():
        data = (folder / name).read_bytes()
        assert len(data) == entry["bytes"], name
        assert hashlib.sha256(data).hexdigest() == entry["sha256"], name
    print(json.dumps({
        "status": "PASS",
        "sealed_files": len(expected),
        "authority": "Advisory packet integrity; no mathematical promotion.",
        "automatic_promotions": 0,
    }, indent=2))


if __name__ == "__main__":
    main()
