#!/usr/bin/env python3
"""Serialize explicit Theory396 root decisions with exact current selection/continuity pins.
Preview is read-only, root alone applies. The Theory395 predecessor serializer and every historical input remain immutable.

No mathematical claims are generated from prior campaigns or candidate titles.
The existing root decision document supplies every work group, coordinate,
family, source/halo interpretation and effort estimate. The continuity stage
adopts the independently assembled current view under root's explicit note.
"""
from __future__ import annotations
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import argparse,copy,gzip,json,os,re,tempfile
ROOT=Path(__file__).resolve().parents[3]
D='campaign-code/theory396/';H=D+'root/';C=D+'continuity-review/';E=D+'publication-engineering/'
DECISIONS=H+'publication-decisions-v1.json'
ROLES={'selected_records':'selected-records-input','residual_decisions':'root-residual-decisions','residual_handoff':'residual-handoff','reviewed_mathematics':'reviewed-mathematics-freeze','local_debt_lifecycle':'local-debt-lifecycle','record_assembly':'record-assembly-input','successor_portfolio':'successor-test-portfolio'}
def need(ok,message):
 if not ok:raise ValueError(message)
def encode(v):return(json.dumps(v,sort_keys=True,indent=2,ensure_ascii=False,allow_nan=False)+'\n').encode()
def canonical(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
class Plan:
 def __init__(self,root=ROOT,selection_path=H+'selected-records-input-v1.json',continuity_inputs=None,decisions_path=DECISIONS):
  self.root=Path(root).resolve();self.outputs={};self.selected_path=selection_path;self.continuity_inputs=continuity_inputs;self._continuity=None;self.decisions_path=decisions_path
  need(type(decisions_path)is str and re.fullmatch(re.escape(H+'publication-decisions-v')+r'[1-9][0-9]*\.json',decisions_path),'Explicit root publication-decision revision required')
  match=re.fullmatch(re.escape(H+'selected-records-input-v')+r'([1-9][0-9]*)\.json',selection_path)
  need(match is not None and int(match[1])>=1,'Explicit current root selection must be positive integer version')
 def continuity_path(self,role):
  stems={'validation':'validation','complete_binding_supplement':'complete-binding-supplement','residual_decisions':'residual-decisions-advisory','residual_handoff':'residual-handoff-advisory','local_debt_lifecycle':'local-debt-lifecycle-advisory','successor_test_portfolio':'successor-test-portfolio','current_parent_passes':'parent-substantive-passes','source_followups':'source-followups','source_action_addenda':'source-action-addenda','successor_preservation':'successor-preservation'}
  need(role in stems,'Unknown continuity input role')
  if self._continuity is None:
   need(type(self.continuity_inputs)is str and re.fullmatch(re.escape(C+'advisory-packet-v')+r'[1-9][0-9]*\.json',self.continuity_inputs),'Explicit continuity advisory version map required')
   data=self.read(self.continuity_inputs)
   need(data['schema']in ('Theory396ContinuityFinalAdvisory-v1','Theory396ContinuityFinalAdvisory-v2')and data['status']=='PASS-ADVISORY','Unrecognized/unpassed current continuity advisory')
   need(type(data['automatic_promotions'])is int and data['automatic_promotions']==0 and data['new_whole_binding_closures']==0,'Unexpected continuity authority')
   need(data['root_selected']==self.pin(self.selected_path),'Continuity advisory is not based on this exact selected revision')
   for key,stem in stems.items():
    ref=data[key];ext=r'\.json\.gz'if key=='complete_binding_supplement'else r'\.json'
    need(type(ref)is dict and set(ref)=={'path','bytes','sha256'}and re.fullmatch(re.escape(C+stem+'-v')+r'[1-9][0-9]*'+ext,ref['path']),'Wrong continuity role path: '+key)
    self.check(ref)
   self._continuity=data
  return self._continuity[role]['path']
 def path(self,p):
  need(type(p)is str and p and not Path(p).is_absolute() and '..'not in Path(p).parts and str(Path(p))==p,'Unsafe relative path')
  t=self.root/p;need(t.resolve().is_relative_to(self.root) and t.resolve()==t and not t.is_symlink(),'Escaped/symlinked path');return t
 def raw(self,p):return self.outputs[p]if p in self.outputs else self.path(p).read_bytes()
 def read(self,p):
  b=self.raw(p);return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 def pin(self,p):
  b=self.raw(p);return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 def check(self,ref):
  need(type(ref)is dict and {'path','bytes','sha256'}<=ref.keys(),'Malformed pin');need(type(ref['bytes'])is int and ref['bytes']>=0 and type(ref['sha256'])is str and re.fullmatch(r'[0-9a-f]{64}',ref['sha256']) and self.pin(ref['path'])=={k:ref[k]for k in ('path','bytes','sha256')},'Changed pin '+ref['path'])
 def write(self,p,v):
  need((p.startswith(H) and Path(p).parent==Path(H))or p=='atlas-deltas/theory396/checked-source-services-v1.json','Output outside admission serialization boundary')
  b=encode(v);need(len(b)<100000000,'Output too large')
  need(p not in self.outputs or self.outputs[p]==b,'Conflicting planned output')
  need(not self.path(p).exists() or self.path(p).read_bytes()==b,'Immutable output already differs: '+p)
  self.outputs[p]=b
 def apply(self,root_adjudicated=False):
  need(root_adjudicated,'Apply requires root adjudication')
  for p,b in self.outputs.items():need(not self.path(p).exists() or self.path(p).read_bytes()==b,'Output changed since plan')
  for p,b in self.outputs.items():
   target=self.path(p)
   if target.exists():continue
   target.parent.mkdir(parents=True,exist_ok=True)
   fd,tmp=tempfile.mkstemp(prefix='.'+target.name+'.',dir=target.parent)
   try:
    with os.fdopen(fd,'wb')as out:out.write(b);out.flush();os.fsync(out.fileno())
    os.link(tmp,target)
   finally:os.unlink(tmp)
 def summary(self):return dict(schema='Theory396AuthorizedInputPlan-v4',status='PREVIEW-ONLY',automatic_promotions=0,mathematics_inferred=False,outputs=[self.pin(p)for p in self.outputs],root_apply_required=True,selected_input=self.pin(self.selected_path),publication_decisions=self.pin(self.decisions_path),continuity_input_map=self.pin(self.continuity_inputs)if self.continuity_inputs else None)
def authority(j,label):need(j.get('root_adjudicated')is True and type(j.get('automatic_promotions'))is int and j['automatic_promotions']==0,label+' lacks root authority')
def selection(p):
 j=p.read(p.selected_path);authority(j,'Selection');rs=j['records'];need(len(rs)==74 and {r['ordinal']for r in rs}==set(range(1,75)) and len({r['id']for r in rs})==74,'Exactly74 unique scoped records required')
 for r in rs:need(r['record_kind']=='scoped-result'and r['root_adjudicated']is True and r['automatic_promotions']==0 and r['full_parent_closed']is False and not r.get('native_ports')and not r.get('semantic_executable'),'Unexpected authority or record kind')
 return rs
def decisions(p):
 j=p.read(p.decisions_path);authority(j,'Explicit publication decisions')
 need(type(j.get('new_checked_services'))is int and j['new_checked_services']==3,'Explicit three-service root decision required')
 need(type(j.get('first_work_number'))is int and j['first_work_number']==42135,'Explicit current first work number required')
 return j

def prepare_inputs(p):
 d=decisions(p);rows=selection(p);ids={r['id']for r in rows}
 groups=d['work_groups'];need(len(groups)==13 and sorted(g['number']for g in groups)==list(range(42135,42148)),'Work range differs')
 need(sorted(rid for g in groups for rid in g['record_ids'])==sorted(ids),'Every current record must belong to exactly one work')
 need(set(d['families'])==ids and set(d['families'].values())<=ids,'Invalid mathematical family quotient')
 coords=d['coordinates'];need(len(coords)==len({x[0]for x in coords})and all(len(x)==3 and x[1]in ids and isinstance(x[2],dict)and x[2]for x in coords),'Malformed coordinates')
 for ref in d['reviews']+d['lane_advisories']:p.check(ref)
 need(d['reviews']and d['lane_advisories'],'Fresh reviews required')
 p.pin(H+'mathematical-adjudication-v1.md')
 p.write(H+'reviewed-mathematics-freeze-v1.json',dict(schema='Theory396ReviewedMathematicsFreeze-v1',root_adjudicated=True,automatic_promotions=0,selected=p.pin(p.selected_path),reviews=d['reviews'],lane_advisories=d['lane_advisories'],root_derivations=p.pin(H+'mathematical-adjudication-v1.md'),root_decisions=p.pin(p.decisions_path)))
 p.write(H+'scoped-math-admission-v1.json',dict(schema='RootScopedMathematicsAdmission-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,status='ADMITTED-SCOPED-WITH-GUARDS',record_count=74,new_checked_services=3,new_native_rules=0,new_native_interfaces=0,new_whole_binding_closures=0,selected=p.pin(p.selected_path),root_mathematics=p.pin(H+'mathematical-adjudication-v1.md')))
 oldref=p.read('campaign-code/theory395/root/publication-contract-v1.json')['reviewed_record_qualifications'];p.check(oldref);old=p.read(oldref['path'])
 q={k:v for k,v in old.items()if k not in ['previous_revision','previous_qualifications','current_qualification_admission','current_selection']}
 q.update(campaign='Theory396',previous_qualifications=oldref,current_qualification_admission=p.pin(H+'mathematical-adjudication-v1.md'),current_selection=p.pin(p.selected_path))
 p.write(H+'reviewed-record-receiver-qualifications-v1.json',q)
 eff=d['effort_rows'];total=sum(Fraction(str(e['total']))for e in eff);protected=sum(Fraction(str(e['protected']))for e in eff)
 need(total>0 and protected/total>=Fraction(1,4),'Paper-to-execution floor unmet')
 for e in eff:
  need(0<=Fraction(str(e['protected']))<=Fraction(str(e['total'])),'Invalid effort row')
  if e['evidence']is not None:p.check(e['evidence'])
 p.write(H+'paper-execution-effort-v1.json',dict(schema='Theory396PaperExecutionEffort-v1',status='PASS',automatic_promotions=0,total_substantive_units=str(total),protected_implementation_units=str(protected),protected_fraction=str(protected/total),minimum='1/4',unit='Root retrospective normalized substantive research and implementation estimate; not measured elapsed time or independent samples.',rows=eff,root_decisions=p.pin(p.decisions_path),exclusions=['Reading or pinning alone','Administrative serialization','Unchanged replay','Duplicate producer or consumer effort','Companion receipts as independent families'],native_new_constructors=0,separately_callable_checkers=3,written_results_remain_separate=True))
 source=copy.deepcopy(d['source_context']);need(source['literal_source_actions']==46 and type(source['additional_source_followups']) is int and source['additional_source_followups']>=20 and source['inherited_supplemental_prefix']==20,'Source counts differ')
 source['paper_execution_effort_receipt']=H+'paper-execution-effort-v1.json'
 halo=d['halo'];need(set(halo['clients'])=={'classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'}and halo['hard_gates']==15 and halo['hard_gates_closed']==0,'Benchmark authority differs')
 p.write(H+'record-assembly-input-v1.json',dict(schema='Theory396RootRecordAssembly-v1',root_adjudicated=True,automatic_promotions=0,families=d['families'],work_groups=groups,source_context=source,halo=halo))
 p.write(H+'coordinate-specs-v1.json',dict(schema='Theory396CoordinateSpecifications-v1',root_adjudicated=True,automatic_promotions=0,coordinates=coords))
 p.write(H+'publication-contract-v1.json',dict(root_adjudicated=True,automatic_promotions=0,record_count=74,coordinate_count=len(coords),work_count=13,first_work_number=42135,new_checked_services=3,new_native_rules=0,new_native_interfaces=0,new_exact_local_discharges=0,current_historical_pending_records=245,scoped_math_admission=p.pin(H+'scoped-math-admission-v1.json'),reviewed_record_qualifications=p.pin(H+'reviewed-record-receiver-qualifications-v1.json'),mathematical_adjudication=p.pin(H+'mathematical-adjudication-v1.md'),coordinate_specification=p.pin(H+'coordinate-specs-v1.json')))

def prepare_continuity(p):
 rows=selection(p);byid={r['id']:r for r in rows};d=decisions(p);authority_note=d['continuity_authority']
 need(type(authority_note)is dict and set(authority_note)=={'path','bytes','sha256'} and re.fullmatch(re.escape(H+'continuity-authority-v')+r'[1-9][0-9]*\.md',authority_note['path']),'Explicit positive-version root continuity authority pin required')
 p.check(authority_note)
 v=p.read(p.continuity_path('validation'));need(v['status']=='PASS-ADVISORY' and v['whole_binding_closures']==0,'Continuity review has not passed')
 cov=p.read(p.continuity_path('complete_binding_supplement'));need(len(cov['rows'])==2290 and cov['current_selected']==p.pin(p.selected_path),'Coverage does not consume current selection')
 cov.update(root_adjudicated=True,adjudicated_by='root',previous_advisory=p.pin(p.continuity_path('complete_binding_supplement')),root_authority=authority_note,authority='Bounded receiver-local producer investigations under the root continuity note; scoped inputs do not close whole original predicates.')
 for r in cov['rows']:
  need(r['broader_parent_closed']is False and r['facet_closed']is False and r['automatic_promotions']==0,'Unadmitted whole closure')
  r.update(adjudicated_by='root',root_substantive_attempt_adjudication_required=False,prospective_attempt_accepted=True,root_attempt_authority='Root accepts this bounded producer investigation and explicit missing interface under the pinned continuity note. Literal original predicates remain pending.',root_mathematical_qualification=authority_note)
 p.write(H+'complete-receiver-coverage-v1.json',cov)
 res=p.read(p.continuity_path('residual_decisions'));need(set(res['residual_targets'])==set(byid),'Residual targets differ')
 res.update(root_adjudicated=True,adjudicated_by='root',root_adjudication_required=False,selected=p.pin(p.selected_path),previous_advisory=p.pin(p.continuity_path('residual_decisions')),root_authority=authority_note)
 for rid,t in res['residual_targets'].items():
  need(t['full_parent_closed']is False and not t.get('new_pending_records'),'Unexpected broad closure or separate questions');t['remaining_operand']=byid[rid]['remaining_operand'];t['next_action']=byid[rid]['next_exact_test']
 p.write(H+'root-residual-decisions-v1.json',res)
 hand=p.read(p.continuity_path('residual_handoff'));hand.update(root_adjudicated=True,adjudicated_by='root',root_adjudication_required=False,root_residual_decision=p.pin(H+'root-residual-decisions-v1.json'),previous_advisory=p.pin(p.continuity_path('residual_handoff')));p.write(H+'residual-handoff-v1.json',hand)
 life=p.read(p.continuity_path('local_debt_lifecycle'));need(len(life['new_completed_scoped_clauses'])==74,'Scoped clause count differs');life['new_completed_scoped_clause_records']=life['new_completed_scoped_clauses'];life['new_completed_scoped_clauses']=74
 life.update(adjudicated_by='root',root_adjudicated=True,root_adoption_required=False,root_mathematical_adjudication=p.pin(H+'mathematical-adjudication-v1.md'),previous_advisory=p.pin(p.continuity_path('local_debt_lifecycle')))
 old=p.read('campaign-code/theory395/root/local-debt-lifecycle-v1.json');need(life['completed_bindings']==old['completed_bindings'] and len(life['completed_bindings'])==94,'Historical completed inputs changed');p.write(H+'local-debt-lifecycle-v1.json',life)
 port=p.read(p.continuity_path('successor_test_portfolio'));need(len(port['tests'])==74,'Complete successor count differs');port.update(root_adjudicated=True,adjudicated_by='root',root_adoption_required=False,previous_advisory=p.pin(p.continuity_path('successor_test_portfolio')),current_root_qualified_records=p.pin(p.selected_path),root_continuity_decision=authority_note);p.write(H+'successor-test-portfolio-v1.json',port)
 p.write(H+'local-binding-completion-v1.json',dict(schema='Theory396RootLocalBindingCompletion-v1',adjudicated_by='root',root_adjudicated=True,automatic_promotions=0,broad_parents_pending=63,completed_bindings=[],evidence=[p.pin(H+'complete-receiver-coverage-v1.json'),p.pin(H+'mathematical-adjudication-v1.md'),authority_note],full_parent_closed=False,historical_contexts_preserved=5307,independent_binding_experiments=0,new_completed_inputs=94,new_whole_binding_closures=0,old_completed_inputs=94,prospective_binding_investigations=2290,reason='74 scoped clauses are inputs; all2290 registered whole predicates remain pending under the root continuity decision.',record_ids=[],remaining_broader_questions_retained=True,successor_operative_bindings=2290,successor_operative_facets=556))
 p.write(H+'input-versions-v1.json',dict(schema='Theory396RootInputVersions-v1',root_adjudicated=True,automatic_promotions=0,inputs={k:p.pin(p.selected_path if k=='selected_records'else H+stem+'-v1.json')for k,stem in ROLES.items()}))

def runtime_revision(p,runtime):
 schema=runtime['schema']
 if schema=='Theory396CandidateRuntimeAdmissionReview-v1':return
 need(schema=='Theory396CandidateRuntimeAdmissionReview-v2','Unknown runtime review schema')
 need(runtime['arithmetic_and_runtime_outputs_unchanged']is True,'Runtime revision changes arithmetic')
 oldref=runtime['previous_revision'];need(oldref['path']==D+'runtime-review/advisory-packet-v1.json','Unexpected runtime predecessor')
 p.check(oldref);old=p.read(oldref['path'])
 need(old['schema']=='Theory396CandidateRuntimeAdmissionReview-v1','Unexpected runtime predecessor schema')
 need(set(runtime)==set(old)|{'previous_revision','immutable_alias_qualification','replay_implementation','arithmetic_and_runtime_outputs_unchanged'},'Unexpected runtime revision fields')
 need(all(runtime[k]==v for k,v in old.items()if k not in ('schema','input_pins')),'Runtime revision changes original computation or authority')
 p.check(runtime['input_pins']);p.check(old['input_pins']);p.check(runtime['replay_implementation'])
 before=p.read(old['input_pins']['path']);after=p.read(runtime['input_pins']['path'])
 need(after['previous_revision']==old['input_pins'],'Runtime input revision predecessor differs')
 qualifications=runtime['immutable_alias_qualification']
 need(after['immutable_alias_qualification']==qualifications and len(qualifications)==2,'Runtime alias qualification count differs')
 mapping={'search-current.json':'theory395-search-current-v1.json','search-manual.md':'theory395-search-manual-v1.md'}
 need({r['live_path_at_execution']for r in qualifications}==set(mapping),'Unexpected runtime alias mapping')
 replacements={}
 for row in qualifications:
  ref=row['frozen_equivalent'];need(ref['path']==mapping[row['live_path_at_execution']]and ref['sha256']==row['executed_sha256'],'Runtime frozen snapshot differs')
  p.check(ref);replacements[row['live_path_at_execution']]=ref
 expected=[]
 for ref in before['pins']:
  if ref['path']in replacements:
   replacement=replacements[ref['path']];need(all(ref[k]==replacement[k]for k in ('bytes','sha256')),'Executed alias bytes differ from frozen equivalent');expected.append(replacement)
  else:expected.append(ref)
 need(after['pins']==expected and after['candidate_count']==before['candidate_count']and after['inherited_service_count']==before['inherited_service_count'],'Runtime input pin migration differs')
 for ref in after['pins']:p.check(ref)

CURRENT_SERVICE_AUTHORITY='Root-adjudicated separately callable checked instance on the declared receiver and guards; not native composition or whole-parent completion.'
def checked_publication_metadata(p,d,reg,old):
 metadata=d['checked_service_publication_metadata'];authorities=d['checked_service_authorities']
 expected=dict(inherited_services=192,new_services=3,previous_registry=p.pin('atlas-deltas/theory395/checked-source-services-v1.json'),root_admission_pending=False,runtime_review_only=False,root_adjudicated=True,current_admission_status='ADMITTED-CHECKED-INSTANCES')
 need(type(metadata)is dict and metadata==expected and set(metadata)==set(expected),'Explicit current checked-service metadata differs')
 need(type(metadata['inherited_services'])is int and type(metadata['new_services'])is int and metadata['root_admission_pending']is False and metadata['runtime_review_only']is False and metadata['root_adjudicated']is True,'Checked-service metadata types differ')
 ids={r['id']for r in reg['services'][192:]}
 need(type(authorities)is dict and set(authorities)==ids and len(ids)==3 and all(v==CURRENT_SERVICE_AUTHORITY for v in authorities.values()),'Explicit current checked-service authority mapping differs')
 before=copy.deepcopy(reg['services'])
 for row in reg['services'][192:]:row['authority']=authorities[row['id']]
 need(reg['services'][:192]==old['services'] and all(after==dict(prior,authority=authorities[prior['id']])for prior,after in zip(before[192:],reg['services'][192:])),'Unexpected checked row change')
 reg.update(metadata,current_authority_decision=p.pin(p.decisions_path))

def prepare_checked_services(p):
 d=decisions(p);selection(p);review_ref=d['runtime_review']
 need(type(review_ref)is dict and set(review_ref)=={'path','bytes','sha256'} and re.fullmatch(re.escape(D+'runtime-review/advisory-packet-v')+r'[1-9][0-9]*\.json',review_ref['path']),'Explicit exact runtime review required')
 p.check(review_ref);runtime=p.read(review_ref['path'])
 runtime_revision(p,runtime)
 need(runtime['status']=='PASS' and type(runtime['automatic_promotions'])is int and runtime['automatic_promotions']==0,'Runtime review differs')
 need(runtime['public_admission_performed']is False and runtime['registry_mutated']is False and runtime['admitted_native_ports']==0,'Prospective runtime authority differs')
 ref=runtime['proposed_service_registry'];p.check(ref)
 need(re.fullmatch(re.escape(D+'runtime-review/proposed-service-registry-v')+r'[1-9][0-9]*\.json',ref['path']),'Wrong candidate registry path')
 contracts_ref=runtime['reviewed_contracts'];p.check(contracts_ref)
 need(contracts_ref['path']==H+'candidate-service-contracts-v3.json','Runtime must review the corrected version3 contracts')
 reg=p.read(ref['path']);old=p.read('atlas-deltas/theory395/checked-source-services-v1.json')
 need(runtime['inherited_service_count']==192 and runtime['proposed_service_count']==195 and len(old['services'])==192 and reg['services'][:192]==old['services'] and len(reg['services'])==195 and len({x['id']for x in reg['services']})==195,'Checked service prefix/count differs')
 for service in reg['services']:
  need(type(service['automatic_promotions'])is int and service['automatic_promotions']==0 and service['native_source_port']is False,'Unexpected checked service authority')
  for evidence in [service['implementation'],*service['dependencies'],*service['evidence']]:p.check(evidence)
 checked_publication_metadata(p,d,reg,old)
 reg.update(schema='CheckedSourceServiceRegistry-v2',root_adjudicated=True,candidate_registry=ref);regpath='atlas-deltas/theory396/checked-source-services-v1.json';p.write(regpath,reg)
 p.write(H+'checked-service-admission-v1.json',dict(schema='CheckedSourceServiceAdmission-v1',adjudicated_by='root',automatic_promotions=0,status='ADMITTED-CHECKED-INSTANCES',registry=p.pin(regpath),runtime_validation=review_ref,new_native_ports=0,decisions=[dict(id=r['id'],record_sha256=sha256(canonical(r)).hexdigest(),authority='Inherited exact checked contract'if i<192 else'Receiver-local separately callable checker; source guards and original-receiver limitations retained; no native composition.',full_parent_closed=False,native_ports=0)for i,r in enumerate(reg['services'])]))

def prepare_source_growth(p):
 d=decisions(p);rows=selection(p);byord={r['ordinal']:r for r in rows}
 oldp=p.read('campaign-code/theory395/root/successor-test-portfolio-v1.json');newp=p.read(H+'successor-test-portfolio-v1.json');p.check(oldp['source_followups']);p.check(newp['source_followups']);oldsrc=p.read(oldp['source_followups']['path']);newsrc=p.read(newp['source_followups']['path'])
 need(newsrc['source_actions']==oldsrc['source_actions']and len(newsrc['source_actions'])==46 and newsrc['additional_source_followups'][:20]==oldsrc['additional_source_followups']and len(oldsrc['additional_source_followups'])==20 and len(newsrc['additional_source_followups'])==d['source_context']['additional_source_followups'],'Source conservation differs')
 newids={r['id']for r in newsrc['additional_source_followups'][20:]};need(len({r['id']for r in newsrc['additional_source_followups']})==len(newsrc['additional_source_followups']),'Duplicate supplemental source ID');need(set(d['source_growth_records'])==newids,'Explicit source growth decisions differ');need(all(type(n)is int and n in byord for n in d['source_growth_records'].values()),'Invalid explicit source record ordinal')
 accepted=[]
 for sid,n in d['source_growth_records'].items():
  r=byord[n];matches=[t for t in newp['tests']if t['ordinal']==n];need(len(matches)==1,'Source successor missing');t=matches[0]
  accepted.append(dict(id=sid,record_id=r['id'],successor_test_id=t['id'],evidence=[p.pin(H+'mathematical-adjudication-v1.md'),*r['evidence']]))
 p.write(H+'source-growth-admission-v1.json',dict(schema='Theory396RootSourceGrowthAdmission-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,old_sources=oldp['source_followups'],new_sources=newp['source_followups'],accepted=accepted,reason=d['source_growth_reason']))

def prepare_services(p):
 prepare_checked_services(p);prepare_source_growth(p)

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('stage',choices=['inputs','continuity','checked-services','source-growth','services','all']);ap.add_argument('--decisions',default=DECISIONS,help='Exact current root publication-decision revision');ap.add_argument('--selection',required=True,help='Exact current root-selected input revision');ap.add_argument('--continuity-inputs',help='Exact sealed continuity advisory packet with role pins');ap.add_argument('--apply',action='store_true');ap.add_argument('--root-adjudicated',action='store_true');a=ap.parse_args();need(not a.apply or a.root_adjudicated,'--apply requires --root-adjudicated');p=Plan(selection_path=a.selection,continuity_inputs=a.continuity_inputs,decisions_path=a.decisions)
 for name in (['inputs','continuity','services']if a.stage=='all'else[a.stage]):globals()['prepare_'+name.replace('-','_')](p)
 out=p.summary()
 if a.apply:p.apply(a.root_adjudicated);out.update(status='ROOT-AUTHORIZED-INPUTS-INSTALLED',root_apply_required=False)
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
