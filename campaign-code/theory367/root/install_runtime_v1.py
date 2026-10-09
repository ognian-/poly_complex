"""Root reviewed finite-runtime installation, before any successor live seal."""
import json
from pathlib import Path
from hashlib import sha256
ROOT=Path(__file__).resolve().parents[3]
PREP=ROOT/'campaign-code/theory367/runtime-prep'
def pin(p):
    raw=(ROOT/p).read_bytes();return dict(path=p,sha256=sha256(raw).hexdigest())
def write(p,d):
    with (ROOT/p).open('x') as f:json.dump(d,f,indent=2,sort_keys=True);f.write('\n')
def install():
    plan=json.loads((PREP/'installation-plan-v1.json').read_text())
    for row in plan['files']:assert pin(row['prepared'])['sha256']==row['sha256']
    author=json.loads((PREP/'author-port-contract-v1.json').read_text())
    for row in author['pins']:assert pin(row['path'])['sha256']==row['sha256']
    author.update(root_review_accepted=True,adjudicated_by='root',
        original_advisory_contract=pin('campaign-code/theory367/runtime-prep/author-port-contract-v1.json'),
        root_review_evidence=[pin('campaign-code/theory367/review/math-higher-clock/advisory-packet-v2.json'),
          pin('campaign-code/theory367/review/math-geometry-root/advisory-packet-v2.json')],
        root_review='Actual authored routines and strict adapters read. Four supplied-input computations only; analytical, geometric and general-language claims are written authority. Expected full outputs remain independently supplied. Allocation guards precede unbounded parsing/exponentiation; unexpected code faults propagate.')
    ac='theory367-reviewed-author-port-contract-v1.json';write(ac,author)
    op=json.loads((PREP/'operational-contract-v1.json').read_text());op['author_contract']=ac
    op['original_advisory_contract']=pin('campaign-code/theory367/runtime-prep/operational-contract-v1.json')
    op['adjudicated_by']='root';write('theory367-operational-contract-v1.json',op)
    for row in plan['files']:
        text=(ROOT/row['prepared']).read_text()
        if row['install'].endswith('ports.py'):
            text=text.replace("AUTHOR_CONTRACT_PATH = 'campaign-code/theory367/runtime-prep/author-port-contract-v1.json'",f"AUTHOR_CONTRACT_PATH = '{ac}'")
            text=text.replace("AUTHOR_CONTRACT_SHA = 'PENDING'",f"AUTHOR_CONTRACT_SHA = '{pin(ac)['sha256']}'")
        if row['install'].endswith('live_search_current.py'):
            text=text.replace('campaign-code/theory367/runtime-prep/operational-contract-v1.json','theory367-operational-contract-v1.json')
        with (ROOT/row['install']).open('x') as f:f.write(text)
    pins={r['path']:r for r in author['pins']}
    for p in (ac,'theory367-operational-contract-v1.json','apoly/theory367_ports.py','apoly/theory367_interfaces.py','apoly/theory367_search_extension.py'):
        pins[p]=pin(p)
    for p in PREP.glob('independent*.json'):pins[str(p.relative_to(ROOT))]=pin(str(p.relative_to(ROOT)))
    dependency=dict(schema='Theory367FiniteRuntimeDependencies-v1',automatic_promotions=0,
       new_native_rules=4,new_native_interfaces=4,native_rules=427,native_interfaces=439,
       root_review_accepted=True,finite_arithmetic_only=True,literal_ports=plan['literal_ports'],
       pins=list(pins.values()),parent_manifests=[pin('theory365-runtime-dependencies.json'),pin('theory365-search-revision-dependencies.json')],
       reviewed_unactivated_service=pin('apoly/theory367_services.py'),root_review_evidence=author['root_review_evidence'])
    dp='theory367-runtime-dependencies.json';write(dp,dependency)
    service=ROOT/'apoly/theory367_services.py';text=service.read_text();assert text.count("\nDEPENDENCY_SHA='PENDING'\n")==1
    service.write_text(text.replace("\nDEPENDENCY_SHA='PENDING'\n",f"\nDEPENDENCY_SHA='{pin(dp)['sha256']}'\n",1))
    write('campaign-code/theory367/root/runtime-install-receipt-v1.json',dict(schema='Theory367RootRuntimeInstallation-v1',automatic_promotions=0,
       root_review_accepted=True,installed_files=[pin(r['install'])for r in plan['files']],runtime_dependency=pin(dp),
       actual_successor_live_initialization=False,extension_seal_pending=True))
    print('PASS reviewed four finite ports installed; successor activation remains pending')
if __name__=='__main__':install()
