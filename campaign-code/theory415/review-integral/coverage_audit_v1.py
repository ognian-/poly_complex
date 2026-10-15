from pathlib import Path
import json,gzip,hashlib,re
D=Path(__file__).parent;P=Path('campaign-code/theory415/integral-history')
def read(p):return json.load(gzip.open(p,'rt') if str(p).endswith('.gz') else open(p))
opening=read('campaign-code/theory415/root/opening/integral-history-portfolio-v1.json')
rows=read(P/'proposed-records-v1.json')['records'];literals=read(P/'literal-facet-handoff-v1.json.gz')['rows']
variants=read(P/'literal-variant-passes-v1.json.gz')['rows'];discovery=read(P/'discovery-consumer-probes-v1.json.gz')['rows'];sources=read(P/'source-consumer-passes-v1.json')['rows']
assert sorted(r['ordinal'] for r in rows)==opening['ordinal_list']
assert sorted(r['current_array_index'] for r in literals)==opening['literal_binding_obligations']['mandatory_literal_binding_indices']
old=read(opening['literal_binding_obligations']['exact_binding_manifest']['path'])['rows'];oldby={r['binding_index']:r for r in old}
for r in literals:
    o=oldby[r['binding_index']]
    for k in ['current_array_index','commitment_id','facet_id','all_context_indices','original_question','original_completion_test','original_parent_question','original_parent_completion_test']:
        assert r[k]==o[k],(r['binding_index'],k)
required={(r['discovery_id'],r['consumer_test_ordinal']) for r in opening['complete_current_discovery_consumers']}
got={(r['discovery_id'],r['consumer_test_ordinal']) for r in discovery}
assert required<=got and len(got)==len(discovery)
pins={}
def walk(z):
    if isinstance(z,dict):
        if 'path' in z and 'sha256' in z and isinstance(z['path'],str):
            key=(z['path'],z['sha256']);pins[key]=z.get('bytes')
        for v in z.values():walk(v)
    elif isinstance(z,list):
        for v in z:walk(v)
for fn in ['advisory-packet-v1.json','proposed-records-v1.json','literal-facet-handoff-v1.json.gz','literal-variant-passes-v1.json.gz','source-consumer-passes-v1.json','discovery-consumer-probes-v1.json.gz','new-question-proposals-v1.json','new-source-followups-v1.json']:
    walk(read(P/fn))
checked={}
for (path,digest),size in pins.items():
    if path not in checked:
        b=Path(path).read_bytes();checked[path]=(hashlib.sha256(b).hexdigest(),len(b))
    actual,n=checked[path];assert actual==digest,(path,actual,digest)
    assert size is None or size==n,(path,size,n)
families={f for r in rows for f in r['family_ids']}
physical_specific=[];caps_specific=[]
for r in literals:
    text=str(r['original_question'])+' '+str(r['original_completion_test'])
    if re.search(r'160|forward.*cap',text,re.I):caps_specific.append(r['binding_index'])
    if re.search(r'indicial|nonzero.?A|stationary.*force',text,re.I):physical_specific.append(r['binding_index'])
# Only text in actual question/completion fields is considered; passing
# mentions in addresses, successor descriptions or watch lists is not closure.
result={'schema':'Theory415IntegralIndependentCoverageAudit-v1','status':'PASS','all33_assigned_records':True,'literal_rows':len(literals),'original_predicates_and_contexts_unchanged':True,'literal_variants':len(variants),'required_discovery_pairs':len(required),'all_discovery_pairs':len(got),'source_consumer_rows':len(sources),'distinct_source_identities':len({(r['source_kind'],str(r['source_id'])) for r in sources}),'nested_pinned_files':len(checked),'nested_pin_tuples':len(pins),'mathematical_families':sorted(families),'source_effort':'40/141 estimated substantive work units; actual implementations limited to bidomain 11, recorder 23, adaptive leaves 6. Reading/peer propagation/signed pending receive zero protected credit. Estimates were not independently clocked.','closure_audit':{'literal_rows_with_cap_only_or_160_wording':caps_specific,'literal_rows_with_specific_stationary_A_indicial_wording':physical_specific,'new_whole_binding_closures_recommended':0,'historical160_caps':'Existing402 result recovered; no new existence credit.','stationary_ansatz':'Closes the scoped nonzero-A stationary quadratic-y branch only, not the broad original physical receiver.'},'automatic_promotions':0}
(D/'coverage-audit-output-v1.json').write_text(json.dumps(result,indent=2)+'\n')
print('PASS independent coverage,',len(checked),'distinct nested pins; no new whole-binding closure')
