#!/usr/bin/env python3
"""Serialize explicit Theory422 root decisions against the fresh actual capture.
Preview is read-only, root alone applies. The Theory417 predecessor serializer and every historical input remain immutable.

No mathematical claims are generated from prior campaigns or candidate titles.
The existing root decision document supplies every work group, coordinate,
family, source/halo interpretation and effort estimate. The continuity stage
adopts the independently assembled current view under root's explicit note.
"""
from __future__ import annotations
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from functools import cached_property
import argparse,copy,gzip,json,os,re,tempfile,sys
sys.path.insert(0,str(next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())/"campaign-code/theory422/publication-engineering"))
from whole_binding_closure_v1 import validate_admission, validate_lifecycle, validate_residuals, pairs
from local_binding_review_preflight_v1 import validate_selected_binding_review
from publication_live_dependencies_v2 import validate_live_operator_dependencies
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
D='campaign-code/theory422/';H=D+'root/';C=D+'review-continuity/';E=D+'publication-engineering/'
sys.path.insert(0,str(ROOT/D/'publication-prep'))
from campaign_context_v2 import execution_scope_path, load_support, load_capture
from publication_evidence_v2 import ADOPTION,load_adoption,service_contract_bridge,runtime_publication_view
CAP=100_000_000
DECISIONS=H+'publication-decisions-v1.json'
ROLES={'selected_records':'selected-records-input','residual_decisions':'root-residual-decisions','residual_handoff':'residual-handoff','reviewed_mathematics':'reviewed-mathematics-freeze','local_debt_lifecycle':'local-debt-lifecycle','record_assembly':'record-assembly-input','successor_portfolio':'successor-test-portfolio'}
def need(ok,message):
 if not ok:raise ValueError(message)
