"""Build additive future engine sources; no publication, capture or activation."""
from pathlib import Path
from hashlib import sha256
import ast,json
D=Path(__file__).resolve().parent;E=D.parent.parent;R=E.parents[2];P=R/'campaign-code/theory393/publication-prep'
def put(p,s):
 b=s.encode();assert not p.exists()or p.read_bytes()==b,p;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
s=(P/'preflight_v2.py').read_text()
s=s.replace("[('search-current.json','theory392-search-current-v1.json'),('search-manual.md','theory392-search-manual-v1.md')]","[('search-current.json',capture['current_search']['path']),('search-manual.md',capture['current_manual']['path'])]")
s=s.replace("('current_search','theory392-search-current-v1.json')","('current_search',capture['current_search']['path'])")
s=s.replace("('current_manual','theory392-search-manual-v1.md')","('current_manual',capture['current_manual']['path'])")
put(D/'preflight_v3.py',s)
s=(P/'publish_scoped_math_v7.py').read_text().replace('from preflight_v2 import','from preflight_v3 import')
s=s.replace("read('theory392-search-current-v1.json')","read(capture['current_search']['path'])")
s=s.replace("pin('theory392-search-current-v1.json')","capture['current_search']")
s=s.replace("pin('theory392-search-manual-v1.md')","capture['current_manual']")
s=s.replace("(ROOT/'theory392-search-current-v1.json').read_bytes()","(ROOT/capture['current_search']['path']).read_bytes()")
s=s.replace("(ROOT/'theory392-search-manual-v1.md').read_bytes()","(ROOT/capture['current_manual']['path']).read_bytes()")
start=s.index("cfg['policy_bound_native_search']=dict(entrypoint='apoly/policy_bound_search.py'")
end=s.index('\n',start)
s=s[:start]+'''# Carry the captured, reviewed qualified policy route. Never restore the old
# unqualified wrapper by reconstructing it from a historical literal path.
policy_route=copy.deepcopy(previous_cfg['policy_bound_native_search'])
assert policy_route['entrypoint']=='apoly/policy_bound_search_393.py'
assert policy_route['implementation']==pin(policy_route['entrypoint'])
assert policy_route['qualified_entrypoint']==pin(cfg['entrypoint'])
assert policy_route['current_policy']==pin('AGENTS.md')
assert policy_route['historical_policy']==pin('discovery-frontier/policy-history/before-paper-execution-v1/AGENTS.md')
assert policy_route['automatic_promotions']==0
assert policy_route['native_rules']==capture['native_rules'] and policy_route['native_interfaces']==capture['native_interfaces']
policy_route['prepare']='python3 '+policy_route['entrypoint']+' prepare --directory SIBLING_DIRECTORY --config theory393-search-current-v1.json'
policy_route['run']='python3 '+policy_route['entrypoint']+' run --directory SIBLING_DIRECTORY -- COMMAND'
cfg['policy_bound_native_search']=policy_route'''+s[end:]
put(D/'publish_scoped_math_v8.py',s)
for old,new in [('assemble_records_v8.py','assemble_records_v9.py'),('finalize_continuity_v4.py','finalize_continuity_v5.py')]:
 s=(P/old).read_text().replace('from preflight_v2 import','from preflight_v3 import');put(D/new,s)
s=(P/'run_publication_v11.py').read_text().replace('from preflight_v2 import','from preflight_v3 import')
s=s.replace('from preflight_v3 import validate, check_refs','from preflight_v3 import validate, check_refs\nfrom campaign_context_v1 import load_capture')
for a,b in [('publish_scoped_math_v7.py','publish_scoped_math_v8.py'),('assemble_records_v8.py','assemble_records_v9.py'),('finalize_continuity_v4.py','finalize_continuity_v5.py')]:s=s.replace(a,b)
s=s.replace("    aliases=[('search-current.json','theory393-search-current-v1.json','theory392-search-current-v1.json'),\n             ('search-manual.md','theory393-search-manual-v1.md','theory392-search-manual-v1.md')]","    capture=load_capture()\n    aliases=[('search-current.json','theory393-search-current-v1.json',capture['current_search']['path']),\n             ('search-manual.md','theory393-search-manual-v1.md',capture['current_manual']['path'])]")
put(D/'run_publication_v12.py',s)
replacements={'preflight_v2.py':'preflight_v3.py','run_publication_v11.py':'run_publication_v12.py','publish_scoped_math_v7.py':'publish_scoped_math_v8.py','assemble_records_v8.py':'assemble_records_v9.py','finalize_continuity_v4.py':'finalize_continuity_v5.py'}
m=json.loads((E/'engine-sources-v10.json').read_text());m['schema']='SequentialCampaignEngineSources-v11'
for row in m['sources']:
 old=Path(row['destination_role']).name
 if old in replacements:
  new=replacements[old];row.update(destination_role='publication-prep/'+new,source=pin(D/new),source_campaign=393)
put(E/'engine-sources-v11.json',json.dumps(m,indent=2,sort_keys=True)+'\n')
s=(E/'transition_v9.py').read_text()
for a,b in [*replacements.items(),('engine-sources-v10.json','engine-sources-v11.json'),('staging-v9/','staging-v10/'),('captures-v9/','captures-v10/')]:s=s.replace(a,b)
needle="    portfolio=read(c['inputs']['portfolio'])\n    scope.update(actual_clean_baseline_commit="
replacement="""    portfolio=read(c['inputs']['portfolio'])
    scope['historical_predecessor_search_snapshots']=dict(
        manual=scope.get('current_manual'),configuration=scope.get('current_search_configuration'),
        predecessor_scope=c['complete_predecessor_scope'])
    scope['current_manual']=c['current_manual']
    scope['current_search_configuration']=c['current_search']
    scope.update(actual_clean_baseline_commit="""
assert s.count(needle)==1;s=s.replace(needle,replacement);put(E/'transition_v10.py',s)
s=(E/'opening-support/prepare_opening_v4.py').read_text()
for a,b in [('transition_v9','transition_v10'),('captures-v9/','captures-v10/'),('previews-v4/','previews-v5/')]:s=s.replace(a,b)
put(E/'opening-support/prepare_opening_v5.py',s)
for p in [*D.glob('*.py'),E/'transition_v10.py',E/'opening-support/prepare_opening_v5.py']:ast.parse(p.read_text())
print('Additive future sources and engine11/transition10/opening5 built; no current installation.')
