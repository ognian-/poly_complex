"""Validate current scope with the unchanged official scope checker.

The full official v1 validation already checked every historical evidence pin.
Reuse that result only after proving that v2 changes operational routing and
qualified counts, with exactly identical mathematical coverage and ledger.
"""
import hashlib
import importlib.util
import json
from pathlib import Path

R = Path(__file__).resolve().parents[3]


def pin(path):
    raw = (R / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


def read(path):
    return json.loads((R / path).read_text())


def main():
    implementation = pin('apoly/research_commitments.py')
    historical_path = 'planning/after-theory387/scope-v1.json'
    current_path = 'planning/after-theory387/scope-v2.json'
    check_path = 'campaign-code/theory387/root/official-successor-check-v1.json'
    qualification_path = 'campaign-code/theory387/root/current-scope-deployment-qualification-v1.json'
    old, current = read(historical_path), read(current_path)
    qualification = read(qualification_path)
    prior = read(check_path)
    assert prior['status'] == 'PASS' and prior['automatic_promotions'] == 0
    assert qualification['historical_scope'] == pin(historical_path)
    assert qualification['current_scope'] == pin(current_path)
    allowed = {
        'scope_id', 'complete_scope_rule', 'current_manual',
        'current_search_configuration', 'current_search_deployment_repair',
        'historical_inherited_complete_scope_rule',
        'historical_theory387_v1_current_manual',
        'historical_theory387_v1_current_search_configuration',
        'previous_publication_scope',
    }
    changed = {k for k in old.keys() | current.keys() if old.get(k) != current.get(k)}
    assert changed == allowed
    assert current['previous_publication_scope'] == pin(historical_path)
    assert current['historical_inherited_complete_scope_rule'] == old['complete_scope_rule']
    for key in ('current_manual', 'current_search_configuration'):
        assert current['historical_theory387_v1_' + key] == old[key]
        assert current[key] == pin(current[key]['path'])
    repair = current['current_search_deployment_repair']
    assert repair == pin(repair['path'])
    spec = importlib.util.spec_from_file_location('official_commitments', R / implementation['path'])
    checker = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(checker)
    raw = (R / checker.EVENTS).read_bytes()
    events = [json.loads(line) for line in raw.splitlines() if line.strip()]
    opening = checker.validate_scope(events, current, raw)
    previous = checker.validate_scope(events, old, raw)
    assert opening == previous
    pending = sum(item['status'] != 'closed' for item in opening.values())
    assert pending == prior['pending'] and len(opening) == prior['commitments']
    assert pin(implementation['path']) == implementation
    result = dict(
        schema='Theory387QualifiedCurrentOfficialSuccessorValidation-v1',
        status='PASS', automatic_promotions=0, campaign_executed=False,
        all_pending_in_scope=True, commitments=len(opening), pending=pending,
        mode='Actual unchanged validate_scope on v2 and v1; full historical evidence validation reused from the completed official v1 command after exact mathematical equality check.',
        historical_scope=pin(historical_path), current_scope=pin(current_path),
        full_official_historical_check=pin(check_path),
        ledger=pin(checker.EVENTS), implementation=implementation,
        routing_qualification=pin(qualification_path),
        changed_fields=sorted(changed), mathematical_fields_exactly_equal=True,
        full_official_v2_command_replayed=False,
    )
    destination = R / 'campaign-code/theory387/root/official-successor-check-v2.json'
    content = json.dumps(result, indent=2, sort_keys=True) + '\n'
    assert not destination.exists() or destination.read_text() == content
    destination.write_text(content)
    print(json.dumps(dict(status='PASS', pending=pending, commitments=len(opening))))


if __name__ == '__main__':
    main()
