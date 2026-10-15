from pathlib import Path
O=Path(__file__).parent
s=Path('campaign-code/theory416/review-continuity/assemble_v1.py').read_text()
s=s.replace('Theory416','Theory417').replace('inherited_groups=813','inherited_groups=859').replace('inherited_pairs=4330','inherited_pairs=4604')
s=s.replace('==847','==950').replace('=847','=950').replace('-847','-950').replace('==4330','==4604').replace('=4330','=4604').replace('=813','=859').replace('=105','=112').replace('-105','-112').replace('and105','and112')
s=s.replace("ap.add_argument('--validate-inputs'", "ap.add_argument('--review',action='append',default=[]);ap.add_argument('--closure-review',required=True);ap.add_argument('--binding-admission');ap.add_argument('--validate-inputs'")
a=s.index('reviews=[pin(D+p)');b=s.index("if a.validate_inputs:",a)
s=s[:a]+'''reviews=[pin(D+p)for p in ['review-geometry/advisory-v2.json','review-integral/advisory-v1.json','review-marking/advisory-packet-v1.json']]
for q in sel.get('fresh_reviews',[])+a.review:
 if pin(q)not in reviews:reviews.append(pin(q))
cr=read(a.closure_review);assert cr['selected_records']==cp and cr['independent_of_primary']
admission=read(a.binding_admission)if a.binding_admission else None
closedrows=admission['completed_bindings']if admission else []
closed={pair(r):r for r in closedrows};assert len(closed)==len(closedrows) and set(closed)<=op
assert cr['accepted_bindings']==closedrows
if admission:
 assert admission['root_adjudicated'] and admission['selected_records']==cp and admission['independent_review']==pin(a.closure_review)
 assert admission['opening_operative_view']==S['operative_binding_view'] and not admission['full_parent_closed']
closurecount=len(closed);pending=op-set(closed);pendingfacets=len({f for _,f in pending});completedcontexts=sum(len(ctxby[k])for k in closed)
''' +s[b:]
s=s.replace("witt_finite_closure_qualification=pin(P+'witt-current-qualification-v1.json'),", "current_family_quotient=pin(P+'family-quotient-v1.json'),")
s=s.replace("semantic_review=sem,public_completion_candidate_requires_actual_evidence=True", "semantic_review=sem,public_completion_candidate_requires_actual_evidence=True")
s=s.replace("decision='PENDING-ORIGINAL-INTERFACE',full_literal_completion_supported=False", "decision='ADMITTED-EXACT-LITERAL-COMPLETE'if k in closed else'PENDING-ORIGINAL-INTERFACE',full_literal_completion_supported=k in closed")
needle=" r={f:deepcopy(b[f])for f in ['binding_index'"
s=s.replace(needle," if k in closed:continue\n"+needle)
s=s.replace('len(bindings)==len(op)==2275','len(bindings)==len(pending)')
s=s.replace('new_whole_binding_closures=0','new_whole_binding_closures=closurecount').replace('new_exact_local_discharges=0','new_exact_local_discharges=closurecount')
s=s.replace('facets=len({r[\'facet_id\']for r in bindings})','facets=pendingfacets')
s=s.replace('excluded_inherited_completed_routed_rows=24','excluded_inherited_completed_routed_rows=0,new_admitted_completed_rows=closurecount')
s=s.replace('completed_input_count=155','completed_input_count=155+closurecount')
s=s.replace('pending_bindings=2275','pending_bindings=len(pending)').replace('bindings=2275','bindings=len(pending)').replace('facets=558','facets=pendingfacets')
s=s.replace('discoveries=859','discoveries=859')
s=s.replace(" ns=r.get('consumer_test_ordinals',r.get('tests'));", " ns=r.get('consumer_test_ordinals',r.get('tests',r.get('declared_primary_consumer_test_ordinals')));")
s=s.replace("assert len(completed)==155", "assert len(completed)==155;completed+=deepcopy(closedrows)")
s=s.replace('current_campaign=416','current_campaign=417').replace('new_exact_local_discharges=[]','new_exact_local_discharges=deepcopy(closedrows)').replace('current_precise_facet_discharges=[]','current_precise_facet_discharges=deepcopy(closedrows)')
s=s.replace('binding_completion_admission=None','binding_completion_admission=pin(a.binding_admission)if admission else None')
s=s.replace("id='t417-'+c['id'].removeprefix('t416-')", "id='t418-'+c['id'].removeprefix('t417-')")
s=s.replace('successor_campaign=417','successor_campaign=418')
s=s.replace('active_contexts=5070','active_contexts=5070-completedcontexts').replace('completed_contexts=283','completed_contexts=283+completedcontexts')
s=s.replace('completed_inputs=155','completed_inputs=155+closurecount').replace('inherited_completed_inputs=155+closurecount','inherited_completed_inputs=155').replace('opening_completed_inputs=155+closurecount','opening_completed_inputs=155')
s=s.replace("new_completed_bindings=0", "new_completed_bindings=closurecount")
s=s.replace("new_supplemental_sources=len(ss)-112", "new_supplemental_sources=len(ss)-112")
s=s.replace('total_peer_only_joins=91',"total_peer_only_joins=len(read(join)['rows'])")
a=s.index("local=out('local-binding-review'");b=s.index('\nroles=',a)
s=s[:a]+"local=pin(a.closure_review)\n"+s[b:]
s=s.replace("witt_finite_closure_qualification=pin(P+'witt-current-qualification-v1.json')", "family_quotient=pin(P+'family-quotient-v1.json')")
s=s.replace('public_service_completion_candidate_remains_evidence_gated=True', 'public_service_completion_candidate_remains_evidence_gated=not bool(closed)')
s=s.replace("blind_orthogonal_dispositions=pin(P+'blind-orthogonal-dispositions-v1.json')", "blind_orthogonal_dispositions=pin(P+'blind-orthogonal-dispositions-v1.json')")
# Preserve questions for exact completed variants while removing them from pending views.
s=s.replace("exact_original_predicate_unchanged=True,independent_whole_binding_review=wp", "exact_original_predicate_unchanged=True,independent_whole_binding_review=wp,current_exact_local_completion=all(pair(b)in closed for b in B if b['facet_id']==v['facet_id'])and any(b['facet_id']==v['facet_id']for b in B)")
# Broad parents all remain; literal completion may remove their only t403 row but not a parent.
s=s.replace("new_whole_binding_closures=closurecount,binding_completion_admission=", "new_whole_binding_closures=closurecount,binding_completion_admission=")
s=s.replace("witt_finite_closure_qualification", "current_family_quotient")
(O/'assemble_v1.py').write_text(s)
