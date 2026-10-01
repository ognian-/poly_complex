"""Freeze already root-reviewed runtime dependencies; do not execute receivers."""
from theory257_adjudication import ROOT,file_sha,install,json_data

def build():
    paths=['apoly/autonomous_runtime.py','apoly/theory344_inherited_guard.py',
        'apoly/theory343_interfaces.py','apoly/theory343_live_search_current.py',
        'theory344-main-integration.md']
    for family in ('overlap','uniform','pole','cross'):
        paths += ['apoly/theory344_'+family+'.py','theory344-'+family+'.md']
    result=dict(schema='Theory344RuntimeDependencies-v1',automatic_promotions=0,
        main_review=dict(path='theory344-main-integration.md',sha256=file_sha(ROOT/'theory344-main-integration.md')),
        pins=[dict(path=p,sha256=file_sha(ROOT/p)) for p in sorted(paths)],
        reviewed_unactivated_service=dict(path='apoly/theory344_services.py',sha256=file_sha(ROOT/'apoly/theory344_services.py')),
        allowed_activation='sole literal PENDING digest replacement;no other service source change',
        inherited_pins='parent pins retain historical342;current342rotation rejection has separately pinned fresh contract',
        supersedes_unactivated=dict(path='theory344-runtime-dependencies.json',sha256=file_sha(ROOT/'theory344-runtime-dependencies.json'),reason='Preactivation refinement groups legacy6D metadata as historical and corrects five-passages inventory;v1 never activated'),
        not_a_malicious_code_sandbox=True)
    install('theory344-runtime-dependencies-v2.json',json_data(result))
    print(file_sha(ROOT/'theory344-runtime-dependencies-v2.json'),flush=True)

if __name__=='__main__':build()
