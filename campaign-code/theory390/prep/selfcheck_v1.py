"""Bounded hostile checks of compact scope semantics; no authority mutation."""
from copy import deepcopy
import json
from opening_helper_v1 import read, resolve_questions, save, validate_scope, closure_check, ROOT

scope=read('campaign-code/theory390/prep/compact-execution-scope-preview-v1.json')
raw=(ROOT/'discovery-frontier/commitments-v1.jsonl').read_bytes()
events=[json.loads(line) for line in raw.splitlines()]
checks=[]
def rejected(name, mutate, checker):
    changed=deepcopy(scope);mutate(changed)
    try:checker(changed)
    except (ValueError,KeyError,IndexError):checks.append(dict(name=name,rejected=True))
    else:raise AssertionError('Accepted hostile: '+name)

rejected('missing parent',lambda x:x['carried_commitment_ids'].pop(),lambda x:validate_scope(events,x,raw))
rejected('missing mandatory parent pass',lambda x:x['must_attempt_commitment_ids'].pop(),lambda x:validate_scope(events,x,raw))
rejected('changed ledger prefix',lambda x:x['opening_prefix'].update(sha256='0'*64),lambda x:validate_scope(events,x,raw))
rejected('automatic promotion',lambda x:x.update(automatic_promotions=1),lambda x:validate_scope(events,x,raw))
rejected('smaller parent completion predicate',lambda x:x['questions'][0].update(completion_test='One bounded example.'),resolve_questions)
rejected('different literal question',lambda x:x['questions'][0].update(question='A smaller question.'),resolve_questions)
rejected('lost historical parent',lambda x:x['questions'].pop(),resolve_questions)
rejected('changed inherited question digest',lambda x:x['questions'][0].update(full_question_canonical_sha256='0'*64),resolve_questions)
rejected('early campaign closure',lambda x:None,lambda x:closure_check(events,x))
report=save('hostile-selfcheck-v1.json',dict(schema='Theory390CompactScopeHostileCheck-v1',status='PASS',checks=checks,no_mathematical_execution=True,no_authoritative_mutation=True,automatic_promotions=0))
print(json.dumps(report,indent=2))
