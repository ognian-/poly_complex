"""Pure source adaptation for future reviewed opening; does not capture or install."""
import ast

def need(ok,why):
 if not ok:raise ValueError(why)

def one(source,old,new):
 need(source.count(old)==1,'Changed exact adaptation anchor: '+old[:90])
 return source.replace(old,new)

def adapt_generated_source(source,role,n):
 need(type(n)is int and n in [399,400,401,402],'Only existing four-campaign authorization')
 if n==399:return source
 if role=='publication-prep/publish_scoped_math_v11.py':
  previous=f'atlas-deltas/theory{n-1}/reviewed-frontier-manifest-v1.json'
  old=f"lib=copy.deepcopy(read('{previous}'));lib['previous_manifest']=pin('{previous}');"
  new="previous_search=read(capture['current_search']['path']);previous_frontier=previous_search['reviewed_frontier']['manifest']\nassert pin(previous_frontier['path'])==previous_frontier,'Captured operative predecessor frontier changed'\nlib=copy.deepcopy(read(previous_frontier['path']));lib['previous_manifest']=previous_frontier;"
  source=one(source,old,new)
  source=one(source,"r.get('native_ports',0)==0","type(r.get('native_ports'))is int and r['native_ports']==0")
 elif role=='publication-engineering/assemble_authorized_inputs_v1.py':
  old=" oldref=p.previous_contract['reviewed_record_qualifications'];p.check(oldref);old=p.read(oldref['path'])"
  new=" previous_search=p.read(p.capture['current_search']['path'])\n oldref=previous_search['reviewed_frontier']['current_receiver_qualifications'];p.check(oldref);old=p.read(oldref['path'])\n need(old['root_adjudicated']is True and old['adjudicated_by']=='root'and type(old['automatic_promotions'])is int and old['automatic_promotions']==0,'Captured operative predecessor qualifications lack root admission')"
  source=one(source,old,new)
  source=one(source,"not r.get('native_ports')and not r.get('semantic_executable')","type(r.get('native_ports'))is int and r['native_ports']==0 and not r.get('semantic_executable')")
 ast.parse(source);return source

def adapt_transition(source):
 source=source.replace('captures-v2/','captures-v3/').replace('staging-v2/','staging-v3/')
 source=one(source,'AUTHORIZED=[399,400,401,402]','from successor_search_adapter_v1 import adapt_generated_source\nAUTHORIZED=[399,400,401,402]')
 source=one(source,"result[path]=adapt_storage(translate((ROOT/ref['path']).read_text(),n,row['source_campaign']),role,n).encode()","result[path]=adapt_generated_source(adapt_storage(translate((ROOT/ref['path']).read_text(),n,row['source_campaign']),role,n),role,n).encode()")
 source=one(source,"expected=f'campaign-code/theory{n-1}/publication-engineering/finish_campaign_v7.py'","version=8 if n==400 else 7\n    expected=f'campaign-code/theory{n-1}/publication-engineering/finish_campaign_v{version}.py'")
 anchor="source=replace_once(source,'enclosing_five_campaign_goal=request[\\'goal\\']','enclosing_four_campaign_goal=request[\\'goal\\']')"
 addition="""
            pointer_anchor=\"current={k:old[k] for k in ('active_publication','checked_source_services','current_manual','operational_search','current_validation','current_trajectory','current_receiver_coverage','current_local_debt_lifecycle','current_residual_handoff','root_input_versions')}\"
            source=replace_once(source,pointer_anchor,pointer_anchor+\"\\n    current.update({key:old[key]for key in ('current_scope_qualification','current_search_deployment_repair')if key in old})\")
"""
 source=one(source,anchor,anchor+addition.rstrip())
 ast.parse(source);return source

def adapt_opening_renderer(source):
 need(source.count('transition_v2.py')==2,'Changed reviewed opening transition targets')
 source=source.replace('transition_v2.py','transition_v3.py').replace('captures-v2/','captures-v3/').replace("'root-reviewed-v2'","'root-reviewed-v3'").replace("'advisory-v2'","'advisory-v3'")
 ast.parse(source);return source
