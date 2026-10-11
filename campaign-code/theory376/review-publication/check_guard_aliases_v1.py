"""Resolve the complete 64-entry inherited guard-alias namespace explicitly."""
import json
from audit_support_v1 import *

source=PREFIX+'geometry/1432-paired-resolved-history-contexts-v1.json.gz'
aliases=read(source)['resolved_guard_aliases']
assert len(aliases)==64
checks=[]
for i,a in enumerate(aliases):
    actual=address(a['ref'])
    assert actual==a['resolved'], ('guard-alias-payload',i,a['path'])
    checks.append(dict(index=i,occurrence_path=a['path'],reference=a['ref'],
                       preserved_full_literal_value=True,authority='Guard/operand address only'))
receipt=save('inherited-guard-alias-checks-v1.json',dict(
    schema='Theory376IndependentInheritedGuardAliasAudit-v1',status='PASS',
    full_alias_inventory=pin(source),aliases_checked=64,checks=checks,
    original_namespaces_used=True,null_projection_erases_guard=False,
    automatic_promotions=0,root_adjudicated=False,mathematical_authority_inferred=False))
print(json.dumps(dict(status='PASS',receipt=receipt,aliases=64)))
