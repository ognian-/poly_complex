"""Create separately reviewable new revisions; never overwrite frozen helpers."""
from pathlib import Path
import json
R=Path(__file__).resolve().parents[4]
D=Path(__file__).resolve().parent
PREP=R/'campaign-code/theory415/publication-prep'
ENG=R/'campaign-code/theory415/publication-engineering'
MAP={
 ('prep','publication_evidence_v1.py'):'publication_evidence_v2.py',
 ('prep','publish_scoped_math_v2.py'):'publish_scoped_math_v3.py',
 ('prep','preflight_v2.py'):'preflight_v3.py',
 ('prep','run_publication_v4.py'):'run_publication_v5.py',
 ('prep','assemble_records_v2.py'):'assemble_records_v3.py',
 ('prep','finalize_continuity_v2.py'):'finalize_continuity_v3.py',
 ('eng','assemble_authorized_inputs_v4.py'):'assemble_authorized_inputs_v5.py',
 ('eng','finish_campaign_v5.py'):'finish_campaign_v6.py',
 ('eng','publication_live_dependencies_v1.py'):'publication_live_dependencies_v2.py',
}
REPLACE={'publication_evidence_v1':'publication_evidence_v2','native_admission_v1':'native_admission_v2','preflight_v2':'preflight_v3','publish_scoped_math_v2.py':'publish_scoped_math_v3.py','assemble_records_v2.py':'assemble_records_v3.py','finalize_continuity_v2.py':'finalize_continuity_v3.py','campaign_context_v1':'campaign_context_v2','publication_live_dependencies_v1':'publication_live_dependencies_v2'}
def swap(s,old,new):
 assert s.count(old)==1,(old,s.count(old));return s.replace(old,new)
