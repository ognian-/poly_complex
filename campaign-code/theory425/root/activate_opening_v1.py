"""Root activation after exact reviewed logical-ledger installation; no mathematics."""
from pathlib import Path
from hashlib import sha256
import importlib.util
import json
import os
import sys

ROOT = Path(__file__).resolve().parents[3]
OWNED = 'campaign-code/theory425/root/'

def pin(path):
    raw = (ROOT / path).read_bytes()
    assert len(raw) < 100_000_000
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())

def read(path):
    return json.loads((ROOT / path).read_bytes())

def fresh(path, value):
    dest = ROOT / path
    assert not dest.exists(), path
    raw = (json.dumps(value, indent=2, sort_keys=True) + '\n').encode()
    assert len(raw) < 100_000_000
    dest.write_bytes(raw)
    return pin(path)

def main():
    assert sys.argv[1:] == ['--root-only']
    transport = ROOT / 'campaign-code/theory424/ledger-engineering/segmented_ledger_v1.py'
    assert sha256(transport.read_bytes()).hexdigest() == 'bf5ef2774c3af611e501d867bf81789fd98d2f38e00909fba67b1293a0abd8c1'
    spec = importlib.util.spec_from_file_location('theory425_root_activation_transport', transport)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    with module.root_lock(ROOT):
        installed = read('campaign-code/theory425/opening-engineering/root-install-v1.json')
        assert installed['status'] == 'INSTALLED-ROOT-POINTER-ACTIVATION-PENDING'
        assert read('discovery-frontier/commitments-current-v1.json')['manifest'] == installed['manifest']
        for ref in installed['artifacts']:
            assert pin(ref['path']) == ref, ref['path']
        prior_raw = (ROOT / (OWNED + 'predecessor-current-pointer-v1.json')).read_bytes()
        assert (ROOT / 'research-frontier-current.json').read_bytes() == prior_raw
        pointer = json.loads(prior_raw)
        scope = installed['scope']
        state = read(scope['path'])
        assert state['root_adjudicated'] and state['campaign'] == 'Theory425'
        assert state['authorized_campaigns'] == [424, 425, 426, 427]
        assert state['completed_campaigns_in_batch'] == [424]
        snapshot = module.LedgerSnapshot(ROOT, installed['manifest'])
        snapshot.verify_prefix(state['opening_prefix'], state['opening_event_count'])
        snapshot.finish()
        qualification = fresh(OWNED + 'opening-qualification-v1.json', dict(
            schema='Theory425RootOpeningQualification-v1', campaign=425,
            root_adjudicated=True, adjudicated_by='root', automatic_promotions=0,
            actual_opening=True, execution_scope=scope,
            opening_adapter_admission=pin(OWNED + 'opening-adapter-admission-v1.json'),
            installation=pin('campaign-code/theory425/opening-engineering/root-install-v1.json'),
            canonical_validation=pin(OWNED + 'opening/canonical-validation-v1.json'),
            inventory=pin(OWNED + 'opening/inventory-v1.json'),
            logical_manifest=installed['manifest'],
            qualification='Complete inherited questions and guards retained. Opening authorizes research, with no new mathematical conclusion or completed broader obligation. Legacy physical ledger is immutable; current checks use the logical segmented stream.',
            mathematical_execution_credit=0, source_execution_credit=0))
        pointer.update(
            active_campaign='Theory425', active_campaign_status='open',
            active_baseline=pin(OWNED + 'baseline-v1.json'), active_execution_scope=scope,
            commitment_scope=scope, current_opening_portfolio=pin(OWNED + 'opening/execution-view-v1.json'),
            current_opening_portfolio_format='exact-reference-view',
            current_opening_materializer=pin('campaign-code/theory425/opening-engineering/materialize_tests_v1.py'),
            current_logical_commitment_manifest=installed['manifest'],
            theory425_current_execution_scope=scope, theory425_opening_qualification=qualification,
            campaign_index=2, completed_campaigns_in_batch=[424],
            batch_research_scopes_achieved=[424], batch_actual_clean_receipts=[pointer['actual_Theory424_clean_closure']],
            authorized_campaigns=[424, 425, 426, 427], requested_campaign_count=4,
            campaign_scope_achieved=False, goal_scope_achieved=False, goal_complete=False,
            enclosing_goal_still_active=True, goal_status_snapshot='active', goal_tool_is_authoritative=True,
            goal_continuation=pin(OWNED + 'goal-continuation-v1.json'), aggregate_audit_ready=False,
            next_campaign_opened=True, last_published_campaign=424,
            status='Theory425 open, second campaign in the same active424–427 goal. Complete inherited frontier is authorized; published mathematical atlas and search remain reviewed424 until425 publication.',
            validate='python3 -B campaign-code/theory424/ledger-engineering/research_commitments_segmented_v1.py validate --scope ' + scope['path'])
        assert pointer['active_goal'] == read(OWNED + 'opening-inputs-v1.json')['refs']['prior_goal']
        raw = (json.dumps(pointer, indent=2, sort_keys=True) + '\n').encode()
        staged = ROOT / (OWNED + 'activated-current-pointer-v1.json')
        assert not staged.exists()
        staged.write_bytes(raw)
        temp = ROOT / '.research-frontier-current.theory425.tmp'
        assert not temp.exists()
        temp.write_bytes(raw)
        os.replace(temp, ROOT / 'research-frontier-current.json')
    print(json.dumps(dict(status='OPENED', campaign=425, goal_still_active=True,
                         pointer=pin('research-frontier-current.json'), automatic_promotions=0)))

if __name__ == '__main__':
    main()
