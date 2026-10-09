"""Capture actual installed coverage and CLI checker outputs, never prospective PASS."""
import json
import subprocess
import sys
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'recurrent'))
from common_v1 import ROOT,read,pin,canonical
BASE='campaign-code/theory367/continuity-prep/'

def execute():
    watch=read('campaign-code/theory367/postchange/continuation-v1/receipt.json')
    assert watch['status']=='PASS' and watch['actual_instance_closed'] is True and watch['captured_branches']==277
    ledger=(ROOT/'discovery-frontier/commitments-v1.jsonl').read_bytes()
    assert len(ledger.splitlines())==835
    runs=[('coverage-final-v1.json',['python3','-B',BASE+'audit_coverage_v1.py',
        '--root-packet',BASE+'root-receiver-applications-v2.json','--verify-evidence',
        '--qualification','theory367-cross-author-pin-and-reference-refinement-v1.json',
        '--new-discoveries','theory367-discovery-candidates-v1.json',
        '--successor','planning/after-theory367/scope-v1.json','--output',BASE+'coverage-final-v1.json']),
        ('official-installed-closure-v1.json',['python3','-B','apoly/research_commitments.py','closure','--scope','campaign-code/theory367/executed-scope-v1.json']),
        ('official-successor-validation-v1.json',['python3','-B','apoly/research_commitments.py','validate','--scope','planning/after-theory367/scope-v1.json'])]
    for name,argv in runs:
        stem=name[:-5];result=subprocess.run(argv,cwd=ROOT,capture_output=True)
        for suffix,raw in [('stdout',result.stdout),('stderr',result.stderr)]:
            with (ROOT/(BASE+stem+'.'+suffix)).open('xb')as out:out.write(raw)
        if name!='coverage-final-v1.json':
            # Exact actual CLI JSON is retained byte-for-byte, not reconstructed.
            with (ROOT/(BASE+name)).open('xb')as out:out.write(result.stdout)
        body=read(BASE+name)
        evidence=dict(schema='Theory367ActualInstalledCommandReceipt-v1',argv=argv,returncode=result.returncode,
            stdout=pin(BASE+stem+'.stdout'),stderr=pin(BASE+stem+'.stderr'),actual_result=pin(BASE+name),
            status=body.get('status'),installed_ledger_event_count=835,automatic_promotions=0)
        with (ROOT/(BASE+stem+'.command.json')).open('xb')as out:out.write(canonical(evidence)+b'\n')
        if result.returncode!=0 or body.get('status')!='PASS':raise RuntimeError('Actual installed check failed: '+name)
        print({'command':name,'status':body['status'],'returncode':result.returncode},flush=True)

if __name__=='__main__':execute()
