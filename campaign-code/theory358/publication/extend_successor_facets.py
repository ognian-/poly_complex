"""Append guarded source leads to existing parents; preserve earlier handoff."""
from pathlib import Path
from hashlib import sha256
import json
from research_commitments import project,validate_scope,closure_check
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_text())
def pin(p):b=(R/p).read_bytes();return dict(path=p,sha256=sha256(b).hexdigest(),bytes=len(b))
def write(p,d):q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists();q.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
sources=read('campaign-code/theory358/frontier-sources/all62-surprise-reassessment.json')['cross_lineage_leads']
cm=sources[2];norm=sources[3];facets={}
for cid in cm['existing_parents']:facets.setdefault(cid,[]).append('Boundary Fermat cubic elliptic1-cycle times two normal circles: actual puncture-repaired marked native column and Gamma period before CM/KS correspondence; characteristic-zero CM distinct from HermitianF4')
for cid in norm['existing_parents']:facets.setdefault(cid,[]).append('Transport complete retained splitting/choice fibre through the primitive rank24 torus lattice; exact norm/difference index3^10=59049 and mod3 control prohibit integral eigensplitting or denominator erasure')
d=dict(schema='Theory358GuardedBoundaryFacetAdjudication-v1',adjudicated_by='root',authority='guarded source-scoped future questions; no actual elliptic-chain/CM switch or splitting functor supplied',source=pin('campaign-code/theory358/frontier-sources/all62-surprise-reassessment.json'),facets=facets,cm_next_probe=cm['bounded_action'],norm_next_probe=norm['bounded_action'],guards=['actual characteristic-zero smooth Fermat elliptic curve; retained punctures and normal-circle bundle trivializations','marked rational Betti/native column before Gamma or CM tensor map','native integral lattice and full splitting choice fibre;3-primary denominators retained','no source cast, rank-only identification, fabricated independent cycle or benchmark discharge'],automatic_promotions=0)
write('theory358-boundary-facet-adjudication.json',d)
p=R/'discovery-frontier/commitments-v1.jsonl';raw=p.read_bytes();es=[json.loads(x)for x in raw.splitlines()];assert len(es)==221;items=project(es,R)
for cid,fs in facets.items():
 i=items[cid];next_action=i['next_action']+' Also: '+'; '.join(fs)+'.'
 es.append(dict(schema='ResearchCommitmentEvent-v1',sequence=len(es)+1,event='attempt',scope_id='theory358-full-execution-v1',commitment_id=cid,question_addressed=i['question'],outcome='partial',result='Root source adjudication preserves the explicit boundary elliptic/CM or norm-choice route in this existing full question. This is a missing-producer research lead, not an executed elliptic chain, CM switch or integral splitting. '+ '; '.join(fs),evidence=[pin('theory358-boundary-facet-adjudication.json'),d['source']],next_action=next_action,new_facets=fs,retained_facets=i['attempts'][-1].get('retained_facets',i.get('facets',[])),atlas_disposition=dict(status='candidate',reason='Guarded source-scoped frontier facet on existing atlas receiver; mathematical publication and native services unchanged'),revisit_triggers=['actual puncture-repaired integral elliptic cycle and normal-circle marking','new characteristic-zero rational CM target map or complete splitting-fibre comparison'],changes=dict(lines=[],inputs=[],commitment_ids=[]),automatic_promotions=0))
project(es,R)
with p.open('ab')as f:f.write(''.join(json.dumps(e,sort_keys=True)+'\n'for e in es[221:]).encode())
scope=read('planning/after-theory358/scope-v1.json');scope.update(scope_id='after-theory358-complete-frontier-v2',opening_event_count=len(es),opening_prefix=pin('discovery-frontier/commitments-v1.jsonl'),parent_scope=pin('planning/after-theory358/scope-v1.json'))
for q in scope['questions']:
 cid=q['commitment_id']
 if cid in facets:
  q['retained_facets']=list(dict.fromkeys(q['retained_facets']+facets[cid]));q['new_facets_from_theory358']=list(dict.fromkeys(q['new_facets_from_theory358']+facets[cid]));q['last_root_result']+=' Guarded boundary-source facet adjudication is appended; no broader producer is claimed.';q['next_action']=next(e['next_action']for e in reversed(es)if e.get('commitment_id')==cid and e['event']=='attempt');q['last_attempt_evidence']+= [pin('theory358-boundary-facet-adjudication.json')]
scope['priority_order'][0]+='; explicit boundary Fermat elliptic-cycle/Gamma-period/CM route retains puncture and marking guards'
write('planning/after-theory358/scope-v2.json',scope);validate_scope(es,scope,p.read_bytes())
text=(R/'next-campaign-after-theory358.md').read_text().replace('planning/after-theory358/scope-v1.json','planning/after-theory358/scope-v2.json')
text += '\n## Explicit boundary-source followups\n\nThis v2 handoff conserves the guarded elliptic/CM and norm-choice leads in their existing parents. The v1 handoff remains immutable.\n\n'
for cid,fs in facets.items():text+='- **'+cid+'** — '+'; '.join(fs)+'.\n'
(R/'next-campaign-after-theory358-v2.md').write_text(text)
execution=read('campaign-code/theory358/execution-scope.json');write('campaign-code/theory358/closure-scope-before-boundary-facets.json',execution);execution['closure_evidence']['successor_scope']=[pin('planning/after-theory358/scope-v2.json')];execution['closure_evidence']['source_mechanisms'].append(pin('theory358-boundary-facet-adjudication.json'));(R/'campaign-code/theory358/execution-scope.json').write_text(json.dumps(execution,indent=2,sort_keys=True)+'\n')
old=read('discovery-frontier/manifest-v4.json');man={**old,'schema':'ResearchFrontierManifest-v5','parent_manifest':pin('discovery-frontier/manifest-v4.json'),'event_count':len(es),'event_prefix':pin('discovery-frontier/commitments-v1.jsonl'),'scope':pin('planning/after-theory358/scope-v2.json'),'successor':pin('next-campaign-after-theory358-v2.md'),'boundary_facet_adjudication':pin('theory358-boundary-facet-adjudication.json')};write('discovery-frontier/manifest-v5.json',man)
current=read('research-frontier-current.json');current.update(frontier_manifest=pin('discovery-frontier/manifest-v5.json'),scope=pin('next-campaign-after-theory358-v2.md'),commitment_scope=pin('planning/after-theory358/scope-v2.json'),validate='python3 apoly/research_commitments.py validate --scope planning/after-theory358/scope-v2.json');(R/'research-frontier-current.json').write_text(json.dumps(current,indent=2,sort_keys=True)+'\n')
check=closure_check(es,execution,R);write('campaign-code/theory358/closure-check-final.json',check);print('PASS appended',len(facets),'guarded facets; complete successor63; events',len(es))
