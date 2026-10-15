"""Create a new policy proposal; the sealed v1 wrapper remains untouched."""
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).resolve().parent;R=D.parents[4]
source=R/'campaign-code/theory415/runtime/policy_bound_search_415.py'
s=source.read_text().replace('import sys\n','import sys\nimport types\n')
s=s.replace('INPUT_FLAGS =', '''SYSTEM_PYTHON = "/usr/bin/python3.14"
SYSTEM_PYTHON_SHA256 = "93b8c86719ce3cab09ca70eab7cbbb060d6b23b61b71d5a760b8ba20e9669813"
SYSTEM_PYTHON_BYTES = 14040
SYSTEM_PYTHON_VERSION = "3.14.7 (main, Sep 21 2026, 02:07:22) [GCC 15.3.0]"
INHERITED_ENTRYPOINT = "apoly/current_atlas_search_389.py"
INPUT_FLAGS =''')
begin=s.index('def run(directory, arguments):');end=s.index('\n\ndef main():',begin)
s=s[:begin]+'''def system_python_identity():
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


def live_native_binding(configuration):
    """Validate the full415 admission against the actual current-policy repository."""
    frontend, _ = configuration_binding(ROOT / configuration)
    raw = (ROOT / QUALIFIED_ENTRYPOINT).read_bytes()
    if sha256(raw).hexdigest() != frontend["sha256"]:
        raise ValueError("Live native frontend changed")
    path = str(ROOT / "apoly")
    if path not in sys.path:
        sys.path.insert(0, path)
    router = types.ModuleType("policy_live_router415")
    router.__file__ = str(ROOT / QUALIFIED_ENTRYPOINT)
    exec(compile(raw, router.__file__, "exec"), router.__dict__)
    config, _ = router.frozen.load_config(ROOT / configuration)
    admission = router.extension(config)
    if admission is None:
        raise ValueError("Exact live415 native admission required")
    return router, admission


def dispatch_request(router, forwarded):
    """Use the real frontend parser; route only its explicit new receiver."""
    parser = router.frozen.parser()
    parser._subparsers._group_actions[0].choices["query"].add_argument("--reviewed-only", action="store_true")
    args = parser.parse_args(forwarded)
    paths = [getattr(args, k, None) for k in ("request", "given", "goal", "overlay", "adapters", "axes_json", "state")]
    if paths.count("-") > 1:
        raise ValueError("At most one JSON input may use stdin")
    stdin_value = None
    component = args.command == "interfaces" and args.output_sort == router.OUTPUT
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
        component = type(request) is dict and request.get("interface") == router.INTERFACE
    return args.command, component, stdin_value


def run(directory, arguments):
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
    router, admission_before = live_native_binding(before["configuration"])
    command_name, component, stdin_value = dispatch_request(router, forwarded)
    if component:
        interpreter = system_python_identity()
        command = [SYSTEM_PYTHON, "-I", "-B", QUALIFIED_ENTRYPOINT, "--config",
                   before["configuration"], *forwarded]
        execution_root = ROOT
        route = "RecorderPrincipal415-live-current-policy"
    else:
        interpreter = dict(launcher=LAUNCHER, sha256=before["launcher_sha256"],
                           scope="Unchanged inherited Sage launcher; exact interpreter is its frozen environment")
        command = ["./" + LAUNCHER, INHERITED_ENTRYPOINT, "--config",
                   before["configuration"], *forwarded]
        execution_root = Path(directory)
        route = "Source-Euler389-historical-policy-view"
    result = subprocess.run(command, cwd=execution_root, text=True, capture_output=True,
                            input=stdin_value, env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
    after = verify(directory)
    _, admission_after = live_native_binding(before["configuration"])
    if after != before or admission_after != admission_before:
        raise ValueError("View or full live native admission changed during execution")
    if component and system_python_identity() != interpreter:
        raise ValueError("Native interpreter changed during execution")
    try:
        output = json.loads(result.stdout)
    except json.JSONDecodeError:
        output = result.stdout
    if not component and command_name == "info" and result.returncode == 0:
        # Exact metadata of the validated415 admission; inherited430/440 remains
        # in its original Euler component field rather than being rewritten.
        output["result"]["native_recorder_principal_extension"] = dict(
            component="RecorderPrincipal415", rules=admission_before["rules"],
            interfaces=admission_before["interfaces"], raw_types=admission_before["raw_types"],
            inherited_Source_rules=427, inherited_Source_interfaces=439,
            Euler389_rules=3, Euler389_interfaces=1, new_component_rules=2,
            new_component_interfaces=1, current_entrypoint_rule_union=432,
            current_entrypoint_interface_union=441, cross_component_casts=0)
    return dict(schema="PolicyBoundSearchResult-v2", view=before, argv=command,
                execution_route=route, execution_cwd=str(execution_root), interpreter=interpreter,
                current_native_admission_checked_before_and_after=True,
                new_component_uses_historical_policy_view=False,
                returncode=result.returncode, result=output, stderr=result.stderr,
                automatic_promotions=0, historical_verifiers_unmodified=True), result.returncode
'''+s[end:]
p=D/'policy_bound_search_415_v2.py';p.write_text(s)
print(json.dumps(dict(path=str(p.relative_to(R)),bytes=p.stat().st_size,sha256=sha256(p.read_bytes()).hexdigest()),indent=2))
