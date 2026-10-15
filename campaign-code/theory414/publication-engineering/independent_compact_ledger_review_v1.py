"""Independent projection, exact expansion and boundary tests; no repository mutation."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import importlib.util
import json
import compact_ledger_events_v1 as candidate

ROOT=Path(__file__).resolve().parents[3]
PROPOSAL='campaign-code/theory413/root/ledger-append-proposal-v1.json'

def pin(path, raw=None):
    raw=(ROOT/path).read_bytes() if raw is None else raw
    return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())

def main():
    proposal=json.loads((ROOT/PROPOSAL).read_bytes())
    full=proposal['events']; pref=pin(PROPOSAL)
    prefix=(ROOT/'discovery-frontier/commitments-v1.jsonl').read_bytes()[:proposal['original_prefix']['bytes']]
    rows=[candidate.compact_event(e,i,pref) for i,e in enumerate(full)]
    receipt,suffix=candidate.validate_suffix(prefix,pref,rows,ROOT)
    # Independently reconstruct retained fields and reference semantics without
    # calling the implementation's expander or pointer resolver.
    for i,(event,row) in enumerate(zip(full,rows)):
        if event['event']!='attempt':
            assert row==event
            continue
        expected=deepcopy(event)
        evidence=[]
        for ref in event['evidence']:
            bare={k:ref[k] for k in ('path','bytes','sha256')}
            if bare not in evidence: evidence.append(bare)
        if pref not in evidence: evidence.append(pref)
        expected['evidence']=evidence
        for field in ('next_action','revisit_triggers'):
            ref=row[field]
            assert set(ref)=={'manifest','json_pointer','full_record_preserved'}
            assert ref['manifest']==pref and ref['full_record_preserved'] is True
            assert ref['json_pointer']==f'/events/{i}/{field}'
            assert proposal['events'][i][field]==event[field]
            expected[field]=ref
        assert row['exact_expanded_event']['json_pointer']==f'/events/{i}'
        assert row['exact_expanded_event']['manifest']==pref
        expanded_digest=sha256(json.dumps(event,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode()).hexdigest()
        assert row['exact_expanded_event']['expanded_sha256']==expanded_digest
        assert row['exact_expanded_event']['full_record_preserved'] is True
        expected['exact_expanded_event']=row['exact_expanded_event']
        assert row==expected
    spec=importlib.util.spec_from_file_location('official_unchanged',ROOT/'apoly/research_commitments.py')
    official=importlib.util.module_from_spec(spec);spec.loader.exec_module(official)
    before=[json.loads(line) for line in prefix.splitlines()]
    old=official.project(before+full);new=official.project(before+rows)
    assert old.keys()==new.keys()
    for cid,item in old.items():
        got=deepcopy(new[cid]); got['next_action']=item['next_action']
        by_sequence={event['sequence']:event for event in full}
        got['attempts']=[deepcopy(by_sequence[event['sequence']]) if 'exact_expanded_event' in event else event for event in got['attempts']]
        assert got==item, 'A projected field changed after explicit reference expansion'
    tests=[]
    def rejected(name, fn):
        try: fn()
        except (ValueError,KeyError,TypeError,IndexError,FileNotFoundError):
            tests.append(dict(name=name,result='REJECTED')); return
        raise AssertionError('Unexpected acceptance: '+name)
    def changed_proposal(name, mutate):
        altered=deepcopy(proposal);mutate(altered)
        raw=json.dumps(altered,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
        altered_pin=pin(PROPOSAL,raw)
        # Fully self-consistent newly pinned proposal/representation; avoids
        # testing merely that a compact row differs from the encoder output.
        altered_rows=[candidate.compact_event(e,i,altered_pin) for i,e in enumerate(altered['events'])]
        rejected(name,lambda:candidate.validate_suffix(prefix,altered_pin,altered_rows,ROOT,
            lambda p:raw if p==PROPOSAL else (ROOT/p).read_bytes()))
    changed_proposal('evidence_wrong_byte_metadata',lambda p:p['events'][1]['evidence'][0].update(bytes=0))
    changed_proposal('evidence_json_pointer_malformed_escape',lambda p:p['events'][1]['evidence'][0].update(json_pointer='/rows/~2'))
    changed_proposal('evidence_json_pointer_noncanonical_index',lambda p:p['events'][1]['evidence'][0].update(json_pointer='/rows/00'))
    changed_proposal('proposal_duplicate_parent',lambda p:p['events'][2].update(commitment_id=p['events'][1]['commitment_id']))
    changed_proposal('proposal_claims_broad_completion',lambda p:p['events'][1].update(full_parent_closed=True))
    changed_proposal('proposal_claims_promotion',lambda p:p['events'][1].update(automatic_promotions=1))
    changed_proposal('proposal_boolean_promotion_counter',lambda p:p['events'][1].update(automatic_promotions=False))
    changed_proposal('proposal_advisory_authority',lambda p:p['events'][1].update(adjudicated_by='subagent'))
    changed_proposal('proposal_invents_extra_change',lambda p:p['events'][1].update(event='change'))
    changed_proposal('proposal_missing_parent_identifier',lambda p:p['events'][1].update(commitment_id=''))
    rejected('strict_duplicate_json',lambda:candidate.decode(b'{"events":[],"events":[]}'))
    rejected('strict_nonfinite_json',lambda:candidate.decode(b'{"value":NaN}'))
    ref=deepcopy(rows[1]);ref['exact_expanded_event']['full_record_preserved']=1
    rejected('nonboolean_preservation_flag',lambda:candidate.expand_event(ref,ROOT))
    ref=deepcopy(rows[1]);ref['exact_expanded_event']['json_pointer']='/events/01'
    rejected('noncanonical_expansion_index',lambda:candidate.expand_event(ref,ROOT))
    # Exercise strict < at the exact actual serialized size, not a projection.
    old_cap=candidate.CAP
    candidate.CAP=len(prefix)+len(suffix)
    try:rejected('strict_actual_cap_equality',lambda:candidate.validate_suffix(prefix,pref,rows,ROOT))
    finally:candidate.CAP=old_cap
    # Publication plans supply staged bytes. Re-encode the full proposal as
    # Unicode JSON under a new literal path absent from disk and validate it.
    staged_path='campaign-code/theory414/publication-engineering/absent-staged-fixture.json'
    assert not(ROOT/staged_path).exists()
    raw=json.dumps(proposal,ensure_ascii=False,sort_keys=True,indent=2).encode()
    staged_pin=pin(staged_path,raw)
    staged_rows=[candidate.compact_event(e,i,staged_pin) for i,e in enumerate(full)]
    staged,_=candidate.validate_suffix(prefix,staged_pin,staged_rows,ROOT,
        lambda p:raw if p==staged_path else (ROOT/p).read_bytes())
    assert staged['full_expansion_equal']
    return dict(schema='Theory414IndependentCompactLedgerReview-v1',status='PASS-ADVISORY',
        implementation=pin('campaign-code/theory414/publication-engineering/compact_ledger_events_v1.py'),
        independent_review_implementation=pin('campaign-code/theory414/publication-engineering/independent_compact_ledger_review_v1.py'),
        original_checker=pin('apoly/research_commitments.py'), historical_proposal=pref,
        independent_full_field_reconstruction=True,
        all_official_projection_fields_equal_after_explicit_next_action_and_attempt_history_resolution=True,
        staged_bytes_without_disk_output_supported=True, exact_historical_suffix=receipt,
        hostile_checks=tests,root_adjudicated=False,automatic_promotions=0,
        actual_Theory414_append_validated=False, mathematical_execution_credit=0,source_execution_credit=0,
        limits=['Root must admit the encoder and exact current full proposal.',
          'Full coverage, literal closure and source/discovery conservation remain separate checks.',
          'Ordinary official evidence predicates remain path/SHA; additional bytes and row-parent guards are this adapter.',
          'Shared-lock installation guards the old ledger; no adversarial atomic whole-tree claim.'])

if __name__=='__main__':
    print(json.dumps(main(),indent=2,sort_keys=True))
