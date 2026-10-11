"""Join individually authored facet and parent tests to all716 literal bindings.

This is a lossless evidence crosswalk, never a claim that counting closes scope.
"""
from pathlib import Path
import datetime,gzip,hashlib,json,runpy
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
def read(p):
 b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):
 p=OUT/n;assert not p.exists();b=(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'))+'\n').encode();p.write_bytes(gzip.compress(b,mtime=0)if p.suffix=='.gz'else b);return pin(p)
A=read(OUT/'literal-input-payload-v1.json');names=(OUT/'facet-name-index-v1.txt').read_text().splitlines();manual={int(l.split('\t',1)[0]):l.split('\t',1)[1]for l in (OUT/'authored-facet-passes-v1.tsv').read_text().splitlines()[1:]};assert len(names)==len(manual)==245 and set(manual)==set(range(1,246));facet={f:manual[i]for i,f in enumerate(names,1)}
parents=read(OUT/'authored-parent-passes-v1.json');assert set(parents)=={q['commitment_id']for q in A['questions']}
actions=read(OUT/'authored-literal-source-action-passes-v1.json');literal_actions=read(OUT/'all22-resolved-original-source-primary-spans-v1.json.gz');assert set(actions)=={str(a['inventory_ordinal'])for a in literal_actions}
sourceproposals={p['request_id']:p for p in read(OUT/'complete-source-proposals-v1.json.gz')['proposals']};sourcepool=read(OUT/'physical-source-pool-v1.json.gz')['rows'];primary={}
for r in read(OUT/'actual-selected-primary-spans-v1.json.gz')['rows']:primary[r['request_id'],r['physical_ordinal']]=r
api=runpy.run_path(str(ROOT/'campaign-code/theory375/continuity-prep/read_inventory_v1.py'));adapter=api['Adapter']();documents=adapter.documents
docpins={k:dict(v)for k,v in documents.items()}
metadata_receipt=read(ROOT/'campaign-code/theory375/root/metadata/receipt.json');assert metadata_receipt['completed']==579
rows=[]
for i,b in enumerate(A['incidences']):
 fid=b['facet_id'];cid=b['commitment_id'];rid='binding.'+str(i);pp=sourceproposals[rid];roles=[]
 for ordinal in pp['selected_primary_read_ordinals']:
  s=sourcepool[ordinal]['source'];r=primary[rid,ordinal];textspans=[z for z in r['primary_read_spans']if z['anchor']['path'].endswith('.tex')and z.get('digest_agrees')]
  roles.append(dict(physical_ordinal=ordinal,mechanism_id=s['mechanism_id'],source_question_hypothesis=s.get('source_claim'),literal_source_inputs=s.get('inputs'),literal_source_operation=s.get('operation'),literal_source_outputs=s.get('outputs'),literal_source_guards=s.get('guards'),source_falsifier=s.get('cheap_test'),literal_source_provenance=sourcepool[ordinal]['file'],actual_text_primary_read_refs=[dict(actual_pin=z['actual_pin'],anchor=z['anchor'],span_sha256=z['span_sha256'])for z in textspans],primary_read_scope='Bounded selected spans; source universal theorem not imported',receiver_specific_guard_probe=facet[fid],parent_specific_original_receiver_test=parents[cid],hypothesis_status='guarded prospective source-to-receiver question; literal original operands not inferred',unread_other_occurrences_remain_debt=True))
 contexts=[dict(**r,document_pin=docpins[r['document']])for r in b['all_context_refs']]
 # Chain hops already contain their own pins; do not rebind repeated document names.
 for hop in b['original_operative_reconstruction_chain']:assert 'document_pin'in hop
 mfacet=ROOT/'campaign-code/theory375/root/metadata/queries/facet'/f'{fid}.json.gz';mparent=ROOT/'campaign-code/theory375/root/metadata/queries/parent'/f'{cid}.json.gz';assert mfacet.is_file()and mparent.is_file()
 rows.append(dict(binding_ordinal=i,request_id=rid,**b,all_context_occurrences_with_individual_document_pins=contexts,authored_new375_facet_test=facet[fid],authored_new375_original_parent_test=parents[cid],prospective_exact_source_roles=roles,complete_source_proposal_ref=dict(manifest=pin(OUT/'complete-source-proposals-v1.json.gz'),json_pointer='/proposals/'+str(i)),current_metadata_facet_full_pool=pin(mfacet),current_metadata_parent_full_pool=pin(mparent),mathematical_disposition='scoped proved input/guarded candidate/bounded obstruction/explained unchanged receiver as specified in authored test; root decides',original_completion_test_closed=False,automatic_promotions=0,native_ports=0))
facetrows=[dict(facet_id=f,authored_new375_receiver_test=facet[f],binding_parent_ids=sorted({b['commitment_id']for b in A['incidences']if b['facet_id']==f}),original_question_closed=False)for f in names]
parentrows=[dict(**q,authored_new375_original_receiver_test=parents[q['commitment_id']],original_parent_closed=False)for q in A['questions']]
actionrows=[{**a,'authored_new375_literal_role_test':actions[str(a['inventory_ordinal'])],'original_action_closed':False,'actual_native_execution':False}for a in literal_actions]
pins=dict(bindings=save('all716-literal-binding-investigations-v1.json.gz',dict(schema='Theory375IntegralHistoryLiteralBindingPasses-v1',rows=rows,authored_tests_are_not_generic_category_routing=True,automatic_promotions=0)),facets=save('all245-authored-facet-investigations-v1.json',facetrows),parents=save('all30-original-parent-investigations-v1.json',parentrows),actions=save('all22-literal-action-investigations-v1.json.gz',actionrows))
adapter.verify()
save('literal-coverage-receipt-v1.json',dict(schema='Theory375IntegralHistoryAdvisoryLiteralCoverage-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='PASS-LOSSLESS-ADVISORY-CROSSWALK',counts=dict(parents=30,facets=245,operative_bindings=716,context_occurrences=sum(len(b['all_context_refs'])for b in A['incidences']),literal_source_actions=22),artifacts=pins,full_original_guard_payloads_retained=True,each_reconstruction_hop_has_its_own_document_pin=True,current_metadata_complete_receipt=pin(ROOT/'campaign-code/theory375/root/metadata/receipt.json'),root_review_required=True,coverage_counts_are_not_mathematical_completion=True,broader_parents_closed=0,automatic_promotions=0,native_ports=0))
print(json.dumps(dict(status='PASS',bindings=716,facets=245,parents=30,actions=22,context_occurrences=sum(len(b['all_context_refs'])for b in A['incidences']),artifacts=pins)))
