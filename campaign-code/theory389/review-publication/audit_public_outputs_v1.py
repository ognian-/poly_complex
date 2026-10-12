"""Inspect the actual runtime review traces; no command or construction replay."""
from pathlib import Path
from hashlib import sha256
import gzip,json,re,shlex

R=Path(__file__).resolve().parents[3]
O=Path(__file__).resolve().parent
D='campaign-code/theory389/'
def read(p):
    b=(R/p).read_bytes()
    return json.loads(gzip.decompress(b) if p.endswith('.gz') else b)
def pin(p):
    b=(R/p).read_bytes()
    return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def exact(ref): assert pin(ref['path'])=={k:ref[k] for k in ('path','bytes','sha256')}
def main():
    p=D+'root/public-validation/review-v1.json';review=read(p)
    assert review['status']=='PASS' and review['automatic_promotions']==0
    for k in ('current_configuration','current_manual'):exact(review[k])
    assert review['aliases_equal_published_snapshots'] and review['published_manual_and_config_unchanged']
    assert (R/'search-current.json').read_bytes()==(R/review['current_configuration']['path']).read_bytes()
    assert (R/'search-manual.md').read_bytes()==(R/review['current_manual']['path']).read_bytes()
    assert review['reviewed_library']==dict(total=1002,scoped_results=757,pending_questions=245)
    assert review['checked_services_discovered']==165
    rows=[review['current_info'],review['service_discovery']]+sum([review[k] for k in ('checked_invocations','native_invocations','manual_commands','retrieval_invocations')],[])
    traces={}
    for row in rows:
        assert row['passed'] is True and row['returncode']==row['expected_returncode']
        exact(row['output']); trace=read(row['output']['path']);traces[row['name']]=trace
        assert trace['returncode']==row['returncode'] and trace['default_current_configuration'] is True
        assert trace['command']==(shlex.split(row['command']) if type(row['command'])is str else row['command'])
        assert '--config' not in trace['command']
    services=read('atlas-deltas/theory389/checked-source-services-v1.json')['services'][155:]
    checks=review['checked_invocations'];assert len(checks)==30
    assert {r['service_id'] for r in checks}=={s['id'] for s in services}
    for service in services:
        rr=[r for r in checks if r['service_id']==service['id']]
        assert {r['case_class'] for r in rr}=={'positive','changed','hostile'}
        for row in rr:
            exact(row['input']);output=json.loads(traces[row['name']]['stdout'])
            if row['case_class']=='hostile':assert row['returncode']==2 and output['status']=='guard-rejected'
            else:
                assert row['returncode']==0 and output['status']=='checked'
                assert output['output']['schema']==service['output_schema'] and output['output']['automatic_promotions']==0
    native=review['native_invocations'];assert len(native)==10
    assert {'positive','changed','partial','hostile'}<={r['case_class'] for r in native}
    for row in native:
        trace=traces[row['name']]
        if row['returncode']:
            assert row['returncode']==2 and row['case_class']=='hostile' and trace['stderr']
            continue
        output=json.loads(trace['stdout'])
        assert output['automatic_promotions']==0 and output['atlas_mutated'] is False
        if row['name']=='native-interface-discovery':
            result=output['result']
            assert result['checker_calls']==0 and result['component']=='Euler389'
            assert [i['name'] for i in result['interfaces']]==['Euler-normalization388']
            continue
        result=output['result']['result']
        expected='constructed' if row['case_class'] in {'positive','changed'} else 'budget-stop' if row['case_class']=='partial' else 'no-certificate'
        assert result['status']==row['result_status']==expected
        argv=trace['command'];budget=int(argv[argv.index('--checker-budget')+1])
        assert result['checker_calls']==row['checker_calls']<=budget
    manual=(R/'theory389-search-manual-v1.md').read_text()
    commands=[line.strip() for block in re.findall(r'```bash\n(.*?)```',manual,re.S) for line in block.splitlines() if line.strip()]
    assert len(commands)==review['literal_fenced_commands']==14
    assert commands==[r['command'] for r in review['manual_commands']]
    qualified=read(D+'root/reviewed-record-receiver-qualifications-v4.json')['qualifications']
    queries=review['retrieval_invocations'];assert len(queries)==24
    for q in qualified:
        row=next(r for r in queries if r.get('query')==q['record_id'])
        output=json.loads(traces[row['name']]['stdout'])['result']['reviewed_frontier']
        match=output['matches'][0];record=match['record']
        assert match['exact_address'] and record['id']==q['record_id']
        assert record['statement']==q['current_statement'] and record['guards']==q['current_guards']
        assert record['current_receiver_qualification']==q
        assert record['semantic_executable'] is False and record['native_ports']==0 and record['full_parent_closed'] is False
        if 'retained_residual'in q:assert record['remaining_operand']==q['retained_residual']
    official=[D+'root/official-closure-check-v1.json',D+'root/official-successor-check-v1.json']
    assert all(read(p)['status']=='PASS' for p in official)
    result=dict(schema='Theory389ActualPublicOutputsAudit-v1',status='PASS',root_adjudicated=False,automatic_promotions=0,
        public_review=pin(p),public_review_seal=pin(D+'root/public-validation/seal-v1.json'),
        official_checks=[pin(p) for p in official],actual_trace_packets_checked=len(rows),service_invocations=30,
        native_invocations=10,literal_manual_invocations=14,retrieval_invocations=24,qualified_historical_records=17,
        current_library=1002,current_scoped=757,current_historical_questions=245,new_services=10,total_services=165,
        direct_command_replays=0,goal_completion_claimed=False)
    (O/'public-output-review-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status='PASS',traces=len(rows),current_qualified_records=17)))
if __name__=='__main__':main()
