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
import types

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'apoly/theory261_search.py').is_file())
CURRENT_POLICY = "228ba4ebf950e0313b9245cb9fb5c71e8fde14e175a757328d71891cc1f8dda2"
HISTORICAL_POLICY = "05181547180ce5c67d65bcfb0df5ccc1973c1acb4fc7d43a887ff8bcd95c2682"
SNAPSHOT = "discovery-frontier/policy-history/before-paper-execution-v1/AGENTS.md"
MANIFEST = ".policy-search-view.json"
WRAPPER = "campaign-code/theory438/policy-migration/policy_bound_search_438_v3.py"
MIGRATION_VALIDATOR = "campaign-code/theory438/policy-migration/migration_contract_v3.py"
MIGRATION_VALIDATOR_SHA256 = "612fadfcc8f8611b097ce9f4fb81dc354d179df6b7abd43aea2e75d640e31442"
QUALIFIED_ENTRYPOINT = "apoly/current_atlas_search_417.py"
QUALIFIED_ENTRYPOINT_SHA256 = "8f0a38d5ee1a018b029a8d83ffc5b80fafd972324ad33019adffb5d3e1602e59"
LAUNCHER = "campaign-code/theory361/run-python.sh"
SYSTEM_PYTHON = "/usr/bin/python3.14"
SYSTEM_PYTHON_SHA256 = "93b8c86719ce3cab09ca70eab7cbbb060d6b23b61b71d5a760b8ba20e9669813"
SYSTEM_PYTHON_BYTES = 14040
SYSTEM_PYTHON_VERSION = "3.14.7 (main, Sep 21 2026, 02:07:22) [GCC 15.3.0]"
INHERITED_ENTRYPOINT = "apoly/current_atlas_search_389.py"
COMBINED_ENTRYPOINT = "apoly/current_atlas_search_qualified_435.py"
COMBINED_ENTRYPOINT_SHA256 = "0f52ad9e5020f0b4d44a70fe76cdfba3a042b93eadc6e9ef271ce0389e5b5b65"
INPUT_FLAGS = {"--given", "--request", "--goal", "--state", "--overlay",
               "--adapters", "--axes-json"}


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def migration_validator():
    raw = (ROOT / MIGRATION_VALIDATOR).read_bytes()
    if sha256(raw).hexdigest() != MIGRATION_VALIDATOR_SHA256:
        raise ValueError("Changed migration validator")
    module = types.ModuleType("migration438")
    module.__file__ = str(ROOT / MIGRATION_VALIDATOR)
    exec(compile(raw, module.__file__, "exec"), module.__dict__)
    return module


def policy():
    if digest(ROOT / "AGENTS.md") != CURRENT_POLICY:
        raise ValueError("Current campaign policy changed; review a new binding438")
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
    combined = file_pin(ROOT / COMBINED_ENTRYPOINT)
    reviewed = value['reviewed_frontier']
    if (combined['sha256'] != COMBINED_ENTRYPOINT_SHA256
            or reviewed.get('combined_entrypoint') != COMBINED_ENTRYPOINT
            or reviewed.get('combined_operator') != combined
            or combined not in reviewed.get('operator_dependencies', [])):
        raise ValueError('Configuration lacks the pinned current combined retrieval route')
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
            or digest(directory / COMBINED_ENTRYPOINT) != COMBINED_ENTRYPOINT_SHA256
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


def system_python_identity():
    """The fixed engine hashes CPython bytecode; do not substitute an interpreter."""
    executable = Path(SYSTEM_PYTHON)
    raw = executable.read_bytes()
    if len(raw) != SYSTEM_PYTHON_BYTES or sha256(raw).hexdigest() != SYSTEM_PYTHON_SHA256:
        raise ValueError("Pinned native interpreter bytes changed")
    output = subprocess.check_output([SYSTEM_PYTHON, "-I", "-B", "-c",
        "import json,sys;print(json.dumps([sys.version,sys.implementation.name,sys.implementation.cache_tag]))"], text=True)
    identity = json.loads(output)
    if identity != [SYSTEM_PYTHON_VERSION, "cpython", "cpython-314"]:
        raise ValueError("Pinned native interpreter identity changed")
    return dict(path=SYSTEM_PYTHON, bytes=len(raw), sha256=SYSTEM_PYTHON_SHA256,
                version=identity[0], implementation=identity[1], cache_tag=identity[2])


