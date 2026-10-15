#!/usr/bin/env python3
"""Append the narrow actual blind-packet schema qualification; no apply path."""
from hashlib import sha256
from pathlib import Path
import ast
import json

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
OWN = 'campaign-code/theory416/opening-continuity/'
ENG = 'campaign-code/theory416/publication-engineering/'


def read(p):
    return json.loads((ROOT/p).read_bytes())


def pin(p):
    b=(ROOT/p).read_bytes()
    return dict(path=p, bytes=len(b), sha256=sha256(b).hexdigest())


def write(n,d):
    p=OUT/n
    raw=(json.dumps(d,sort_keys=True,separators=(',',':'),ensure_ascii=False)+'\n').encode()
    assert not p.exists() or p.read_bytes()==raw
    p.write_bytes(raw)
    return pin(str(p.relative_to(ROOT)))


for r in read(OWN+'seal-v2.json')['files']:
    assert pin(r['path'])==r
old=read(OWN+'opening-helper-review-v1.json')
for r in old['reviewed_helper_sources']:
    assert pin(r['path'])==r
validation=read(ENG+'adapter-validation-v2.json')
preview=read(ENG+'actual-opening-preview-v2.json')
advisory=read(OWN+'advisory-packet-v2.json')
assert validation['status']=='PASS-ADVISORY' and validation['hostile_controls_passed']==20
assert set(read(ENG+'adapter-validation-v1.json')['hostile_controls']) < set(validation['hostile_controls'])
assert preview['status']=='PREVIEW-ONLY' and preview['automatic_promotions']==0
for k,j in [('tests','tests'),('pending_bindings','pending_pairs'),('contexts','contexts'),
            ('source_consumer_pairs','source_consumer_pairs'),('discovery_consumer_pairs','discovery_consumer_pairs')]:
    assert preview[k]==advisory['counts'][j]
blind_path='campaign-code/theory416/root/blind-adjudication-v1.json'
blind=read(blind_path)
assert blind['root_adjudicated'] is True and blind['source_phase_may_begin'] is True
for k in ('blind_packet','blind_seal'):
    assert pin(blind[k]['path'])==blind[k]
packet=read(blind['blind_packet']['path'])
clients=packet['standing_clients']
assert len(clients)==4 and all(type(row)is dict for row in clients)
assert {row['client_id']for row in clients}=={'classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'}
assert packet['corpus_reads']==0
for n in ['prepare_opening_scope_v2.py','test_opening_adapters_v2.py']:
    ast.parse((ROOT/ENG/n).read_text())
review=write('opening-helper-review-v2.json',dict(
    schema='Theory416IndependentOpeningHelperReview-v2',status='PASS-ADVISORY',
    previous_review=pin(OWN+'opening-helper-review-v1.json'),
    current_opening_helper=pin(ENG+'prepare_opening_scope_v2.py'),
    changed_guard_tests=pin(ENG+'test_opening_adapters_v2.py'),
    current_engineering_validation=pin(ENG+'adapter-validation-v2.json'),
    actual_input_preview=pin(ENG+'actual-opening-preview-v2.json'),
    root_blind_adjudication=pin(blind_path), actual_blind_packet=blind['blind_packet'],
    independent_complete_inventory=pin(OWN+'advisory-packet-v1.json'),
    revision_reason='Actual sealed416blind packet stores structured standing-client records. Thev1fixture used strings and its successful preview did not validate this actual packet shape.',
    reviewed_delta='Thev2helper reads exactly four unique client_id values from structured records, preserving all sealed packet bytes; only the parser guard and explicitv2apply path change. Tests add duplicate-client, missing-client and obsolete-string-shape rejection.',
    prior_review_scope='Thev1helper and17-control review remain immutable historical fixture evidence. Usev2for the actual opening.',
    counts_and_continuity_unchanged=True, actual_input_preview_matches_independent_counts=True,
    actual_blind_fields_inspected=['schema','baseline_commit','standing_clients/client_id','corpus_reads'],
    exact_tests_and_original_predicates_preserved=True, all15_broad_gates_remain_open=True,
    blocking_findings=[], root_adjudicated=False, root_adoption_required=True,
    automatic_promotions=0, substantive_research_effort=0,paper_execution_credit=0,new_mathematical_credit=0,
    actual_opening_performed_by_this_reviewer=False,
    recommendation='Root may use the reviewedv2helper with the actual pinned contract and root-admitted fresh blind packet. This review is administrative and supplies no research or completion credit.'))
advisory.update(schema='Theory416OpeningContinuityAdvisory-v3',previous_advisory=pin(OWN+'advisory-packet-v2.json'),
    independent_opening_helper_review=review)
new=write('advisory-packet-v3.json',advisory)
seal=write('seal-v3.json',dict(schema='Theory416OpeningContinuitySeal-v3',
    previous_seal=pin(OWN+'seal-v2.json'),advisory=new,
    files=[pin(str(p.relative_to(ROOT)))for p in sorted(OUT.iterdir())if p.is_file() and p.name!='seal-v3.json'],
    automatic_promotions=0,root_adjudicated=False,root_adoption_required=True,
    substantive_research_effort=0,paper_execution_credit=0,new_mathematical_credit=0,
    mutation_rule='Sealed bytes are immutable; corrections require a new version.'))
print(json.dumps(dict(status='PASS-ADVISORY',review=review,advisory=new,seal=seal),indent=2))
