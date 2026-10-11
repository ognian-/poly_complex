"""Check the explicit reference-family overlay without changing frozen rows."""
from audit_support_v1 import *
import json

path=PREFIX+'trajectory/reference-family-correction-v1.json'
correction=read(path);walk_pins(correction)
old=read(correction['parent']['path']);rows=old['rows']
byid={r['record_id']:r for r in rows}
assert len(byid)==len(rows) and set(correction['correction'])<=set(byid)
corrected={ident:correction['correction'].get(ident,row['mathematical_family']) for ident,row in byid.items()}
assert len(set(corrected.values()))==correction['corrected_reference_family_count']==14
assert all(byid[ident]['mathematical_family']!=family for ident,family in correction['correction'].items())
assert all(row['evaluation_only'] is True and row['independent_training_episode'] is False for row in rows)
assert correction['training_ESS']==0 and correction['prototype_family_ESS']==1
closing=read(PREFIX+'trajectory/manifest-v2.json');walk_pins(closing)
assert closing['reference_family_correction']==pin(path)
assert closing['parent']==pin(PREFIX+'trajectory/manifest-v1.json')
assert closing['canonical_actual_event_export']==pin(PREFIX+'trajectory/actual-trajectory-export-manifest-v1.json')
assert closing['corrected_reference_families']==14 and closing['ESS']==0 and closing['prototype_ESS']==1
assert closing['readiness_gate'] is False and closing['training'] is False
receipt=save('reference-family-correction-receipt-v1.json',dict(schema='Theory377IndependentReferenceFamilyCorrectionAudit-v1',
    status='PASS',correction=pin(path),closing_manifest=pin(PREFIX+'trajectory/manifest-v2.json'),
    corrected_families=len(set(corrected.values())),corrected_rows=len(correction['correction']),
    frozen_reference_rows=len(rows),old_frozen_rows_preserved=True,training_ESS=0,prototype_family_ESS=1,
    root_adjudicated=False,automatic_promotions=0,checker_replays=0))
print(json.dumps(dict(status='PASS',receipt=receipt)))