def live_native_binding(configuration, *, candidate=False):
    """Validate all415,416 and417 admissions against the actual current-policy repository."""
    frontend, _ = configuration_binding(ROOT / configuration)
    raw = (ROOT / QUALIFIED_ENTRYPOINT).read_bytes()
    if sha256(raw).hexdigest() != frontend["sha256"]:
        raise ValueError("Live native frontend changed")
    path = str(ROOT / "apoly")
    if path not in sys.path:
        sys.path.insert(0, path)
    router = types.ModuleType("policy_live_router417")
    router.__file__ = str(ROOT / QUALIFIED_ENTRYPOINT)
    exec(compile(raw, router.__file__, "exec"), router.__dict__)
    config, _ = router.frozen.load_config(ROOT / configuration)
    validator = migration_validator()
    components = [(417, router, 'current'), (416, router.previous, 'continuation416'),
                  (415, router.previous.previous, 'recorder415')]
    admissions = {}
    for number, frontend_module, name in components:
        spec = config[frontend_module.CONFIG_KEY]
        doc = json.loads(validator.checked(spec['admission']))
        admissions[name] = validator.validate(doc, number, candidate=candidate)
        if not candidate:
            frontend_module.validate_admission(doc)
    # Euler389 has no current-policy dependency; check its unchanged admission too.
    admissions['euler389'] = router.previous.previous.previous.extension(config)
    if admissions['euler389'] is None:
        raise ValueError('Exact unchanged Euler389 admission required')
    return router, admissions



def dispatch_request(router, forwarded):
    """Use the real frontend parser; route only its explicit new receiver."""
    parser = router.frozen.parser()
    parser._subparsers._group_actions[0].choices["query"].add_argument("--reviewed-only", action="store_true")
    args = parser.parse_args(forwarded)
    paths = [getattr(args, k, None) for k in ("request", "given", "goal", "overlay", "adapters", "axes_json", "state")]
    if paths.count("-") > 1:
        raise ValueError("At most one JSON input may use stdin")
    stdin_value = None
    component = args.command == "interfaces" and args.output_sort in (router.OUTPUT, router.previous.OUTPUT, router.previous.previous.OUTPUT)
    if args.command == "native":
        # Preserve a stdin request for the actual subprocess after inspecting it.
        if str(args.request) == "-":
            stdin_value = sys.stdin.read(4_000_001)
            original = sys.stdin
            import io
            try:
                sys.stdin = io.StringIO(stdin_value)
                request = router.strict_read("-")
            finally:
                sys.stdin = original
        else:
            request = router.strict_read(args.request)
        component = type(request) is dict and request.get("interface") in (router.INTERFACE, router.previous.INTERFACE, router.previous.previous.INTERFACE)
    return args.command, component, stdin_value


def private_candidate_native(router, admissions, arguments):
    """Explicit Python review API; no CLI/configuration flag enables candidates."""
    if Path(sys.executable).resolve() != Path(SYSTEM_PYTHON).resolve():
        raise ValueError("Private native review requires pinned system interpreter")
    parser = router.frozen.parser()
    parser._subparsers._group_actions[0].choices['query'].add_argument('--reviewed-only', action='store_true')
    args = parser.parse_args(arguments)
    request = router.strict_read(args.request) if args.command == 'native' else None
    for front, name in [(router, 'current'), (router.previous, 'continuation416'), (router.previous.previous, 'recorder415')]:
        if ((args.command == 'native' and request.get('interface') == front.INTERFACE)
                or (args.command == 'interfaces' and args.output_sort == front.OUTPUT)):
            if hasattr(args, 'limit'):
                router.frozen.bounded(args.limit, 1, 64, 'limit')
            inputs = router.native_inputs(args, request) if args.command == 'native' else None
            return front.run_component(args, admissions[name], inputs)
    raise ValueError("No candidate native component route")