def encode(v):return(json.dumps(v,sort_keys=True,indent=2,ensure_ascii=False,allow_nan=False)+'\n').encode()
def canonical(v):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()
class Plan:
 def __init__(self,root=ROOT,selection_path=H+'selected-records-input-v2.json',continuity_inputs=None,decisions_path=DECISIONS):
  self.root=Path(root).resolve();self.outputs={};self.serializations={};self.selected_path=selection_path;self.continuity_inputs=continuity_inputs;self._continuity=None;self.decisions_path=decisions_path
  need(type(decisions_path)is str and re.fullmatch(re.escape(H+'publication-decisions-v')+r'[1-9][0-9]*\.json',decisions_path),'Explicit root publication-decision revision required')
  match=re.fullmatch(re.escape(H+'selected-records-input-v')+r'([1-9][0-9]*)\.json',selection_path)
  need(match is not None and int(match[1])>=1,'Explicit current root selection must be positive integer version')
 @cached_property
 def capture_ref(self):
  support=load_support(self.root)
  self.check(support['capture'])
  return support['capture']
 @cached_property
 def capture(self):
  c=load_capture(self.root)
  need((c['campaign'],c['previous_campaign'],c['successor_campaign'])==(422,421,423),'Wrong captured campaign succession')
  need(type(c['automatic_promotions'])is int and c['automatic_promotions']==0,'Capture promotion boundary')
  for key in ('checked_service_prefix','previous_publication','previous_work_manifest','actual_predecessor_closure','current_search','current_manual'):
   self.check(c[key])
  for ref in c['predecessor_root_inputs'].values():self.check(ref)
  roles=self.read(c['inputs']['current_root_roles']['path']);self.check(c['inputs']['current_root_roles'])
  need(roles['inputs']==c['predecessor_root_inputs'],'Captured predecessor role map differs')
  need(len(self.read(c['checked_service_prefix']['path'])['services'])==c['previous_checked_service_count'],'Captured service count differs')
  works=self.read(c['previous_work_manifest']['path'])['works']
  need(max(int(re.fullmatch(r'work-([0-9]+)\.md',r['path'])[1])for r in works)+1==c['first_work_number'],'Captured work boundary differs')
  return c
 def prior(self,role):
  ref=self.capture['predecessor_root_inputs'][role];self.check(ref);return self.read(ref['path'])
 @cached_property
 def predecessor_validation(self):
  closure=self.read(self.capture['actual_predecessor_closure']['path']);self.check(closure['validation']);return self.read(closure['validation']['path'])
 @cached_property
 def previous_contract(self):
  ref=self.predecessor_validation['publication_contract'];self.check(ref);return self.read(ref['path'])
 @cached_property
 def hard_gates(self):
  ref=self.predecessor_validation['halo'];self.check(ref);halo=self.read(ref['path']);need(halo['hard_gates_closed']==0,'Standing gate requires separately reviewed policy');return halo['hard_gates']
 @cached_property
 def binding_admission(self):
  d=self.read(self.decisions_path);scope=self.read(execution_scope_path(self.root))
  return validate_admission(d,self.pin(self.selected_path),scope['operative_binding_view'],self.read,self.check)
 def math_ref(self):
  ref=self.read(self.decisions_path)['mathematical_adjudication']
  need(type(ref)is dict and re.fullmatch(re.escape(H+'mathematical-adjudication-v')+r'[1-9][0-9]*\.md',ref['path']),'Exact versioned root mathematics required');self.check(ref);return ref
 def continuity_path(self,role):
  stems={'validation':'validation','complete_binding_supplement':'complete-binding-supplement','residual_decisions':'residual-decisions-advisory','residual_handoff':'residual-handoff-advisory','local_debt_lifecycle':'local-debt-lifecycle-advisory','successor_test_portfolio':'successor-test-portfolio','current_parent_passes':'parent-substantive-passes','source_followups':'source-followups','source_action_addenda':'source-action-addenda','successor_preservation':'successor-preservation'}
  need(role in stems,'Unknown continuity input role')
  if self._continuity is None:
   need(type(self.continuity_inputs)is str and re.fullmatch(re.escape(C+'advisory-packet-v')+r'[1-9][0-9]*\.json',self.continuity_inputs),'Explicit continuity advisory version map required')
   data=self.read(self.continuity_inputs)
   need(data['schema']in ('Theory422ContinuityFinalAdvisory-v1','Theory422ContinuityFinalAdvisory-v2','Theory422ContinuityFinalAdvisory-v3')and data['status']=='PASS-ADVISORY','Unrecognized/unpassed current continuity advisory')
   need(type(data['automatic_promotions'])is int and data['automatic_promotions']==0 and data['new_whole_binding_closures']==self.read(self.decisions_path)['new_whole_binding_closures'],'Unexpected continuity authority')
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
  # One literal, already reviewed source pin occurs in the sealed trajectory.
  # This does not extend raw/read/write or admit any other external spelling.
  if p=='/home/ogi-agent/github/poly-assist/sources/arxiv/2609.33491/source/sections/monodromy.tex':
   target=Path(p)
   need(target.resolve()==target and not target.is_symlink() and target.is_file(),'Escaped/symlinked frozen source33491')
   b=target.read_bytes();ref=dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
   need(ref==dict(path=p,bytes=9875,sha256='663d7618adb54810cc6f7d960c4d461db27976be36cea5d2e1b515bf05d634b8'),'Changed frozen source33491')
   return ref
  b=self.raw(p);return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 def check(self,ref):
  if type(ref)is dict and type(ref.get('path'))is str and ref['path'].startswith('../poly-assist/sources/'):
   suffix=ref['path'][len('../poly-assist/'):]
   need('..'not in Path(suffix).parts and str(Path(suffix))==suffix,'Unsafe corpus evidence path')
   mirror=self.root.parent/'poly-assist';target=mirror/suffix
   need(target.resolve()==target and target.resolve().is_relative_to(mirror) and not target.is_symlink(),'Escaped/symlinked corpus evidence')
   raw=target.read_bytes();need(type(ref.get('bytes'))is int and dict(path=ref['path'],bytes=len(raw),sha256=sha256(raw).hexdigest())=={k:ref[k]for k in ('path','bytes','sha256')},'Changed read-only corpus evidence pin')
   return
  need(type(ref)is dict and {'path','bytes','sha256'}<=ref.keys(),'Malformed pin');need(type(ref['bytes'])is int and ref['bytes']>=0 and type(ref['sha256'])is str and re.fullmatch(r'[0-9a-f]{64}',ref['sha256']) and self.pin(ref['path'])=={k:ref[k]for k in ('path','bytes','sha256')},'Changed pin '+ref['path'])
 def write(self,p,v):
  need((p.startswith(H) and Path(p).parent==Path(H))or p=='atlas-deltas/theory422/checked-source-services-v1.json','Output outside admission serialization boundary')
  b,codec=bounded_json(v,compact=p==H+'complete-receiver-coverage-v1.json.gz',compress=p.endswith('.gz'));self.serializations[p]=codec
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
 def summary(self):return dict(schema='Theory422AuthorizedInputPlan-v1',status='PREVIEW-ONLY',automatic_promotions=0,mathematics_inferred=False,outputs=[self.pin(p)for p in self.outputs],serializations=self.serializations,capture=self.capture_ref,repository_commit=self.capture['repository_commit'],inherited_counts=self.capture['counts'],inherited_services=self.capture['previous_checked_service_count'],root_apply_required=True,selected_input=self.pin(self.selected_path),publication_decisions=self.pin(self.decisions_path),continuity_input_map=self.pin(self.continuity_inputs)if self.continuity_inputs else None)
