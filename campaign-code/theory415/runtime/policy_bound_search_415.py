"""Run the exactly pinned qualified frontend in a historical-policy filesystem view.

The live campaign policy remains controlling. The old AGENTS.md bytes are
verification data for the frozen runtime, not replacement agent instructions.
No hash checker, historical manifest or mathematical source is modified.
"""
from __future__ import annotations

import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'apoly/theory261_search.py').is_file())
CURRENT_POLICY = "51fb37250a090e111bb82ccf6dc30a6972d529f9b81f520ff389262b4be13206"
HISTORICAL_POLICY = "05181547180ce5c67d65bcfb0df5ccc1973c1acb4fc7d43a887ff8bcd95c2682"
SNAPSHOT = "discovery-frontier/policy-history/before-paper-execution-v1/AGENTS.md"
MANIFEST = ".policy-search-view.json"
WRAPPER = "apoly/policy_bound_search_415.py"
QUALIFIED_ENTRYPOINT = "apoly/current_atlas_search_415.py"
QUALIFIED_ENTRYPOINT_SHA256 = "edd0217eae9bcdc706df7f61c44018a76792c6998bec6bb60c82a842204f645b"
LAUNCHER = "campaign-code/theory361/run-python.sh"
INPUT_FLAGS = {"--given", "--request", "--goal", "--state", "--overlay",
               "--adapters", "--axes-json"}


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def policy():
    if digest(ROOT / "AGENTS.md") != CURRENT_POLICY:
        raise ValueError("Current campaign policy changed; review a new binding")
    if digest(ROOT / SNAPSHOT) != HISTORICAL_POLICY:
        raise ValueError("Historical policy snapshot changed")


def file_pin(path):
    path = Path(path)
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw),
                sha256=sha256(raw).hexdigest())


def configuration_binding(config):
    """No inferred frontend and no fallback to an older receiver grammar."""
    config = Path(config)
    value = json.loads(config.read_text())
    binding = value["policy_bound_native_search"]
    frontend = file_pin(ROOT / QUALIFIED_ENTRYPOINT)
    wrapper = file_pin(ROOT / WRAPPER)
    if (frontend["sha256"] != QUALIFIED_ENTRYPOINT_SHA256
            or value.get("entrypoint") != QUALIFIED_ENTRYPOINT
            or binding.get("qualified_entrypoint") != frontend
            or binding.get("entrypoint") != WRAPPER
            or binding.get("implementation") != wrapper
            or binding.get("current_policy") != file_pin(ROOT / "AGENTS.md")
            or binding.get("historical_policy") != file_pin(ROOT / SNAPSHOT)
            or type(binding.get("automatic_promotions")) is not int
            or binding["automatic_promotions"] != 0):
        raise ValueError("Configuration lacks the exact qualified policy route binding")
    return frontend, wrapper


def location(value):
    path = Path(value).absolute()
    # The frozen runtime has literal ../openai/math and ../poly-assist inputs.
    # Keep their actual addresses, without copying or changing either mirror.
    if path.parent.resolve() != ROOT.parent or path == ROOT or path.is_symlink():
        raise ValueError("View must be a distinct nonsymlink sibling of this repository")
    return path


def prepare(directory, config):
    policy()
    directory = location(directory)
    config = Path(config).resolve()
    if not config.is_relative_to(ROOT) or not config.is_file():
        raise ValueError("Configuration must be a repository file")
    frontend, wrapper = configuration_binding(config)
    if directory.exists():
        raise ValueError("Use a new view directory; existing views are never overwritten")
    raw = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=ROOT)
    files = {x.decode() for x in raw.split(b"\0") if x}
    files.add(str(config.relative_to(ROOT)))
    # These losslessly archived historical runtime inputs may be restored but
    # gitignored. They remain checked by the unmodified historical verifier.
    files.update(x for x in ("theory342-native-probes.json", "theory343-native-probes.json",
                              "theory344-native-probes.json") if (ROOT / x).is_file())
    for name in files:
        p = ROOT / name
        if not p.is_file() or p.is_symlink() or not p.resolve().is_relative_to(ROOT):
            raise ValueError("View requires contained regular files: " + name)
    directory.mkdir()
    for name in sorted(files):
        source, target = ROOT / name, directory / name
        target.parent.mkdir(parents=True, exist_ok=True)
        if name == "AGENTS.md":
            target.write_bytes((ROOT / SNAPSHOT).read_bytes())
        else:
            # Regular hardlinks preserve module-relative roots. Never write
            # shared view files; all mathematical verifiers remain active.
            os.link(source, target)
    policy()
    metadata = dict(schema="HistoricalPolicySearchView-v2", repository=str(ROOT),
                    directory=str(directory), files=len(files),
                    configuration=str(config.relative_to(ROOT)),
                    configuration_sha256=digest(config),
                    current_policy_sha256=CURRENT_POLICY,
                    historical_policy_sha256=HISTORICAL_POLICY,
                    historical_snapshot=SNAPSHOT,
                    qualified_entrypoint=frontend, policy_wrapper=wrapper,
                    native_entrypoint_sha256=frontend["sha256"],
                    launcher_sha256=digest(ROOT / LAUNCHER),
                    only_substitution="AGENTS.md", automatic_promotions=0,
                    hardlinked_files_must_not_be_edited=True)
    (directory / MANIFEST).write_text(json.dumps(metadata, indent=2, sort_keys=True) + "\n")
    return metadata