def run(directory, arguments, *, candidate=False):
    before = verify(directory)
    if arguments and arguments[0] == "--":
        arguments = arguments[1:]
    if not arguments or any(x.startswith("--") and len(x.split("=", 1)[0]) > 2 and "--config".startswith(x.split("=", 1)[0]) for x in arguments):
        raise ValueError("Supply one search command; configuration belongs to the prepared view")
    forwarded = list(arguments)
    for i, token in enumerate(forwarded):
        if token in INPUT_FLAGS and i + 1 < len(forwarded) and forwarded[i + 1] != "-":
            forwarded[i + 1] = str(Path(forwarded[i + 1]).resolve())
        elif "=" in token and token.split("=", 1)[0] in INPUT_FLAGS:
            flag, value = token.split("=", 1)
            if value != "-":
                forwarded[i] = flag + "=" + str(Path(value).resolve())
    router, admission_before = live_native_binding(before["configuration"], candidate=candidate)
    command_name, component, stdin_value = dispatch_request(router, forwarded)
    if component:
        interpreter = system_python_identity()
        command = [SYSTEM_PYTHON, "-I", "-B", QUALIFIED_ENTRYPOINT, "--config",
                   before["configuration"], *forwarded]
        execution_root = ROOT
        route = "Recorder415-Continuation416-PrincipalProduct417-live-current-policy"
    else:
        interpreter = dict(launcher=LAUNCHER, sha256=before["launcher_sha256"],
                           scope="Unchanged inherited Sage launcher; exact interpreter is its frozen environment")
        inherited_entrypoint = COMBINED_ENTRYPOINT if command_name in ("info", "query") else INHERITED_ENTRYPOINT
        command = ["./" + LAUNCHER, inherited_entrypoint, "--config",
                   before["configuration"], *forwarded]
        execution_root = Path(directory)
        route = ("Source435-combined-current-records-historical-policy-view" if command_name in ("info", "query")
                 else "Source-Euler389-historical-policy-view")
    if candidate and component:
        if stdin_value is not None:
            raise ValueError("Private candidate subprocess review requires explicit request file")
        output = private_candidate_native(router, admission_before, forwarded)
        command = ["private-python-api", WRAPPER, "private_candidate_native", *forwarded]
        result = subprocess.CompletedProcess(command, 0, json.dumps(output), "")
    else:
        result = subprocess.run(command, cwd=execution_root, text=True, capture_output=True,
                                input=stdin_value, env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    after = verify(directory)
    _, admission_after = live_native_binding(before["configuration"], candidate=candidate)
    if after != before or admission_after != admission_before:
        raise ValueError("View or full live native admission changed during execution")
    if component and system_python_identity() != interpreter:
        raise ValueError("Native interpreter changed during execution")
    try:
        output = json.loads(result.stdout)
    except json.JSONDecodeError:
        output = result.stdout
    if not component and command_name == "info" and result.returncode == 0:
        # All three live admissions were validated; historical component metadata is retained.
        euler = admission_before['euler389']
        output['result']['native_composition_extension'] = dict(
            rules=euler['rules'], interfaces=euler['interfaces'], raw_types=euler['raw_types'],
            component_dispatch=True, inherited_rules=427, inherited_interfaces=439,
            current_entrypoint_rule_union=430, current_entrypoint_interface_union=440,
            cross_component_casts=0)
        inherited = admission_before["recorder415"]
        continuation = admission_before["continuation416"]
        current = admission_before["current"]
        output["result"]["native_recorder_principal_extension"] = dict(
            component="RecorderPrincipal415", rules=inherited["rules"],
            interfaces=inherited["interfaces"], raw_types=inherited["raw_types"],
            inherited_Source_rules=427, inherited_Source_interfaces=439,
            Euler389_rules=3, Euler389_interfaces=1, new_component_rules=2,
            new_component_interfaces=1, current_entrypoint_rule_union=432,
            current_entrypoint_interface_union=441, cross_component_casts=0)
        output["result"]["native_recorder_continuation_extension"] = dict(
            component="RecorderContinuation114_416", rules=continuation["rules"],
            interfaces=continuation["interfaces"], raw_types=continuation["raw_types"],
            inherited_Source_rules=427, inherited_Source_interfaces=439,
            Euler389_rules=3, Euler389_interfaces=1, Recorder415_rules=2,
            Recorder415_interfaces=1, new_component_rules=2,
            new_component_interfaces=1, current_entrypoint_rule_union=434,
            current_entrypoint_interface_union=442, cross_component_casts=0)
        output["result"]["native_principal_product_extension"] = dict(
            component="PrincipalProduct417", rules=current["rules"],
            interfaces=current["interfaces"], raw_types=current["raw_types"],
            inherited_Source_rules=427, inherited_Source_interfaces=439,
            Euler389_rules=3, Euler389_interfaces=1, Recorder415_rules=2,
            Recorder415_interfaces=1, RecorderContinuation416_rules=2,
            RecorderContinuation416_interfaces=1, new_component_rules=2,
            new_component_interfaces=1, current_entrypoint_rule_union=436,
            current_entrypoint_interface_union=443, cross_component_casts=0)
    return dict(schema="PolicyBoundSearchResult-v3", review_mode="candidate-private-api" if candidate else "root-admitted", root_admission_pending=candidate, view=before, argv=command,
                execution_route=route, execution_cwd=str(execution_root), interpreter=interpreter,
                current_native_admission_checked_before_and_after=True,
                new_component_uses_historical_policy_view=False,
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
