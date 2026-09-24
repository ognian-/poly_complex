"""Freeze the exact non-observer partition and honest bulk effort receipt."""
from collections import Counter
from datetime import datetime,timezone
import gzip,json
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory257_role_kernels import require
from theory258_bulk_selection import selected,MANIFEST

NAMES=['bulk-role-review-v1','bulk-history-review-v1','bulk-higher-review-v1','bulk-native-memory-v1','bulk-tail-review-v1']

def run():
    sample=selected();byid={r['record_id']:r for r in sample};seen=set();packets=[];reject=[]
    for name in NAMES:
        path=f'adjudication/theory258/{name}.jsonl.gz';rows=[json.loads(s) for s in gzip.open(ROOT/path,'rt')]
        for r in rows:
            rid=r['record_id'];require(rid in byid and rid not in seen,'outside/duplicate partition ID');seen.add(rid)
            require(r['payload_sha256']==byid[rid]['payload_sha256'],'changed selected target')
            require(r.get('mathematical_claim_verified') is False and r.get('fresh_mathematical_result') is False and r.get('automatic_promotions')==0,'bulk mathematical authority escalated')
            if r.get('record_role_verified') is False:reject.append(rid)
        packets.append({'path':path,'sha256':file_sha(ROOT/path),'records':len(rows),'by_collection':dict(Counter(r['collection'] for r in rows))})
    missing=[r for r in sample if r['record_id'] not in seen]
    require(len(seen)==27440 and Counter(r['collection'] for r in missing)=={'residual_signatures':500,'coordinates':47},'unexpected remaining partition')
    strict='adjudication/theory258/bulk-native-strict-audit-v1.json';audit=json.loads((ROOT/strict).read_text())
    require(audit['selected']==2104 and audit['all_payloads_and_loop_operands_identical'] is True,'strict audit incomplete')
    corrections='adjudication/theory258/bulk-address-corrections-v1.json';corr=json.loads((ROOT/corrections).read_text())
    require(set(reject)=={r['record_id'] for r in corr['records']},'address overrides do not exactly match rejections')
    args=['theory258-bulk-review.md','theory258-bulk-histories.md','theory258-bulk-higher.md','theory258-bulk-native-memory.md','theory258-bulk-tail.md','theory258-bulk-effort.md']
    result={'schema':'Theory258-bulk-final-partition-v1','selection_manifest_sha256':file_sha(ROOT/MANIFEST),
            'selected':27987,'nonobserver_reviewed':len(seen),'disjoint_main_packets':True,'main_packets':packets,
            'observer_lane_remaining':{'residual_signatures':500,'coordinates':47},
            'completed_address_identity_rejections':sorted(reject),'nonexecuting_arity_defects':['P6873','P6874'],
            'supplementary_overrides':[{'path':x,'sha256':file_sha(ROOT/x)} for x in (strict,corrections)],
            'argument_pins':{x:file_sha(ROOT/x) for x in args},'tests_passed':15,
            'test_command':'PYTHONPATH=apoly python -m unittest test_theory258_bulk_selection test_theory258_bulk_review test_theory258_bulk_extended',
            'first_observed_lane_clock':'2026-09-24 19:40:13 UTC',
            'finalization_clock':datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC'),
            'timing_scope':'Observed agent interval only, starting after initial reads; not independent proof-review time or proof throughput.',
            'new_mathematical_claims_verified':0,'fresh_mathematical_results':0,'automatic_promotions':0,
            'main_adjudication_status':'pending','code_sha256':file_sha(ROOT/'apoly/theory258_bulk_finalize.py')}
    install('adjudication/theory258/bulk-final-partition-v1.json',json_data(result))
    print(json.dumps({k:v for k,v in result.items() if k not in ('main_packets','argument_pins')},indent=2))

if __name__=='__main__':run()
