"""Serialize explicit root Theory417 decisions after exact reviews are available."""
from pathlib import Path
from hashlib import sha256
import argparse,json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory417/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def build(a):
 rows=read(H+'selected-records-input-v1.json')['records'];ids={r['ordinal']:r['id']for r in rows}
 outline=read(H+'publication-outline-v2.json');cap=read(read(H+'publication-support-v1.json')['capture']['path'])
 adoption=read(H+'publication-evidence-adoption-v1.json');family=read(a.families);cont=read(a.continuity)
 binding=read(a.binding);closed=len(binding['completed_bindings']);assert closed==3
 services=read(H+'candidate-service-contracts-v1.json')['services']
 d=dict(schema='Theory417PublicationDecisions-v1',root_adjudicated=True,adjudicated_by='root',root_adjudication_required=False,automatic_promotions=0,
  predecessor_capture=pin(read(H+'publication-support-v1.json')['capture']['path']),publication_evidence_adoption=pin(H+'publication-evidence-adoption-v1.json'),
  native_composition_admission=pin(H+'native-composition-admission-v1.json'),runtime_review=adoption['roles']['runtime'],candidate_service_contracts=pin(H+'candidate-service-contracts-v1.json'),
  new_checked_services=5,new_native_rules=2,new_native_interfaces=1,record_count=89,successor_test_count=89,first_work_number=42514,
  checked_service_publication_metadata=dict(inherited_services=276,new_services=5,previous_registry=cap['checked_service_prefix'],root_admission_pending=False,runtime_review_only=False,root_adjudicated=True,current_admission_status='ADMITTED-CHECKED-INSTANCES'),
  checked_service_authorities={s['id']:'Root-adjudicated separately callable checked instance on the declared receiver and guards; not native composition or whole-parent completion.'for s in services},
  families=family['families'],family_count=len(set(family['families'].values())),family_quotient_evidence=pin(a.families),
  family_qualification='Conservative dependency components from current primary families and actual shared producers; neither independent experiments nor training samples. Trajectory ancestry and training ESS are separate.',
  publication_outline=pin(H+'publication-outline-v2.json'),
  work_groups=[dict(number=g['number'],title=g['title'],record_ids=[ids[n]for n in g['test_ordinals']])for g in outline['work_groups']],
  coordinates=[[name,ids[n],values]for name,n,values in outline['coordinate_proposals']],
  mathematical_adjudication=pin(H+'mathematical-adjudication-v1.md'),historical_qualification_admission=pin(H+'historical-qualification-admission-v2.json'),
  continuity_authority=pin(H+'continuity-authority-v1.md'),new_whole_binding_closures=closed,new_exact_local_discharges=closed,binding_completion_admission=pin(a.binding),local_binding_independent_review=pin(a.local_review),
  local_binding_completion_reason='Close exactly three reviewed literal historical/source retrieval and reusable inverse/deformation predicates. The full marked conic and executable actual function/product construction supply the completed operands. Preserve broader63 parents, all original contexts and every unresolved original comparison. These closures do not prove general Hodge algebraicity, general non-CI reconstruction or the original marking comparisons.',optional_search_admission=None)
 assert set(d['families'])==set(ids.values())
 d['lane_advisories']=[pin(D+p)for p in ['integral/advisory-v1.json','geometry/advisory-packet-v2.json','analytic/advisory-packet-v1.json','root/marking/advisory-packet-v2.json','runtime/normalized-v1/runtime/advisory-packet-v2.json','source-surprise/advisory-v2.json']]
 d['reviews']=list(read(H+'reviewed-inputs-v1.json')['reviews'].values())+[pin(a.continuity),pin(a.local_review)]
 eff=[]
 def effort(lane,total,protected,path,basis):
  eff.append(dict(lane=lane,total=total,protected=protected,evidence=pin(D+path),estimate=basis,unit='estimated substantive agent-minutes',exclusion_statement='Reading alone, administration, waiting, unchanged replay and duplicate producer/consumer joins excluded; estimates are not stopwatch measures or independent samples.'))
 effort('Integral research',34,15,'integral/advisory-v1.json','Actual-minute estimate replaces original normalized planning weights189/91. Universal coherences, source comparison and integral receiver constructions.')
 effort('Geometry research',26,11,'geometry/advisory-packet-v2.json','Actual-minute estimate; source hypotheses and independently checked receiver adapters remain explicit.')
 effort('Analytic research',27.5,10.25,'analytic/advisory-packet-v1.json','Actual new source-driven operators, normal-functional extension and certified analytic implementations; original NPT normalization repaired separately.')
 effort('Root marking research',35,21,'root/marking/advisory-packet-v2.json','Actual source-driven inverse conic, principal-function and cover work; no administration or duplicate joins.')
 effort('Runtime construction',12.5,3,'runtime/effort-v1.json','Conservative protected attribution to actual native mathematical composition; omit1minute generic service wrapping from primary4.')
 effort('Orthogonal source surprise',4.4,2.5,'source-surprise/advisory-v2.json','Actual implementation estimate replaces abandoned planning weights55/30; corrected wrong-curve comparison earns no execution credit.')
 effort('Independent integral reconstruction',11,4.5,'review-integral/advisory-v1.json','Fresh source-conditioned integral reconstruction and hostile controls.')
 effort('Independent geometry reconstruction',11,3.5,'review-geometry/advisory-v2.json','Fresh source comparison, sign and determinant-base guards; no repeated primary implementation credit.')
 effort('Independent analytic reconstruction',14.25,3.75,'review-analytic/advisory-packet-v1.json','Fresh normal-entropy source adaptation and independent analysis; includes failed-normalization repair in total.')
 effort('Independent marking reconstruction',14,3,'review-marking/advisory-packet-v1.json','Conservative3 of proposed5 protected minutes, excluding reading/source verification alone.')
 effort('Independent runtime review',8,3,'review-runtime/advisory-review-v1.json','Conservative3 of proposed5 protected minutes for independent actual composition reconstruction; generic service checks unprotected.')
 effort('Substantive continuity review',12,0,a.continuity.removeprefix(D),'Literal predicates, changed receiver questions and source identities; packaging excluded.')
 effort('Root mathematical adjudication and correction',10,0,'root/mathematical-adjudication-v1.md','Retrospective additional mathematical review, exact guard interpretation and correction; excludes administrative publication.')
 d['effort_rows']=eff;assert sum(e['protected']for e in eff)*4>=sum(e['total']for e in eff)
 halo=read(H+'conditioned-halo-v1.json');d['halo']=dict(clients=list(halo['clients']),hard_gates=halo['hard_gates'],hard_gates_closed=0,blind_before_literature=True,conditioned_evidence=pin(H+'conditioned-halo-v1.json'),client_receipts={k:v['result']+' Remaining: '+v['remaining']+' Guards: '+v['guards']for k,v in halo['clients'].items()},authority='Fresh blind four-client pass before conditioning; local results retain all15 broad gates. No native or service admission closes a benchmark gate.')
 sf=read(cont['source_followups']['path']);new=sf['additional_source_followups'][112:]
 growth={'1805.02050v1-normal-Araki-entropy':9,'2102.05016v3':24,'1101.5847v2':21,'Milne-LEC':50,'2609.19560v1':4,'2111.12985v3':20,'2603.26321v2':58}
 assert set(growth)=={s['id']for s in new},[s['id']for s in new]
 assert all(growth[s['id']]in s['consumer_test_ordinals']for s in new)
 d['source_growth_records']=growth;d['source_growth_reason']='Append seven actual followup identities including both orthogonal-surprise sources; preserve exact canonical aliases and source versions. Zero new-paper-body credit; registration alone is not execution.'
 d['source_context']=dict(literal_source_actions=46,additional_source_followups=119,inherited_supplemental_prefix=112,new_supplemental_sources=list(growth),mirrors_read_only=True,identity_qualification=cont['source_followups'],phase_evidence=d['lane_advisories'],authority='All158 inherited identities/950consumer pairs survive, with165 active identities after seven additions. Exact source hypotheses, receiver-local proofs, bounded executables and native composition remain distinct.',orthogonal_surprise='The fixed product rational-equivalence kernel is fully realized by174 catalog functions and312 original product witnesses. A marked residual conic gives two I2 fibers; full NS marking has a degree144 cover. Fixed determinant requires its quadratic trace term. Forward compression has all positive powers while inverse group action fails. Exact state normalization repairs selected NPT descents and reopens the normalized-gradient question.')
 path=H+f'publication-decisions-v{a.revision}.json';raw=(json.dumps(d,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();f=R/path;assert not f.exists()or f.read_bytes()==raw
 if not f.exists():f.write_bytes(raw)
 return dict(output=pin(path),records=89,services=5,families=d['family_count'],whole_binding_closures=closed,effort_total=sum(e['total']for e in eff),protected=sum(e['protected']for e in eff))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--revision',type=int,default=1)
 for k in ['continuity','families','binding','local-review']:p.add_argument('--'+k,required=True)
 print(json.dumps(build(p.parse_args()),indent=2))