def authority(j,label):need(j.get('root_adjudicated')is True and type(j.get('automatic_promotions'))is int and j['automatic_promotions']==0,label+' lacks root authority')
def bounded_json(value,compact=False,cap=CAP,compress=False):
 decoded=(canonical(value)+b'\n')if compact else encode(value)
 need(len(decoded)<512_000_000,'Decoded JSON cap exceeded; use a separately reviewed lossless sharded representation')
 need(json.loads(decoded)==value,'JSON codec changed parsed values')
 raw=gzip.compress(decoded,compresslevel=9,mtime=0)if compress else decoded
 need(len(raw)<cap,'Stored output must be strictly below the individual decimal 100 MB cap')
 need(not compress or gzip.decompress(raw)==decoded,'Gzip changed exact decoded bytes')
 return raw,dict(codec='gzip-canonical-json'if compress else('compact-json'if compact else'pretty-json'),bytes=len(raw),decoded_bytes=len(decoded),decoded_sha256=sha256(decoded).hexdigest(),parsed_value_equality=True,exact_decoded_bytes_preserved=True,decimal_byte_cap=cap)

def decisions(p):
 j=p.read(p.decisions_path);authority(j,'Explicit publication decisions')
 load_adoption(p.read,p.pin);need(j['publication_evidence_adoption']==p.pin(ADOPTION),'Root decisions must explicitly adopt exact publication evidence')
 need(j['schema']=='Theory422PublicationDecisions-v1','Wrong current decision schema')
 need(j['predecessor_capture']==p.capture_ref,'Explicit decisions name another predecessor capture')
 for key in ('record_count','new_checked_services','successor_test_count'):
  need(type(j[key])is int and j[key]>=0,'Invalid explicit root count: '+key)
 need(j['record_count']>0 and j['successor_test_count']>0,'Empty campaign requires a separately reviewed policy')
 need(type(j['first_work_number'])is int and j['first_work_number']==p.capture['first_work_number'],'First work differs from actual capture')
 from native_admission_v5 import validate_native
 native=validate_native(j,p.read,p.pin)
 adoption=load_adoption(p.read,p.pin)
 need(j.get('native_composition_admission')==adoption.get('native_composition_admission'),'Native decisions/evidence admission mismatch')
 p.binding_admission
 validate_selected_binding_review(p,j)
 validate_live_operator_dependencies(p)
 return j

def selection(p):
 j=p.read(p.selected_path);authority(j,'Selection');rs=j['records'];count=decisions(p)['record_count']
 need(len(rs)==count and all(type(r['ordinal'])is int for r in rs)and {r['ordinal']for r in rs}==set(range(1,count+1))and len({r['id']for r in rs})==count,'Explicit record count/identities/ordinals differ')
 for r in rs:
  need(r['record_kind']=='scoped-result'and r['root_adjudicated']is True and type(r['automatic_promotions'])is int and r['automatic_promotions']==0 and r['full_parent_closed']is False and type(r.get('native_ports'))is int and r['native_ports']==0 and not r.get('semantic_executable'),'Unexpected authority or record kind')
 return rs

