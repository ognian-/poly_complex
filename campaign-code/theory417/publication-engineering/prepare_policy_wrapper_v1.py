"""Prepare417 policy dispatch with explicit three-generation native validation."""
from pathlib import Path
from hashlib import sha256
import difflib
R=Path(__file__).resolve().parents[3];D=R/'campaign-code/theory417/publication-engineering'
old=(R/'apoly/policy_bound_search_416.py').read_text();s=old
s=s.replace('WRAPPER = "apoly/policy_bound_search_416.py"','WRAPPER = "apoly/policy_bound_search_417.py"').replace('QUALIFIED_ENTRYPOINT = "apoly/current_atlas_search_416.py"','QUALIFIED_ENTRYPOINT = "apoly/current_atlas_search_417.py"')
s=s.replace('58859922890c1e521860227e77c590523e2ea902f09c26341baef68ef1d93070',sha256((R/'campaign-code/theory417/runtime/current_atlas_search_417.py').read_bytes()).hexdigest())
s=s.replace('Validate both415 and416 admissions','Validate all415,416 and417 admissions').replace('policy_live_router416','policy_live_router417')
s=s.replace('    inherited = router.previous.extension(config)\n    if current is None or inherited is None:\n        raise ValueError("Exact live415 and416 native admissions required")\n    return router, dict(current=current, inherited=inherited)', '''    continuation416 = router.previous.extension(config)
    recorder415 = router.previous.previous.extension(config)
    if current is None or continuation416 is None or recorder415 is None:
        raise ValueError("Exact live415,416 and417 native admissions required")
    return router, dict(current=current, continuation416=continuation416, recorder415=recorder415)''')
s=s.replace('(router.OUTPUT, router.previous.OUTPUT)','(router.OUTPUT, router.previous.OUTPUT, router.previous.previous.OUTPUT)').replace('(router.INTERFACE, router.previous.INTERFACE)','(router.INTERFACE, router.previous.INTERFACE, router.previous.previous.INTERFACE)')
s=s.replace('request = router.previous.strict_read','request = router.strict_read')
s=s.replace('Recorder415-or-Continuation416-live-current-policy','Recorder415-Continuation416-PrincipalProduct417-live-current-policy')
s=s.replace('# Both live admissions were validated; inherited metadata is retained.','# All three live admissions were validated; historical component metadata is retained.')
s=s.replace('inherited = admission_before["inherited"]\n        current = admission_before["current"]','inherited = admission_before["recorder415"]\n        continuation = admission_before["continuation416"]\n        current = admission_before["current"]')
s=s.replace('component="RecorderContinuation114_416", rules=current["rules"],\n            interfaces=current["interfaces"], raw_types=current["raw_types"]','component="RecorderContinuation114_416", rules=continuation["rules"],\n            interfaces=continuation["interfaces"], raw_types=continuation["raw_types"]')
a=s.index('    return dict(schema="PolicyBoundSearchResult-v2"')
s=s[:a]+'''        output["result"]["native_principal_product_extension"] = dict(
            component="PrincipalProduct417", rules=current["rules"],
            interfaces=current["interfaces"], raw_types=current["raw_types"],
            inherited_Source_rules=427, inherited_Source_interfaces=439,
            Euler389_rules=3, Euler389_interfaces=1, Recorder415_rules=2,
            Recorder415_interfaces=1, RecorderContinuation416_rules=2,
            RecorderContinuation416_interfaces=1, new_component_rules=2,
            new_component_interfaces=1, current_entrypoint_rule_union=436,
            current_entrypoint_interface_union=443, cross_component_casts=0)
'''+s[a:]
p=D/'policy_bound_search_417.py';assert not p.exists()or p.read_text()==s;p.write_text(s)
(D/'policy-wrapper-diff-v1.patch').write_text(''.join(difflib.unified_diff(old.splitlines(True),s.splitlines(True),fromfile='apoly/policy_bound_search_416.py',tofile='apoly/policy_bound_search_417.py')))
print(sha256(p.read_bytes()).hexdigest(),len(p.read_bytes()))
