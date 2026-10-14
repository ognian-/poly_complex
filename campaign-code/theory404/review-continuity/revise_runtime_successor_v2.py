"""Narrow append-only correction: current closure checks are successor inputs."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent
def canon(j):return (json.dumps(j,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def write(name,j):
 p=O/name;b=canon(j);assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);return pin(p)
A=json.loads((O/'advisory-packet-v1.json').read_bytes());P=json.loads((O/'successor-test-portfolio-v1.json').read_bytes());t=P['tests'][86];assert t['ordinal']==87
historical=t['missing_registered_producer']['exact_required_input'];t['historical_prepublication_missing_required_input']=historical;t['missing_registered_producer']['exact_required_input']=t['next_exact_test'];t['missing_registered_producer']['producer_status']='pending-matching-and-snapshot-history-research-after-current-campaign-validation';t['completed_current_campaign_validation_is_input']=True
P['previous_revision']=pin(O/'successor-test-portfolio-v1.json');P['schema']='Theory404AdvisorySuccessorPortfolio-v2';port=write('successor-test-portfolio-v2.json',P)
Q=dict(schema='Theory404RuntimeSuccessorDependencyQualification-v1',old_portfolio=pin(O/'successor-test-portfolio-v1.json'),new_portfolio=port,changed_test=87,correction='The current-campaign published-backend and service validation is a closure input. The successor required input now matches its next probe: residual-to-contract matching and explicit snapshot mutation-history semantics. The old prepublication dependency text is retained as history.',mathematical_results_unchanged=True,all89_test_ids_unchanged=True,all2302_binding_questions_unchanged=True,new_whole_binding_closures=0,automatic_promotions=0)
q=write('runtime-successor-dependency-qualification-v1.json',Q)
S=json.loads((O/'successor-preservation-v1.json').read_bytes());S['previous_revision']=pin(O/'successor-preservation-v1.json');S['successor_portfolio']=port;S['runtime_successor_dependency_qualification']=q;S['schema']='Theory404AdvisoryCompletePreservation-v2';preserve=write('successor-preservation-v2.json',S)
A['schema']='Theory404ContinuityFinalAdvisory-v2';A['previous_revision']=pin(O/'advisory-packet-v1.json');A['successor_test_portfolio']=port;A['successor_preservation']=preserve;A['runtime_successor_dependency_qualification']=q;advisory=write('advisory-packet-v2.json',A)
print(json.dumps(dict(status='PASS-ADVISORY',advisory=advisory,qualified_successor=port,source_counts=A['source_counts']),indent=2))