def prepare_inputs(p):
 d=decisions(p);rows=selection(p);ids={r['id']for r in rows}
 groups=d['work_groups'];first=p.capture['first_work_number'];need(groups and all(type(g['number'])is int and g['record_ids']for g in groups)and sorted(g['number']for g in groups)==list(range(first,first+len(groups))),'Work range differs')
 need(sorted(rid for g in groups for rid in g['record_ids'])==sorted(ids),'Every current record must belong to exactly one work')
 need(set(d['families'])==ids and set(d['families'].values())<=ids,'Invalid mathematical family quotient')
 coords=d['coordinates'];need(len(coords)==len({x[0]for x in coords})and all(len(x)==3 and x[1]in ids and isinstance(x[2],dict)and x[2]for x in coords),'Malformed coordinates')
 for ref in d['reviews']+d['lane_advisories']:p.check(ref)
 need(d['reviews']and d['lane_advisories'],'Fresh reviews required')
 p.math_ref()
 p.write(H+'reviewed-mathematics-freeze-v1.json',dict(schema='Theory422ReviewedMathematicsFreeze-v1',root_adjudicated=True,automatic_promotions=0,selected=p.pin(p.selected_path),reviews=d['reviews'],lane_advisories=d['lane_advisories'],root_derivations=p.math_ref(),root_decisions=p.pin(p.decisions_path)))
 p.write(H+'scoped-math-admission-v1.json',dict(schema='RootScopedMathematicsAdmission-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,status='ADMITTED-SCOPED-WITH-GUARDS',record_count=len(rows),new_checked_services=d['new_checked_services'],new_native_rules=0,new_native_interfaces=0,new_whole_binding_closures=d['new_whole_binding_closures'],binding_completion_admission=d.get('binding_completion_admission'),selected=p.pin(p.selected_path),root_mathematics=p.math_ref()))
 previous_search=p.read(p.capture['current_search']['path'])
 oldref=previous_search['reviewed_frontier']['current_receiver_qualifications'];p.check(oldref);old=p.read(oldref['path'])
 need(old['root_adjudicated']is True and old['adjudicated_by']=='root'and type(old['automatic_promotions'])is int and old['automatic_promotions']==0,'Captured operative predecessor qualifications lack root admission')
 q={k:v for k,v in old.items()if k not in ['previous_revision','previous_qualifications','current_qualification_admission','current_selection']}
 q.update(campaign='Theory422',previous_qualifications=oldref,current_qualification_admission=p.math_ref(),current_selection=p.pin(p.selected_path))
 extra_ref=d.get('historical_qualification_admission')
 if extra_ref is not None:
  need(type(extra_ref)is dict and set(extra_ref)=={'path','bytes','sha256'} and re.fullmatch(re.escape(H+'historical-qualification-admission-v')+r'[1-9][0-9]*\.json',extra_ref['path']),'Exact optional historical qualification admission required')
  p.check(extra_ref);extra_path=extra_ref['path']
  extra=p.read(extra_path);authority(extra,'Additional historical qualifications')
  need(type(extra['qualifications'])is list and extra['qualifications'],'Empty qualification extension')
  known={x['record_id']for x in q['qualifications']}
  for item in extra['qualifications']:
   prior_item=next((r for r in q['qualifications'] if r['record_id']==item['record_id']),None)
   if prior_item is not None: validate_cumulative_qualification(prior_item,item,p.read,p.check)
   authority(item,'Historical qualification');need(item['native_execution']is False,'Erratum cannot add native authority')
   for evidence in item['evidence']:p.check(evidence)
   historical=p.read(item['historical_record_manifest']['path']);p.check(item['historical_record_manifest'])
   original=next(r for r in historical['records']if r['id']==item['record_id'])
   need(sha256(json.dumps(original,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()==item['historical_record_sha256'],'Wrong historical record hash')
   if prior_item is None:q['qualifications'].append(item)
   else:q['qualifications'][q['qualifications'].index(prior_item)]=item
   known.add(item['record_id'])
  q['additional_current_qualification_admission']=p.pin(extra_path)
 p.write(H+'reviewed-record-receiver-qualifications-v1.json',q)
 eff=d['effort_rows'];total=sum(Fraction(str(e['total']))for e in eff);protected=sum(Fraction(str(e['protected']))for e in eff)
 need(total>0 and protected/total>=Fraction(1,4),'Paper-to-execution floor unmet')
 for e in eff:
  need(0<=Fraction(str(e['protected']))<=Fraction(str(e['total'])),'Invalid effort row')
  if e['evidence']is not None:p.check(e['evidence'])
 p.write(H+'paper-execution-effort-v1.json',dict(schema='Theory422PaperExecutionEffort-v1',status='PASS',automatic_promotions=0,total_substantive_units=str(total),protected_implementation_units=str(protected),protected_fraction=str(protected/total),minimum='1/4',unit='Estimated substantive agent-minutes in a common unit; retrospective estimates, not normalized task units, measured elapsed time or independent samples.',rows=eff,root_decisions=p.pin(p.decisions_path),exclusions=['Reading or pinning alone','Administrative serialization','Unchanged replay','Duplicate producer or consumer effort','Companion receipts as independent families'],native_new_constructors=d['new_native_rules'],separately_callable_checkers=d['new_checked_services'],written_results_remain_separate=True))
 source=copy.deepcopy(d['source_context']);need(source['literal_source_actions']==p.capture['counts']['source_actions'] and type(source['additional_source_followups']) is int and source['additional_source_followups']>=p.capture['counts']['additional_source_followups'] and source['inherited_supplemental_prefix']==p.capture['counts']['additional_source_followups'],'Source counts differ')
 source['paper_execution_effort_receipt']=H+'paper-execution-effort-v1.json'
 halo=d['halo'];need(set(halo['clients'])=={'classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'}and halo['hard_gates']==p.hard_gates and halo['hard_gates_closed']==0,'Benchmark authority differs')
 p.write(H+'record-assembly-input-v1.json',dict(schema='Theory422RootRecordAssembly-v1',root_adjudicated=True,automatic_promotions=0,families=d['families'],work_groups=groups,source_context=source,halo=halo))
 p.write(H+'coordinate-specs-v1.json',dict(schema='Theory422CoordinateSpecifications-v1',root_adjudicated=True,automatic_promotions=0,coordinates=coords))
 p.write(H+'publication-contract-v1.json',dict(root_adjudicated=True,automatic_promotions=0,record_count=len(rows),coordinate_count=len(coords),work_count=len(groups),first_work_number=first,new_checked_services=d['new_checked_services'],new_native_rules=d['new_native_rules'],new_native_interfaces=d['new_native_interfaces'],**({'native_composition_admission':d['native_composition_admission']}if d['new_native_rules']or d['new_native_interfaces']else{}),new_exact_local_discharges=d['new_exact_local_discharges'],new_whole_binding_closures=d['new_whole_binding_closures'],binding_completion_admission=d.get('binding_completion_admission'),root_publication_decisions=p.pin(p.decisions_path),publication_evidence_adoption=p.pin(ADOPTION),current_historical_pending_records=p.read(p.capture['previous_publication']['path'])['cumulative_pending'],scoped_math_admission=p.pin(H+'scoped-math-admission-v1.json'),reviewed_record_qualifications=p.pin(H+'reviewed-record-receiver-qualifications-v1.json'),mathematical_adjudication=p.math_ref(),coordinate_specification=p.pin(H+'coordinate-specs-v1.json')))

def validate_cumulative_qualification(prior,item,read=None,check=None):
 """Explicit current projection; immutable prior record and every guard retained."""
 need(item.get('previous_qualification')==prior,'Cumulative qualification must retain complete prior object')
 need(item.get('previous_qualification_sha256')==sha256(canonical(prior)).hexdigest(),'Cumulative qualification prior digest differs')
 need(item.get('qualification_revision_reason')and item.get('qualification_precedence'),'Explicit mathematical amendment and precedence required')
 for field in ('record_id','historical_record_sha256','historical_record_manifest','native_execution','automatic_promotions','root_adjudicated','adjudicated_by'):
  need(item.get(field)==prior.get(field),'Cumulative qualification changed identity/authority: '+field)
 need(item['current_statement'].startswith(prior['current_statement']+' '),'Prior current statement must be retained as prefix')
 for field in ('current_guards','evidence'):
  need(item[field][:len(prior[field])]==prior[field],'Prior guards/evidence prefix changed: '+field)
 need(len(item['current_guards'])>len(prior['current_guards']),'Cumulative qualification needs new guard')
 projected_fields=set()
 projection=item.get('current_receiver_projection')
 if projection is not None:
  need(read is not None and check is not None,'Explicit current projection requires pinned reader')
  need(projection['automatic_promotions']==0 and projection['root_admission_required']is False and projection['root_adjudicated']is True,'Projection requires explicit root admission')
  ref=projection['selected_record'];check(ref['manifest']);selected=read(ref['manifest']['path'])
  need(selected['root_adjudicated']is True and selected['automatic_promotions']==0,'Current selected root authority required')
  match=re.fullmatch(r'/records/([0-9]+)',ref['json_pointer']);need(match is not None,'Exact selected record pointer required')
  row=selected['records'][int(match[1])];need(row['id']==projection['record_id']and row['root_adjudicated']is True,'Current selected identity/authority')
  for field,source in [('current_actual_receiver','actual_receiver'),('current_remaining_operand','remaining_operand'),('current_next_exact_test','next_exact_test')]:
   need(item[field]==row[source],'Current qualification is not exact selected field: '+field);projected_fields.add(field)
  need(item['current_statement']==prior['current_statement']+' Current Theory422 successor qualification: '+row['statement'],'Exact current statement append required')
  chain=projection['ancestor_chain'];need(chain and chain[0]==ref,'Explicit current-to-historical ancestry required')
  cursor=row
  for link in chain[1:]:
   need(cursor.get('current_receiver_ref')==link,'Receiver ancestry link differs');check(link['manifest']);packet=read(link['manifest']['path']);cursor=packet
   for key in link['json_pointer'].strip('/').split('/'):cursor=cursor[int(key)]if type(cursor)is list else cursor[key]
  need(cursor['id']==prior['record_id']and sha256(canonical(cursor)).hexdigest()==prior['historical_record_sha256'],'Ancestry does not terminate at the exact original historical row')
  for field in ('qualification_revision_reason','qualification_precedence'):
   if field in prior:need(item[field].startswith(prior[field]+' '),'Prior explicit qualification reason/precedence prefix changed')
  projected_fields|={'current_receiver_projection','qualification_revision_reason','qualification_precedence'}
 for key,value in prior.items():
  if key not in {'current_statement','current_guards','evidence','previous_qualification','previous_qualification_sha256'}|projected_fields:
   need(item.get(key)==value,'Unrelated prior qualification field changed: '+key)
 return True

def prepare_continuity(p):
 rows=selection(p);byid={r['id']:r for r in rows};d=decisions(p);authority_note=d['continuity_authority']
 need(type(authority_note)is dict and set(authority_note)=={'path','bytes','sha256'} and re.fullmatch(re.escape(H+'continuity-authority-v')+r'[1-9][0-9]*\.md',authority_note['path']),'Explicit positive-version root continuity authority pin required')
 p.check(authority_note)
 v=p.read(p.continuity_path('validation'));need(v['status']=='PASS-ADVISORY' and v['whole_binding_closures']==d['new_whole_binding_closures'],'Continuity review has not passed')
 cov=p.read(p.continuity_path('complete_binding_supplement'));need(len(cov['rows'])==p.capture['counts']['bindings'] and cov['current_selected']==p.pin(p.selected_path),'Coverage does not consume current selection')
 admission=p.binding_admission;closed=pairs(admission['completed_bindings'],'Admitted closures')if admission else set()
 opening_view=p.read(p.read(execution_scope_path(p.root))['operative_binding_view']['path']);opening_pairs=pairs(opening_view['operative_pairs'],'Opening operative',False)
 need(len(opening_pairs)==p.capture['counts']['bindings'],'Opening capture count differs')
 need(pairs(cov['rows'],'Complete current coverage')==opening_pairs,'Complete coverage exact pair partition differs')
 # Occurrence indices in old parent records are local labels. The shared
 # coverage index is the global position in the merged immutable inventory.
 from compact_questions_v1 import context_inventory
 from collections import defaultdict
 context_positions=defaultdict(set)
 for index,context in enumerate(context_inventory(p.read(execution_scope_path(p.root)))['contexts']):
  context_positions[(context['commitment_id'],context['facet_id'])].add(index)
 for row in cov['rows']:
  indices=row['all_context_indices']
  need(len(indices)==len(set(indices)) and set(indices)==context_positions[(row['commitment_id'],row['facet_id'])],'Coverage global context indices differ: '+row['commitment_id']+'/'+row['facet_id'])
 cov.update(root_adjudicated=True,root_adoption_required=False,adjudicated_by='root',previous_advisory=p.pin(p.continuity_path('complete_binding_supplement')),root_authority=authority_note,authority='All opening receiver investigations retained. Only explicit independently reviewed exact literal completions may leave the successor pending partition; broad parents remain open.')
 for r in cov['rows']:
  need(r['broader_parent_closed']is False and r['facet_closed']is ((r['commitment_id'],r['facet_id'])in closed) and r['automatic_promotions']==0,'Unadmitted whole closure')
  r.update(adjudicated_by='root',root_substantive_attempt_adjudication_required=False,prospective_attempt_accepted=True,root_attempt_authority=('Root accepts the explicit independently reviewed completion of this exact literal local predicate; broader parent remains pending.'if(r['commitment_id'],r['facet_id'])in closed else'Root accepts this bounded producer investigation and explicit missing interface under the pinned continuity note. Literal original predicate remains pending.'),root_mathematical_qualification=authority_note)
 p.write(H+'complete-receiver-coverage-v1.json.gz',cov)
 res=p.read(p.continuity_path('residual_decisions'));need(set(res['residual_targets'])==set(byid),'Residual targets differ')
 res.update(root_adjudicated=True,adjudicated_by='root',root_adjudication_required=False,selected=p.pin(p.selected_path),previous_advisory=p.pin(p.continuity_path('residual_decisions')),root_authority=authority_note)
 for rid,t in res['residual_targets'].items():
  need(t['full_parent_closed']is False and not t.get('new_pending_records'),'Unexpected broad closure or separate questions');t['remaining_operand']=byid[rid]['remaining_operand'];t['next_action']=byid[rid]['next_exact_test']
 remaining=validate_residuals(res,opening_pairs,closed)
 p.write(H+'root-residual-decisions-v1.json',res)
 hand=p.read(p.continuity_path('residual_handoff'));hand.update(root_adjudicated=True,adjudicated_by='root',root_adjudication_required=False,root_residual_decision=p.pin(H+'root-residual-decisions-v1.json'),previous_advisory=p.pin(p.continuity_path('residual_handoff')));p.write(H+'residual-handoff-v1.json',hand)
 life=p.read(p.continuity_path('local_debt_lifecycle'));need(len(life['new_completed_scoped_clauses'])==len(rows),'Scoped clause count differs');life['new_completed_scoped_clause_records']=life['new_completed_scoped_clauses'];life['new_completed_scoped_clauses']=len(rows)
 life.update(adjudicated_by='root',root_adjudicated=True,root_adoption_required=False,root_mathematical_adjudication=p.math_ref(),previous_advisory=p.pin(p.continuity_path('local_debt_lifecycle')))
 old=p.prior('local_debt_lifecycle');need(len(old['completed_bindings'])==p.capture['counts']['completed_inputs'],'Historical completed inputs changed')
 validate_lifecycle(old['completed_bindings'],life['completed_bindings'],admission)
 p.write(H+'local-debt-lifecycle-v1.json',life)
 port=p.read(p.continuity_path('successor_test_portfolio'));need(len(port['tests'])==d['successor_test_count'],'Complete successor count differs');port.update(root_adjudicated=True,adjudicated_by='root',root_adoption_required=False,previous_advisory=p.pin(p.continuity_path('successor_test_portfolio')),current_root_qualified_records=p.pin(p.selected_path),root_continuity_decision=authority_note);p.write(H+'successor-test-portfolio-v1.json',port)
 completed=[]if admission is None else admission['completed_bindings']
 p.write(H+'local-binding-completion-v1.json',dict(schema='Theory422RootLocalBindingCompletion-v2',adjudicated_by='root',root_adjudicated=True,automatic_promotions=0,broad_parents_pending=p.capture['counts']['parents'],completed_bindings=completed,evidence=[p.pin(H+'complete-receiver-coverage-v1.json.gz'),p.math_ref(),authority_note],full_parent_closed=False,historical_contexts_preserved=p.capture['counts']['contexts'],independent_binding_experiments=0,new_completed_inputs=len(life['completed_bindings']),new_whole_binding_closures=len(closed),old_completed_inputs=p.capture['counts']['completed_inputs'],prospective_binding_investigations=len(opening_pairs),reason=d['local_binding_completion_reason'],record_ids=sorted({rid for r in completed for rid in r['record_ids']}),remaining_broader_questions_retained=True,successor_operative_bindings=len(remaining),successor_operative_facets=len({f for c,f in remaining}),binding_completion_admission=d.get('binding_completion_admission'),independent_review=None if admission is None else admission['independent_review'],root_publication_decisions=p.pin(p.decisions_path)))
 p.write(H+'local-discharge-relations-v1.json',dict(schema='Theory422ExactLocalDischargeRelations-v1',root_adjudicated=True,automatic_promotions=0,binding_completion_admission=d.get('binding_completion_admission'),rows=[dict(source=r['record_ids'][0],target=r['facet_id'],commitment_id=r['commitment_id'],evidence=r['proof_evidence'],literal_reference=r['literal_reference'],full_parent_closed=False,automatic_promotions=0)for r in completed]))
 p.write(H+'input-versions-v1.json',dict(schema='Theory422RootInputVersions-v1',root_adjudicated=True,automatic_promotions=0,inputs={k:p.pin(p.selected_path if k=='selected_records'else H+stem+'-v1.json')for k,stem in ROLES.items()}))

def runtime_revision(p,runtime):
 schema=runtime['schema']
 if schema=='Theory422CandidateRuntimeAdmissionReview-v1':return
 need(schema=='Theory422CandidateRuntimeAdmissionReview-v2','Unknown runtime review schema')
 need(runtime['arithmetic_and_runtime_outputs_unchanged']is True,'Runtime revision changes arithmetic')
 oldref=runtime['previous_revision'];need(re.fullmatch(re.escape(D)+r'(?:runtime|review-runtime)/review-v1\.json',oldref['path'])is not None,'Unexpected explicit runtime predecessor')
 p.check(oldref);old=p.read(oldref['path'])
 need(old['schema']=='Theory422CandidateRuntimeAdmissionReview-v1','Unexpected runtime predecessor schema')
 need(set(runtime)==set(old)|{'previous_revision','immutable_alias_qualification','replay_implementation','arithmetic_and_runtime_outputs_unchanged'},'Unexpected runtime revision fields')
 need(all(runtime[k]==v for k,v in old.items()if k not in ('schema','input_pins')),'Runtime revision changes original computation or authority')
 p.check(runtime['input_pins']);p.check(old['input_pins']);p.check(runtime['replay_implementation'])
 before=p.read(old['input_pins']['path']);after=p.read(runtime['input_pins']['path'])
 need(after['previous_revision']==old['input_pins'],'Runtime input revision predecessor differs')
 qualifications=runtime['immutable_alias_qualification']
 need(after['immutable_alias_qualification']==qualifications and len(qualifications)==2,'Runtime alias qualification count differs')
 mapping={'search-current.json':p.capture['current_search']['path'],'search-manual.md':p.capture['current_manual']['path']}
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
 inherited=p.capture['previous_checked_service_count'];added=d['new_checked_services']
 expected=dict(inherited_services=inherited,new_services=added,previous_registry=p.capture['checked_service_prefix'],root_admission_pending=False,runtime_review_only=False,root_adjudicated=True,current_admission_status='ADMITTED-CHECKED-INSTANCES')
 need(type(metadata)is dict and metadata==expected and set(metadata)==set(expected),'Explicit current checked-service metadata differs')
 need(type(metadata['inherited_services'])is int and type(metadata['new_services'])is int and metadata['root_admission_pending']is False and metadata['runtime_review_only']is False and metadata['root_adjudicated']is True,'Checked-service metadata types differ')
 ids={r['id']for r in reg['services'][inherited:]}
 need(type(authorities)is dict and set(authorities)==ids and len(ids)==added and all(v==CURRENT_SERVICE_AUTHORITY for v in authorities.values()),'Explicit current checked-service authority mapping differs')
 before=copy.deepcopy(reg['services'])
 for row in reg['services'][inherited:]:row['authority']=authorities[row['id']]
 need(reg['services'][:inherited]==old['services'] and all(after==dict(prior,authority=authorities[prior['id']])for prior,after in zip(before[inherited:],reg['services'][inherited:])),'Unexpected checked row change')
 reg.update(metadata,current_authority_decision=p.pin(p.decisions_path))

def prepare_checked_services(p):
 d=decisions(p);selection(p);review_ref=d['runtime_review']
 evidence_adoption=load_adoption(p.read,p.pin)
 need(review_ref==evidence_adoption['roles']['runtime'],'Runtime decision differs from independently reviewed role map')
 p.check(review_ref);runtime=runtime_publication_view(p.read,p.pin,evidence_adoption,p.capture)
 runtime_owner='runtime'
 ref=runtime['proposed_service_registry'];p.check(ref)
 need(re.fullmatch(re.escape(D+runtime_owner+'/proposed-service-registry-v')+r'[1-9][0-9]*\.json',ref['path']),'Wrong candidate registry path')
 contracts_ref=runtime['reviewed_contracts'];p.check(contracts_ref)
 evidence_adoption=load_adoption(p.read,p.pin)
 service_contract_bridge(p.read,p.pin,evidence_adoption,runtime,d['candidate_service_contracts'])
 reg=p.read(ref['path']);old=p.read(p.capture['checked_service_prefix']['path']);inherited=p.capture['previous_checked_service_count'];total=inherited+d['new_checked_services']
 need(runtime['inherited_service_count']==inherited and runtime['total_services']==total and len(old['services'])==inherited and reg['services'][:inherited]==old['services'] and len(reg['services'])==total and len({x['id']for x in reg['services']})==total,'Checked service prefix/count differs')
 for service in reg['services']:
  need(type(service['automatic_promotions'])is int and service['automatic_promotions']==0 and service['native_source_port']is False,'Unexpected checked service authority')
  for evidence in [service['implementation'],*service['dependencies'],*service['evidence']]:p.check(evidence)
 checked_publication_metadata(p,d,reg,old)
 reg.update(schema='CheckedSourceServiceRegistry-v2',root_adjudicated=True,candidate_registry=ref);regpath='atlas-deltas/theory422/checked-source-services-v1.json';p.write(regpath,reg)
 p.write(H+'checked-service-admission-v1.json',dict(schema='CheckedSourceServiceAdmission-v1',adjudicated_by='root',automatic_promotions=0,status='ADMITTED-CHECKED-INSTANCES',registry=p.pin(regpath),runtime_validation=review_ref,new_native_ports=0,decisions=[dict(id=r['id'],record_sha256=sha256(canonical(r)).hexdigest(),authority='Inherited exact checked contract'if i<inherited else'Receiver-local separately callable checker; source guards and original-receiver limitations retained; no native composition.',full_parent_closed=False,native_ports=0)for i,r in enumerate(reg['services'])]))

def prepare_source_growth(p):
 d=decisions(p);rows=selection(p);byord={r['ordinal']:r for r in rows}
 oldp=p.prior('successor_portfolio');newp=p.read(H+'successor-test-portfolio-v1.json');p.check(oldp['source_followups']);p.check(newp['source_followups']);oldsrc=p.read(oldp['source_followups']['path']);newsrc=p.read(newp['source_followups']['path'])
 need(newsrc['source_actions']==oldsrc['source_actions']and len(newsrc['source_actions'])==p.capture['counts']['source_actions'] and newsrc['additional_source_followups'][:p.capture['counts']['additional_source_followups']]==oldsrc['additional_source_followups']and len(oldsrc['additional_source_followups'])==p.capture['counts']['additional_source_followups'] and len(newsrc['additional_source_followups'])==d['source_context']['additional_source_followups'],'Source conservation differs')
 newids={r['id']for r in newsrc['additional_source_followups'][p.capture['counts']['additional_source_followups']:]};need(len({r['id']for r in newsrc['additional_source_followups']})==len(newsrc['additional_source_followups']),'Duplicate supplemental source ID');need(set(d['source_growth_records'])==newids,'Explicit source growth decisions differ');need(all(type(n)is int and n in byord for n in d['source_growth_records'].values()),'Invalid explicit source record ordinal')
 accepted=[]
 for sid,n in d['source_growth_records'].items():
  r=byord[n];matches=[t for t in newp['tests']if t['ordinal']==n];need(len(matches)==1,'Source successor missing');t=matches[0]
  accepted.append(dict(id=sid,record_id=r['id'],successor_test_id=t['id'],evidence=[p.math_ref(),*r['evidence']]))
 p.write(H+'source-growth-admission-v1.json',dict(schema='Theory422RootSourceGrowthAdmission-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,old_sources=oldp['source_followups'],new_sources=newp['source_followups'],accepted=accepted,reason=d['source_growth_reason']))

def prepare_services(p):
 prepare_checked_services(p);prepare_source_growth(p)

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('stage',choices=['inputs','continuity','checked-services','source-growth','services','all']);ap.add_argument('--decisions',default=DECISIONS,help='Exact current root publication-decision revision');ap.add_argument('--selection',required=True,help='Exact current root-selected input revision');ap.add_argument('--continuity-inputs',help='Exact sealed continuity advisory packet with role pins');ap.add_argument('--apply',action='store_true');ap.add_argument('--root-adjudicated',action='store_true');a=ap.parse_args();need(not a.apply or a.root_adjudicated,'--apply requires --root-adjudicated');p=Plan(selection_path=a.selection,continuity_inputs=a.continuity_inputs,decisions_path=a.decisions)
 for name in (['inputs','continuity','services']if a.stage=='all'else[a.stage]):globals()['prepare_'+name.replace('-','_')](p)
 out=p.summary()
 if a.apply:p.apply(a.root_adjudicated);out.update(status='ROOT-AUTHORIZED-INPUTS-INSTALLED',root_apply_required=False)
 print(json.dumps(out,indent=2))
if __name__=='__main__':main()
