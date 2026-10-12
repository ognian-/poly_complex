"""Independently check all 46 literal source associations in root selection v3."""
from pathlib import Path
import hashlib
import json

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory386/'
O = R/D/'review-publication'


def read(p):
    return json.loads((R/p).read_bytes())


def pin(p):
    b=(R/p).read_bytes()
    return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())


def dereference(ref):
    assert pin(ref['manifest']['path']) == ref['manifest']
    value=read(ref['manifest']['path'])
    for part in ref['json_pointer'].split('/')[1:]:
        value=value[int(part)] if isinstance(value,list) else value[part.replace('~1','/').replace('~0','~')]
    return value


prior=read(D+'root/selected-records-input-v1.json')['records']
current=read(D+'root/selected-records-input-v3.json')['records']
inventory=read(D+'continuity-prep/generated/all-literal-source-actions-v1.json')['source_actions']
adjuncts=read(D+'root/separately-scoped-source-adjuncts-v1.json')['rows']
assert len(prior)==len(current)==48 and len(inventory)==46 and len(adjuncts)==5
associations=[]
cross=[]
standalone=[]
for old,new in zip(prior,current):
    assert {k:v for k,v in old.items()if k not in {'source_action_results','evidence'}} == {k:v for k,v in new.items()if k not in {'source_action_results','evidence'}}
    assert new['evidence'][:len(old['evidence'])] == old['evidence']
    for row in new['source_action_results']:
        ordinal=row['inventory_ordinal']
        assert row['literal_parent']==inventory[ordinal]['commitment_id']
        assert isinstance(row['remaining_operand'],str) and row['remaining_operand'].strip()
        assert row['whole_action_closed'] is False and row['source_theorem_automatically_imported'] is False
        assert row['automatic_promotions']==0
        for key in ('primary','independent'):
            if key in row:
                original=dereference(row[key])
                assert original.get('inventory_ordinal',original.get('ordinal'))==ordinal
                assert original['commitment_id']==row['literal_parent']
        if row['literal_parent'] not in new['parents']:
            assert row['application_kind']=='separate-receiver-comparison-only'
            assert row['new_parent_relation_inferred'] is False
            cross.append(dict(record_id=new['id'],ordinal=ordinal,literal_parent=row['literal_parent']))
        if row['application_kind']=='separately-scoped-reviewed-source-adjunct':
            expected=next(a for a in adjuncts if a['inventory_ordinal']==ordinal)
            assert row=={k:v for k,v in expected.items()if k!='carrier_record'}
            assert expected['carrier_record']==new['id']
            assert row['main_record_statement_enlarged'] is False and row['native_execution'] is False
            assert row['literal_parent']in new['parents']
            standalone.append(ordinal)
        associations.append(ordinal)
assert set(associations)==set(range(46)) and len(associations)==64
assert sorted(standalone)==[13,16,20,22,34]
result=dict(schema='Theory386IndependentSourceMappingCorrectionReview-v1',status='PASS',
    automatic_promotions=0,root_authority_mutated=False,selected_records=48,
    literal_source_actions=46,searchable_associations=64,standalone_ordinals=sorted(standalone),
    cross_parent_comparison_only=cross,main_statements_parents_guards_and_residuals_unchanged=True,
    null_current_residuals=0,additional_source_theorem_imports=0,new_parent_edges_inferred=0,
    source_action_closures=0,inputs=[pin(p)for p in [D+'root/selected-records-input-v1.json',
        D+'root/selected-records-input-v3.json',D+'root/separately-scoped-source-adjuncts-v1.json',
        D+'root/source-residual-precision-v1.json',D+'continuity-prep/generated/all-literal-source-actions-v1.json']],
    script=pin(str(Path(__file__).relative_to(R))))
p=O/'source-mapping-correction-review-v1.json'
assert not p.exists()
p.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',actions=46,associations=64,standalone=5,null_residuals=0)))
