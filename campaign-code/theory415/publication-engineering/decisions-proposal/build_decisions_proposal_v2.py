#!/usr/bin/env python3
"""Build advisory decisions from explicit final pins; never writes root/global files."""
from pathlib import Path
from hashlib import sha256
from collections import defaultdict
from fractions import Fraction
import argparse,gzip,json,re
HERE=Path(__file__).resolve().parent;R=HERE.parents[3]
D='campaign-code/theory415/';H=D+'root/'
PRIMARY=[D+s+'/proposed-records-v1.json'for s in ('integral-history','analytic','geometry','root/marking','runtime')]
MATH_REVIEWS=[D+s+'/advisory-packet-v1.json'for s in ('review-integral','review-analytic','review-geometry-marking')]
CLIENTS=['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid']
REQUIRED=['publication_outline','runtime_role_map','selected_records','mathematical_adjudication','current_precedence','candidate_service_contracts','publication_evidence_adoption','native_composition_admission','independent_runtime_review','selected_records_review','local_binding_independent_review','continuity_advisory','continuity_authority','conditioned_halo','source_followups','source_consumer_probes','source_identity_qualification']
def need(ok,message):
 if not ok:raise ValueError(message)
def encode(j):return(json.dumps(j,indent=2,sort_keys=True,ensure_ascii=False,allow_nan=False)+'\n').encode()
def pin(path):
 b=(R/path).read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def read(path):
 b=(R/path).read_bytes();return json.loads(gzip.decompress(b)if path.endswith('.gz')else b)
def exact(ref):
 need(type(ref)is dict and set(ref)=={'path','bytes','sha256'},'Explicit exact pin required')
 need(type(ref['path'])is str and not Path(ref['path']).is_absolute()and'..'not in Path(ref['path']).parts,'Contained literal path required')
 need(type(ref['bytes'])is int and ref['bytes']>0 and type(ref['sha256'])is str and re.fullmatch('[0-9a-f]{64}',ref['sha256'])is not None,'Malformed exact pin')
 need(pin(ref['path'])==ref,'Changed pinned input: '+ref['path']);return ref

def freeze(name,value):
 need(re.fullmatch(r'[a-z][a-z0-9-]*-v[1-9][0-9]*\.json',name)is not None,'Versioned advisory output required')
 target=HERE/name;raw=encode(value);need(not target.exists()or target.read_bytes()==raw,'Frozen proposal differs; choose a new output version')
 target.write_bytes(raw);return pin(str(target.relative_to(R)))

def frozen_inputs():
 manifest=read(str((HERE/'input-manifest-v1.json').relative_to(R)))
 for ref in manifest['inputs']:exact(ref)
 return manifest

def family_quotient(rows,selected_ref,precedence_ref,supplemental):
 by={r['ordinal']:r for r in rows};parent={n:n for n in by};joins=[];counts={}
 def find(n):
  while parent[n]!=n:parent[n]=parent[parent[n]];n=parent[n]
  return n
 def join(kind,label,ns,source):
  exact(source);ns=sorted(set(ns));need(ns and all(type(n)is int and n in by for n in ns),'Unknown family consumer')
  joins.append(dict(kind=kind,label=label,ordinals=ns,source=source))
  for n in ns[1:]:
   a,b=find(ns[0]),find(n);parent[max(a,b)]=min(a,b)
 for path in PRIMARY:
  candidates=read(path)['records'];counts[path]=len(candidates);tags=defaultdict(list)
  for row in candidates:
   need(row['ordinal']in by and row['id']==by[row['ordinal']]['id'],'Candidate/selected identity differs')
   for key in ('family_ids','semantic_family_ids'):
    for tag in row.get(key,[]):tags[key,tag].append(row['ordinal'])
  for(key,tag),ns in sorted(tags.items()):join('candidate-family-tag',path+':'+key+':'+tag,ns,pin(path))
 tags_only=len({find(n)for n in by})
 precedence=read(precedence_ref['path']);need(precedence['root_adjudicated']is True and precedence['automatic_promotions']==0,'Root producer qualification required')
 need(len(precedence['qualifications'])>=25,'Current25 producer groups lost')
 for item in precedence['qualifications']:join('root-producer-consumers',item['id'],item['consumer_test_ordinals'],precedence_ref)
 services=read(H+'record-service-associations-v1.json')['service_to_consumer_ordinals']
 for name,ns in sorted(services.items()):join('root-service-consumers',name,ns,pin(H+'record-service-associations-v1.json'))
 for item in supplemental:join('explicit-addendum-producer',item['label'],item['ordinals'],item['source'])
 components=defaultdict(list)
 for n in by:components[find(n)].append(n)
 families={by[n]['id']:by[min(ns)]['id']for ns in components.values()for n in ns}
 qualification='Conservative transitive dependency components of namespaced candidate family tags, explicit current root producer-consumer groups, service-consumer associations and any pinned addendum joins. Compound consumers may merge distinct constructions. These are not independent experiments, mechanism counts, training samples or a frozen ontology; executed trajectory families and training ESS remain separate.'
 audit=dict(schema='Theory415ProposedDependencyFamilyQuotient-v1',root_adjudicated=False,automatic_promotions=0,mathematical_admission=False,selected_records=selected_ref,primary_packets=[pin(p)for p in PRIMARY],candidate_record_counts=counts,precedence=precedence_ref,tag_only_components=tags_only,joins=joins,components=[dict(representative=by[min(ns)]['id'],ordinals=sorted(ns))for ns in sorted(components.values(),key=min)],component_count=len(components),qualification=qualification)
 return families,audit