for (kind,old),new in MAP.items():
 src=(PREP if kind=='prep'else ENG)/old;s=src.read_text()
 for a,b in REPLACE.items():s=s.replace(a,b)
 if new=='publication_evidence_v2.py':
  s=swap(s," need(set(a['roles'])==set(ROLES),'Evidence role set differs')"," need(set(a['roles'])==set(ROLES),'Evidence role set differs')\n need(type(a.get('role_owners'))is dict and set(a['role_owners'])==set(ROLES),'Exact explicit evidence role-owner map required')")
  s=swap(s,"  ref=a['roles'][role];stem=re.sub(r'-v[1-9][0-9]*\\.json(?:\\.gz)?$','',default)","  owner=a['role_owners'][role]\n  need(owner==('root'if role=='root_contracts'else owner) and (owner=='root'if role=='root_contracts'else owner in ('runtime','review-runtime')),'Wrong explicit evidence role owner')\n  if role!='root_contracts':default=default.replace('/review-runtime/','/'+owner+'/')\n  ref=a['roles'][role];stem=re.sub(r'-v[1-9][0-9]*\\.json(?:\\.gz)?$','',default)")
  marker=" need(a['implementation']==pin(D+'publication-prep/publication_evidence_v2.py'),'Evidence bridge implementation changed')"
  s=swap(s,marker,marker+"\n validate_independent_runtime_role_map(a,read,pin)")
  s=swap(s," need(a['implementation']==pin(D+'publication-prep/publication_evidence_v2.py'),'Evidence bridge implementation changed')", " need(a['implementation']==pin(D+'publication-prep/publication_evidence_v2.py'),'Evidence bridge implementation changed')\n declared_native_additions(a,read,pin)")
  begin=s.index(" probes=native['native_execution_probes'];");finish=s.index(' expected=dict(inherited_Source_rules=',begin)
  original=s[begin:finish]
  replacement=" additions=declared_native_additions(adoption,read,pin)\n if additions==(2,1):validate_component_probe_receipts(native,read,pin,adoption)\n else:\n"+''.join(' '+line+'\n'for line in original.rstrip('\n').splitlines())
  s=s[:begin]+replacement+s[finish:]
  start=s.index(' expected=dict(inherited_Source_rules=');end=s.index('\n for k,v in expected.items()',start)
  s=s[:start]+" expected=expected_native_counts(adoption,read,pin,capture)"+s[end:]
  s=swap(s," need(n['new_native_rules']==n['new_native_interfaces']==0,'New native authority')", " additions=declared_native_additions(adoption,read,pin)\n need((n['new_native_rules'],n['new_native_interfaces'])==additions,'Unadmitted trajectory native authority')")
  s+='''\n\ndef declared_native_additions(adoption,read,pin):
 from native_admission_v2 import validate_native
 ref=adoption.get('native_composition_admission')
 if ref is None:return (0,0)
 validate_native(dict(new_native_rules=2,new_native_interfaces=1,native_composition_admission=ref),read,pin)
 return (2,1)
\ndef expected_native_counts(adoption,read,pin,capture):
 additions=declared_native_additions(adoption,read,pin)
 return dict(inherited_Source_rules=capture['native_rules'],inherited_Source_interfaces=capture['native_interfaces'],current_entrypoint_rule_union=capture['current_entrypoint_rule_union']+additions[0],current_entrypoint_interface_union=capture['current_entrypoint_interface_union']+additions[1],new_native_rules=additions[0],new_native_interfaces=additions[1])
'''
 if new=='assemble_authorized_inputs_v5.py':
  s=swap(s," oldref=runtime['previous_revision'];need(oldref['path']==D+'review-runtime/review-v1.json','Unexpected runtime predecessor')"," oldref=runtime['previous_revision'];need(re.fullmatch(re.escape(D)+r'(?:runtime|review-runtime)/review-v1\\.json',oldref['path'])is not None,'Unexpected explicit runtime predecessor')")
  s=swap(s," d=decisions(p);selection(p);review_ref=d['runtime_review']"," d=decisions(p);selection(p);review_ref=d['runtime_review']\n evidence_adoption=load_adoption(p.read,p.pin)\n need(review_ref==evidence_adoption['roles']['runtime'],'Runtime decision differs from independently reviewed role map')\n runtime_owner=evidence_adoption['role_owners']['runtime']")
  s=s.replace("re.escape(D+'review-runtime/review-v')","re.escape(D+runtime_owner+'/review-v')")
  s=s.replace("re.escape(D+'review-runtime/proposed-service-registry-v')","re.escape(D+runtime_owner+'/proposed-service-registry-v')")
  s=swap(s," for key in ('new_native_rules','new_native_interfaces'):\n  need(type(j[key])is int and j[key]==0,'Unreviewed mathematical authority: '+key)"," from native_admission_v2 import validate_native\n native=validate_native(j,p.read,p.pin)\n adoption=load_adoption(p.read,p.pin)\n need(j.get('native_composition_admission')==adoption.get('native_composition_admission'),'Native decisions/evidence admission mismatch')")
  # Scoped mathematical admission deliberately stays0/0; it does not admit component declarations.
  s=s.replace("native_new_constructors=0,separately_callable_checkers", "native_new_constructors=d['new_native_rules'],separately_callable_checkers")
  oldpart="new_checked_services=d['new_checked_services'],new_native_rules=0,new_native_interfaces=0,new_exact_local_discharges="
  newpart="new_checked_services=d['new_checked_services'],new_native_rules=d['new_native_rules'],new_native_interfaces=d['new_native_interfaces'],**({'native_composition_admission':d['native_composition_admission']}if d['new_native_rules']or d['new_native_interfaces']else{}),new_exact_local_discharges="
  s=swap(s,oldpart,newpart)
 if new=='preflight_v3.py':
  s=swap(s,"    D+'root/manual-input-v1.md', D+'review-runtime/review-v1.json',","    D+'root/manual-input-v1.md',")
  s=swap(s,"    runtime=read(D+'review-runtime/review-v1.json')","    runtime=read(load_adoption(read,pin)['roles']['runtime']['path'])")
 if new=='run_publication_v5.py':
  s=swap(s,"    validate_installed_optional_search(io.read('theory415-search-current-v1.json'),optional_search)","    validate_installed_optional_search(io.read('theory415-search-current-v1.json'),optional_search)\n    from native_admission_v2 import validate_native, installed_configuration_counts\n    contract=io.read('campaign-code/theory415/root/publication-contract-v1.json')\n    installed_configuration_counts(io.read('theory415-search-current-v1.json'),contract,validate_native(contract),capture,io.read,io.pin)")
 if new=='publish_scoped_math_v3.py':
  s=swap(s,"Inherited current entrypoint union remains {capture['current_entrypoint_rule_union']}/{capture['current_entrypoint_interface_union']}; this campaign adds no native composition.","Separately admitted component additions are {len(native_rules)}/{len(native_interfaces)}, giving current entrypoint union {capture['current_entrypoint_rule_union']+len(native_rules)}/{capture['current_entrypoint_interface_union']+len(native_interfaces)}; written rows remain nonnative.")
  s=swap(s,"assert policy_route['entrypoint']=='apoly/policy_bound_search_393.py'","assert policy_route['entrypoint'] in ('apoly/policy_bound_search_393.py','apoly/policy_bound_search_415.py')")
 if new=='finish_campaign_v6.py':
  s=s.replace("'campaign-code/theory415/review-runtime/native-api-review-v1.json',SUCCESSOR","ADOPTION,SUCCESSOR")
  s=swap(s," if(R/MAP).exists():paths += [r['path']for r in read(MAP)['inputs'].values()]"," if(R/ADOPTION).exists():paths += [r['path']for r in read(ADOPTION)['roles'].values()]\n if(R/MAP).exists():paths += [r['path']for r in read(MAP)['inputs'].values()]")
  s=s.replace('native_bridge,trajectory_v2_check','native_bridge,trajectory_v2_check,expected_native_counts')
  start=s.index(' expected=dict(new_native_rules=0,new_native_interfaces=0,');end=s.index('\n out=dict(runtime)',start)
  s=s[:start]+" expected=expected_native_counts(evidence_adoption,read,pin,capture)"+s[end:]
  start=s.index(" need(native is None,'This adapter has no new native admission')");end=s.index('\n return dict(scoped_records=',start)
  s=s[:start]+''' from native_admission_v2 import installed_configuration_counts
 aggregate=installed_configuration_counts(config,contract,native,capture,read,pin)
 for key in ('new_native_rules','new_native_interfaces'):
  need(contract[key]==publication[key]==runtime[key],'Native addition count differs: '+key)
 source=(capture['native_rules'],capture['native_interfaces'])
 need((runtime['inherited_Source_rules'],runtime['inherited_Source_interfaces'])==source,'Runtime Source counts differ')
 union=(aggregate['current_entrypoint_rule_union'],aggregate['current_entrypoint_interface_union'])
 need((runtime['current_entrypoint_rule_union'],runtime['current_entrypoint_interface_union'])==union,'Current entrypoint union differs')'''+s[end:]
  s=swap(s," native=validate_native(contract);need(native is None,'This closure supports zero new native additions')"," native=validate_native(contract)")
  s=swap(s," for left,right in [('local_supporting_engine_rules','local_Euler_supporting_engine_rules'),('local_supporting_engine_interfaces','local_Euler_supporting_engine_interfaces')]:"," local_component='RecorderPrincipal' if expected['new_native_rules'] else 'Euler'\n for left,right in [('local_supporting_engine_rules','local_'+local_component+'_supporting_engine_rules'),('local_supporting_engine_interfaces','local_'+local_component+'_supporting_engine_interfaces')]:")
  s=swap(s,"need(public.get('native_entrypoint')==cfg['entrypoint']and public.get('current_entrypoint_rule_union')==capture['current_entrypoint_rule_union']and public.get('current_entrypoint_interface_union')==capture['current_entrypoint_interface_union'],'Postactivation public native route observations missing')", "need(public.get('native_entrypoint')==cfg['entrypoint']and public.get('current_entrypoint_rule_union')==runtime_count_view['current_entrypoint_rule_union']and public.get('current_entrypoint_interface_union')==runtime_count_view['current_entrypoint_interface_union'],'Postactivation public native route observations missing')")
 if new=='publication_live_dependencies_v2.py':
  start=s.index("    native = config.get('native_composition_extension')");end=s.index('    unique = {}',start)
  s=s[:start]+'''    native_admission=[]
    from native_admission_v2 import native_counts_from_config
    native_counts_from_config(config,plan.read,plan.pin)
    for key in ('native_composition_extension','native_recorder_principal_extension'):
        native=config.get(key)
        if native is None:continue
        ref=native['admission'];plan.check(ref);admitted=plan.read(ref['path'])
        native_admission.append(ref)
        dependencies,evidence=admitted['dependencies'],admitted['evidence']
        if type(dependencies)is not list or type(evidence)is not list or not evidence:
            raise ValueError('Active native component dependency/review pins required')
        if len({ref['path']for ref in dependencies})!=len(dependencies):
            raise ValueError('Duplicate active native component dependencies')
        refs=refs+dependencies+evidence
'''+s[end:]
 if new=='publication_evidence_v2.py':s+=(D/'component_probe_guard_v1.inc').read_text()
 (D/('proposed-publication-prep'if kind=='prep'else'proposed-publication-engineering')/new).write_text(s)
print(json.dumps({'proposals':len(MAP),'root_or_current_helpers_written':0}))
