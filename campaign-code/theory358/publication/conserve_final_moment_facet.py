"""Final append-only link of the already admitted moment carrier to periods."""
from pathlib import Path
from hashlib import sha256
import json
from research_commitments import project,validate_scope,closure_check
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_text())
def pin(p):b=(R/p).read_bytes();return dict(path=p,sha256=sha256(b).hexdigest(),bytes=len(b))
def write(p,d):q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists();q.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
cid='poly-affine-period-compactification';facet='Actual period torus supplies local Hamiltonian action graph on retained logarithmic metric; ambient Fermat metric control, Floer/brane/Novikov/support/global patching and same-carrier response remain'
d=dict(schema='Theory358FinalMomentFacet-v1',commitment_id=cid,facet=facet,proof=pin('theory358-addendum-main-integration.md'),source=pin('campaign-code/theory358/frontier-sources/all62-surprise-reassessment.json'),authority='Already admitted guarded local moment construction; explicit cross-lineage period watch conserved; no new native producer or promotion',automatic_promotions=0);write('theory358-final-moment-facet.json',d)
p=R/'discovery-frontier/commitments-v1.jsonl';es=[json.loads(x)for x in p.read_bytes().splitlines()];assert len(es)==227;item=project(es,R)[cid]
es.append(dict(schema='ResearchCommitmentEvent-v1',sequence=228,event='attempt',scope_id='theory358-full-execution-v1',commitment_id=cid,question_addressed=item['question'],outcome='partial',result='Root integrates the already admitted local moment/action-graph result as an explicit period-parent facet. '+facet,evidence=[pin('theory358-final-moment-facet.json'),d['proof'],d['source']],next_action=item['next_action']+' Also retain the actual period-to-moment action graph, chosen metric and missing Floer/global response.',new_facets=[facet],atlas_disposition=dict(status='published',reason='Connection is already in the immutable discovery addendum; only its explicit full-question watch is appended'),revisit_triggers=['same-carrier Floer/support/global response map','actual compatible metric or global moment action'],changes=dict(lines=[],inputs=[],commitment_ids=[]),automatic_promotions=0))
project(es,R)
with p.open('a')as f:f.write(json.dumps(es[-1],sort_keys=True)+'\n')
scope=read('planning/after-theory358/scope-v2.json');scope.update(scope_id='after-theory358-complete-frontier-v3',opening_event_count=len(es),opening_prefix=pin('discovery-frontier/commitments-v1.jsonl'),parent_scope=pin('planning/after-theory358/scope-v2.json'))
for q in scope['questions']:
 if q['commitment_id']==cid:q['retained_facets'].append(facet);q['new_facets_from_theory358'].append(facet);q['next_action']=es[-1]['next_action'];q['last_attempt_evidence'].append(pin('theory358-final-moment-facet.json'))
write('planning/after-theory358/scope-v3.json',scope);validate_scope(es,scope,p.read_bytes())
md=(R/'next-campaign-after-theory358-v2.md').read_text().replace('planning/after-theory358/scope-v2.json','planning/after-theory358/scope-v3.json');md+='\nFinal explicit period-parent moment link: '+facet+'. The prior scopes remain immutable.\n';(R/'next-campaign-after-theory358-v3.md').write_text(md)
e=read('campaign-code/theory358/execution-scope.json');write('campaign-code/theory358/closure-scope-before-final-moment-facet.json',e);e['closure_evidence']['successor_scope']=[pin('planning/after-theory358/scope-v3.json')];e['closure_evidence']['atlas_publication'].append(pin('theory358-final-moment-facet.json'));(R/'campaign-code/theory358/execution-scope.json').write_text(json.dumps(e,indent=2,sort_keys=True)+'\n')
m=read('discovery-frontier/manifest-v5.json');m.update(schema='ResearchFrontierManifest-v6',parent_manifest=pin('discovery-frontier/manifest-v5.json'),event_count=len(es),event_prefix=pin('discovery-frontier/commitments-v1.jsonl'),scope=pin('planning/after-theory358/scope-v3.json'),successor=pin('next-campaign-after-theory358-v3.md'),final_moment_facet=pin('theory358-final-moment-facet.json'));write('discovery-frontier/manifest-v6.json',m)
c=read('research-frontier-current.json');c.update(frontier_manifest=pin('discovery-frontier/manifest-v6.json'),scope=pin('next-campaign-after-theory358-v3.md'),commitment_scope=pin('planning/after-theory358/scope-v3.json'),validate='python3 apoly/research_commitments.py validate --scope planning/after-theory358/scope-v3.json');(R/'research-frontier-current.json').write_text(json.dumps(c,indent=2,sort_keys=True)+'\n')
write('campaign-code/theory358/closure-check-final-v3.json',closure_check(es,e,R));print('PASS all surprise-parent facets; successor63 events228')
