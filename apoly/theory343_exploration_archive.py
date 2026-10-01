"""Recover exact issued source versions, checking their pre-call SHA-256 pins."""
from hashlib import sha256
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def archive():
    current = (ROOT / "apoly/theory343_exploration.py").read_text()
    versions = []
    for phase, boundary, choices, tail, manifest in (
        ("initial", "followup", ["initial"], "    initial()\n",
         "theory343-exploration-initial-issuance.json"),
        ("followup", "package", ["initial", "followup"], "    globals()[args.phase]()\n",
         "theory343-exploration-execution-issuance.json"),
    ):
        prefix = current.split("\n\ndef " + boundary + "():", 1)[0]
        footer = ("\n\nif __name__ == \"__main__\":\n"
                  "    parser = argparse.ArgumentParser()\n"
                  "    parser.add_argument(\"phase\", choices=" + json.dumps(choices) + ")\n"
                  "    args = parser.parse_args()\n" + tail)
        source = prefix + footer
        observed = sha256(source.encode()).hexdigest()
        expected = json.loads((ROOT / manifest).read_text())["code_sha256"]
        if observed != expected:
            raise ValueError("issued source reconstruction does not match pre-call pin: " + phase)
        versions.append({"phase": phase, "issuance": manifest, "sha256": observed,
                         "exact_source": source, "reconstructed_after_run": True,
                         "pre_call_digest_matches": True})
    versions.append({"phase": "final-packaging", "path": "apoly/theory343_exploration.py",
                     "sha256": sha256(current.encode()).hexdigest(), "exact_source": current})
    payload = {"schema": "Theory343IssuedExplorationSourceArchive-v1", "versions": versions,
               "authority": "source recovery only; no mathematical claim or replay",
               "automatic_promotions": 0}
    target = ROOT / "theory343-exploration-code-snapshots.json"
    with target.open("x") as stream:
        stream.write(json.dumps(payload, sort_keys=True, separators=(",", ":")) + "\n")
    print(json.dumps({"artifact": target.name, "sha256": sha256(target.read_bytes()).hexdigest()}))


if __name__ == "__main__":
    archive()