def effort_rows(slots):
 proposed=read(str((HERE/'effort-inventory-v1.json').relative_to(R)))['known_rows'];rows=list(proposed)
 need(type(slots.get('additional_effort_rows'))is list and slots.get('effort_denominator_complete')is True,'Root must complete the actual effort denominator')
 for row in slots['additional_effort_rows']:
  need(type(row)is dict and all(k in row for k in ('lane','total','protected','evidence','exclusion_statement')),'Explicit added effort row required');exact(row['evidence']);rows.append(row)
 for row in rows:
  exact(row['evidence']);need(0<=Fraction(str(row['protected']))<=Fraction(str(row['total'])),'Invalid effort estimate')
 total=sum(Fraction(str(x['total']))for x in rows);protected=sum(Fraction(str(x['protected']))for x in rows)
 need(total>0 and protected/total>=Fraction(1,4),'Complete effort denominator fails protected quarter')
 return rows,dict(total=str(total),protected=str(protected),fraction=str(protected/total),estimates_not_elapsed_time=True)

def build(slots,version):
 frozen_inputs()
 for name in REQUIRED:exact(slots.get(name))
 ref=slots['selected_records'];need(re.fullmatch(H+r'selected-records-input-v[1-9][0-9]*\.json',ref['path'])is not None,'Exact current root selection required')
 selected=read(ref['path']);rows=selected['records'];by={r['ordinal']:r for r in rows}
 need(selected['root_adjudicated']is True and len(rows)==89 and set(by)==set(range(1,90))and len({r['id']for r in rows})==89,'Root-selected89 required')
 for row in rows:need(row['root_adjudicated']is True and row['automatic_promotions']==0 and row['native_ports']==0 and row['full_parent_closed']is False and not row.get('semantic_executable'),'Written row authority differs')
 need(re.fullmatch(H+r'mathematical-adjudication-v[1-9][0-9]*\.md',slots['mathematical_adjudication']['path'])is not None,'Root final mathematics version required')
 # Late addenda are explicitly supplied; baseline v1 is retained in the input manifest.
 for item in slots.get('supplemental_family_joins',[]):exact(item['source'])
 families,audit=family_quotient(rows,ref,slots['current_precedence'],slots.get('supplemental_family_joins',[]));family_ref=freeze('family-quotient-proposal-v'+str(version)+'.json',audit)
 need(re.fullmatch(H+r'publication-outline-v[1-9][0-9]*\.json',slots['publication_outline']['path'])is not None,'Explicit root outline revision required')
 outline=read(slots['publication_outline']['path']);need(outline['root_adjudicated']is True and outline['automatic_promotions']==0,'Root-adjudicated outline required');groups=[dict(number=g['number'],title=g['title'],record_ids=[by[n]['id']for n in g['test_ordinals']])for g in outline['work_groups']]
 need(len(groups)==20 and sorted(n for g in outline['work_groups']for n in g['test_ordinals'])==list(range(1,90)),'Work partition differs')
 coords=[[name,by[n]['id'],data]for name,n,data in outline['coordinate_proposals']];need(len(coords)==31,'Root31 coordinate inventory differs')
 evidence=read(slots['publication_evidence_adoption']['path']);contracts=read(slots['candidate_service_contracts']['path']);native=read(slots['native_composition_admission']['path'])
 need(re.fullmatch(D+r'runtime/publication-role-map-v[1-9][0-9]*\.json',slots['runtime_role_map']['path'])is not None,'Exact current runtime role map required')
 rolemap=read(slots['runtime_role_map']['path']);runtime=read(rolemap['roles']['runtime']['path'])
 need(evidence['root_adjudicated']is True and contracts['root_adjudicated']is True and native['root_adjudicated']is True,'Actual separate root admissions required')
 need(evidence['roles']==dict(rolemap['roles'],root_contracts=slots['candidate_service_contracts']),'Actual adopted runtime roles differ')
 need(evidence['independent_runtime_review']==slots['independent_runtime_review']and evidence['native_composition_admission']==slots['native_composition_admission'],'Independent/native role mismatch')
 review=read(slots['independent_runtime_review']['path']);need(review['reviewed_publication_role_map']==slots['runtime_role_map']and review['status']=='PASS-ADVISORY'and review['independent_of_primary']is True,'Exact independent runtime review required')
 need(len(contracts['services'])==7 and contracts['services']==read(rolemap['roles']['reviewed_contracts']['path'])['services']and runtime['total_services']==270 and runtime['inherited_service_count']==263,'Seven separately reviewed services required')
 need(native['rules']==['literal-recorder-product415','recorded-principal-power415']and native['interfaces']==['Recorded-principal-power415']and native['status']=='ADMITTED-NATIVE-COMPOSITION','Exact separate native2/1 required')
 capture_ref=read(H+'publication-support-v1.json')['capture'];exact(capture_ref);capture=read(capture_ref['path'])
 scope=read(capture['execution_scope']['path']);prior_ref=scope['complete_current_inputs']['source_followups'];exact(prior_ref);prior=read(prior_ref['path']);sources=read(slots['source_followups']['path']);prefix=len(prior['additional_source_followups'])
 need(sources['source_actions']==prior['source_actions']and sources['additional_source_followups'][:prefix]==prior['additional_source_followups'],'Exact source history prefix differs')
 new=sources['additional_source_followups'][prefix:];source_ids={r['id']for r in new};mapping=slots['source_growth_records']
 need(len(new)==len(source_ids)==7 and set(mapping)==source_ids and all(type(n)is int and n in by for n in mapping.values()),'Exact seven new source identities/explicit record mapping required')
 need(len(sources['source_actions'])+prefix==144,'Inherited144 source identities differ')
 probes=read(slots['source_consumer_probes']['path']);pairs=len(probes['rows'])
 continuity=read(slots['continuity_advisory']['path']);need(continuity.get('status')=='PASS-ADVISORY','Final continuity must pass')
 need(continuity.get('root_selected')==ref,'Final continuity selection differs')
 conditioned=read(slots['conditioned_halo']['path']);need(conditioned['root_adjudicated']is True and conditioned['hard_gates_closed']==0 and set(c['client_id']for c in conditioned['clients'])==set(CLIENTS),'Root four-client conditioned halo required')
 halo=dict(authority='Fresh blind pass preceded source conditioning. Current receiver-local operands retain all15 broad gates; separately admitted native2/1 is not a native benchmark solution.',blind_before_literature=True,clients=CLIENTS,client_receipts={c['client_id']:c['exact_new_trigger']+' '+c['changed_typed_inputs']+' Guard: '+c['hostile_check']for c in conditioned['clients']},conditioned=[slots['conditioned_halo'],slots['independent_runtime_review']],hard_gates=15,hard_gates_closed=0,native_admissions=0)
 effort,effort_check=effort_rows(slots)
 lanes=[D+s+'/advisory-packet-v1.json'for s in ('integral-history','analytic','geometry','root/marking','runtime')]
 source=dict(literal_source_actions=len(sources['source_actions']),additional_source_followups=len(sources['additional_source_followups']),inherited_supplemental_prefix=prefix,new_supplemental_sources=sorted(source_ids),source_consumer_pairs=pairs,mirrors_read_only=True,phase_evidence=[pin(p)for p in lanes],identity_qualification=slots['source_identity_qualification'],authority='Preserve exact inherited source identities and consumer pairs. Seven registered follow-up identities are distinct from new-paper census claims; aliases and reused mechanisms receive no duplicate identity or execution credit. Root receiver-local adjudication remains mandatory.',orthogonal_surprise=slots['orthogonal_surprise'])
 reviews=[pin(p)for p in MATH_REVIEWS]+[slots[k]for k in ('independent_runtime_review','selected_records_review','local_binding_independent_review','continuity_advisory')]+slots.get('extra_reviews',[])
 for review in reviews:exact(review)
 decision=dict(schema='Theory415PublicationDecisions-v1',root_adjudicated=False,adjudicated_by=None,root_adjudication_required=True,automatic_promotions=0,predecessor_capture=capture_ref,record_count=89,new_checked_services=7,successor_test_count=89,first_work_number=capture['first_work_number'],new_native_rules=2,new_native_interfaces=1,native_composition_admission=slots['native_composition_admission'],new_exact_local_discharges=0,new_whole_binding_closures=0,binding_completion_admission=None,local_binding_independent_review=slots['local_binding_independent_review'],local_binding_completion_reason='Receiver-local scoped results and changed guards do not discharge an original whole binding. Preserve155 completed inputs and2275 pending bindings, all558 pending facets and all original contexts; the exact final continuity packet supplies discovery/source growth and every new question.',mathematical_adjudication=slots['mathematical_adjudication'],continuity_authority=slots['continuity_authority'],reviews=reviews,lane_advisories=[pin(p)for p in lanes],families=families,family_count=audit['component_count'],family_qualification=audit['qualification'],family_quotient_evidence=family_ref,publication_outline=slots['publication_outline'],work_groups=groups,coordinates=coords,effort_rows=effort,source_context=source,source_growth_records=mapping,source_growth_reason='Append seven explicitly adjudicated source-followup identities and their receiver mechanisms; preserve aliases and existing-source applications without duplicate census or implementation credit.',halo=halo,runtime_review=rolemap['roles']['runtime'],candidate_service_contracts=slots['candidate_service_contracts'],publication_evidence_adoption=slots['publication_evidence_adoption'],checked_service_authorities={s['id']:'Root-adjudicated separately callable checked instance on the declared receiver and guards; not native composition or whole-parent completion.'for s in contracts['services']},checked_service_publication_metadata=dict(inherited_services=263,new_services=7,previous_registry=capture['checked_service_prefix'],root_admission_pending=False,runtime_review_only=False,root_adjudicated=True,current_admission_status='ADMITTED-CHECKED-INSTANCES'),optional_search_admission=None,historical_qualification_admission=pin(H+'historical-qualification-admission-v1.json'))
 out=freeze('publication-decisions-proposal-v'+str(version)+'.json',dict(schema='Theory415ProposedRootPublicationDecisions-v1',status='ADVISORY-NOT-ADOPTED',root_adjudicated=False,automatic_promotions=0,intended_root_path=H+'publication-decisions-v1.json',payload=decision,effort_check=effort_check,late_addenda_explicit=slots.get('supplemental_family_joins',[])))
 return dict(status='COMPLETE-CANDIDATE-ROOT-ADOPTION-REQUIRED',proposal=out,family_quotient=family_ref,effort=effort_check,source_identities=151,source_consumer_pairs=pairs)

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--inputs',required=True);p.add_argument('--version',type=int,default=1);p.add_argument('--inspect',action='store_true');a=p.parse_args();need(a.version>0,'Positive output version required')
 slots=read(a.inputs);missing=[k for k in REQUIRED if slots.get(k)is None]
 if a.inspect:result=dict(status='UNFILLED-EXPLICIT-INPUTS'if missing else'ALL-ROLE-SLOTS-FILLED',missing=missing,source_mapping_supplied=bool(slots.get('source_growth_records')),effort_denominator_complete=slots.get('effort_denominator_complete')is True,root_adjudicated=False,automatic_promotions=0)
 else:need(not missing,'Required final roles unfilled: '+','.join(missing));result=build(slots,a.version)
 print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()