def verify(directory):
    policy()
    directory = location(directory)
    meta = json.loads((directory / MANIFEST).read_text())
    if (meta.get("schema") != "HistoricalPolicySearchView-v2"
            or meta.get("repository") != str(ROOT) or meta.get("directory") != str(directory)
            or meta.get("current_policy_sha256") != CURRENT_POLICY
            or meta.get("historical_policy_sha256") != HISTORICAL_POLICY
            or meta.get("only_substitution") != "AGENTS.md"
            or type(meta.get("automatic_promotions")) is not int
            or meta["automatic_promotions"] != 0):
        raise ValueError("Invalid historical-policy view declaration")
    relative = Path(meta["configuration"])
    if relative.is_absolute() or ".." in relative.parts:
        raise ValueError("Invalid configuration address")
    frontend, wrapper = configuration_binding(ROOT / relative)
    if (meta.get("qualified_entrypoint") != frontend
            or meta.get("policy_wrapper") != wrapper
            or digest(directory / WRAPPER) != wrapper["sha256"]
            or digest(directory / "AGENTS.md") != HISTORICAL_POLICY
            or digest(ROOT / relative) != meta["configuration_sha256"]
            or digest(directory / relative) != meta["configuration_sha256"]
            or digest(ROOT / QUALIFIED_ENTRYPOINT) != meta["native_entrypoint_sha256"]
            or digest(directory / QUALIFIED_ENTRYPOINT) != meta["native_entrypoint_sha256"]
            or digest(ROOT / LAUNCHER) != meta["launcher_sha256"]
            or digest(directory / LAUNCHER) != meta["launcher_sha256"]):
        raise ValueError("Changed view policy, configuration or entry point")
    if (directory / "AGENTS.md").stat().st_ino == (ROOT / "AGENTS.md").stat().st_ino:
        raise ValueError("Historical policy must not share the current policy inode")
    return meta


def run(directory, arguments):
    before = verify(directory)
    if arguments and arguments[0] == "--":
        arguments = arguments[1:]
    if not arguments or "--config" in arguments or any(x.startswith("--config=") for x in arguments):
        raise ValueError("Supply one search command; configuration belongs to the prepared view")
    forwarded = list(arguments)
    for i, token in enumerate(forwarded):
        if token in INPUT_FLAGS and i + 1 < len(forwarded) and forwarded[i + 1] != "-":
            forwarded[i + 1] = str(Path(forwarded[i + 1]).resolve())
        elif "=" in token and token.split("=", 1)[0] in INPUT_FLAGS:
            flag, value = token.split("=", 1)
            if value != "-":
                forwarded[i] = flag + "=" + str(Path(value).resolve())
    command = ["./" + LAUNCHER, before["qualified_entrypoint"]["path"], "--config",
               before["configuration"], *forwarded]
    result = subprocess.run(command, cwd=directory, text=True, capture_output=True,
                            env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    after = verify(directory)
    if after != before:
        raise ValueError("View declaration changed during execution")
    try:
        output = json.loads(result.stdout)
    except json.JSONDecodeError:
        output = result.stdout
    return dict(schema="PolicyBoundSearchResult-v1", view=before, argv=command,
                returncode=result.returncode, result=output, stderr=result.stderr,
                automatic_promotions=0, historical_verifiers_unmodified=True), result.returncode


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    p = commands.add_parser("prepare")
    p.add_argument("--directory", required=True)
    p.add_argument("--config", default=str(ROOT / "search-current.json"))
    p = commands.add_parser("run")
    p.add_argument("--directory", required=True)
    p.add_argument("search_arguments", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    try:
        if args.command == "prepare":
            result, code = prepare(args.directory, args.config), 0
        else:
            result, code = run(args.directory, args.search_arguments)
        print(json.dumps(result, sort_keys=True, indent=2))
        return code
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as error:
        print(json.dumps(dict(status="rejected", reason=str(error), automatic_promotions=0)), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
