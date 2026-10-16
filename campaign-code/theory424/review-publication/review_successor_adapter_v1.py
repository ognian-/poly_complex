#!/usr/bin/env python3
"""Independent bounded425 candidate adapter review; only owned disposable fixtures."""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from copy import deepcopy
from unittest.mock import patch
import ast,json,sys
R=Path(__file__).resolve().parents[3];H=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'campaign-code/theory424/ledger-successor-engineering'))
import campaign_ledger_adapter_v1 as A
from independent_ledger_review_v1 import fixture,raw
L=A.transport
controls=[]
def need(ok,name):
 if not ok:raise AssertionError(name)
def check(name,ok):need(ok,name);controls.append(dict(control=name,status='PASS'))
def outcome(fn):
 try:return ('PASS',fn())
 except (ValueError,KeyError,OSError,TypeError) as e:return ('REJECT',type(e).__name__)
def rejected(name,fn):check(name,outcome(fn)[0]=='REJECT')
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def allpins(value):
 if type(value)is dict:
  if {'path','bytes','sha256'}<=value.keys():yield {k:value[k]for k in ('path','bytes','sha256')}
  for v in value.values():yield from allpins(v)
 elif type(value)is list:
  for v in value:yield from allpins(v)
packet_path='campaign-code/theory424/ledger-successor-engineering/advisory-packet-v1.json'
packet=json.loads((R/packet_path).read_bytes())
for ref in allpins(packet):need(pin(ref['path'])==ref,'Packet pin mismatch')
deps=A.dependency_pins();A.verify_dependencies()
check('candidate-remains-unadopted-and-uninstalled',packet['root_adjudicated']is False and packet['installed_manifest']is None and packet['root_adoption_required']is True and packet['root_installation_required']is True)
check('engineering-research-credit-zero',all(packet[k]==0 for k in ('substantive_research_effort','paper_to_execution_effort','automatic_promotions')))
for ref in deps:need(pin(ref['path'])==ref,'Dependency pin mismatch')
# Compile the original predicate plus its original helpers independently, rather than reuse adapter extraction.
source='campaign-code/theory424/publication-engineering/finish_campaign_v9.py'
tree=ast.parse((R/source).read_bytes());nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in ('need','zero','source_growth_contract')]
ns={};exec(compile(ast.Module(body=nodes,type_ignores=[]),source,'exec'),ns)
original=ns['source_growth_contract']
old=dict(source_actions=[dict(id='literal',original='whole')],additional_source_followups=[dict(id='old',guard=['all'])])
new=deepcopy(old);new['additional_source_followups'].append(dict(id='new'))
ref0=dict(path='old.json',bytes=2,sha256='a'*64);ref1=dict(path='new.json',bytes=3,sha256='b'*64)
accepted=dict(id='new',record_id='record',successor_test_id='test',evidence=[dict(path='e.json',bytes=1,sha256='c'*64)])
admission=dict(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,old_sources=ref0,new_sources=ref1,accepted=[accepted])
base=[old,new,admission,ref0,ref1,['record'],[dict(id='test',consumes_record_ids=['record'])]]
source_controls=[('valid',None,True),
 ('literal-rewrite',lambda x:x[1]['source_actions'][0].update(original='local'),False),
 ('old-supplement-rewrite',lambda x:x[1]['additional_source_followups'][0].update(guard=[]),False),
 ('old-supplement-delete',lambda x:x[1]['additional_source_followups'].pop(0),False),
 ('duplicate-identity',lambda x:x[1]['additional_source_followups'].append(dict(id='new')),False),
 ('empty-identity',lambda x:x[1]['additional_source_followups'][-1].update(id=''),False),
 ('missing-admission',lambda x:x.__setitem__(2,None),False),
 ('nonroot-admission',lambda x:x[2].update(adjudicated_by='agent'),False),
 ('not-adjudicated',lambda x:x[2].update(root_adjudicated=False),False),
 ('boolean-zero',lambda x:x[2].update(automatic_promotions=False),False),
 ('wrong-old-pin',lambda x:x[2].update(old_sources={}),False),
 ('wrong-new-pin',lambda x:x[2].update(new_sources={}),False),
 ('unadmitted-identity',lambda x:x[2]['accepted'][0].update(id='different'),False),
 ('missing-current-record',lambda x:x.__setitem__(5,[]),False),
 ('missing-successor',lambda x:x.__setitem__(6,[]),False),
 ('unconsumed-record',lambda x:x[6][0].update(consumes_record_ids=[]),False),
 ('empty-evidence',lambda x:x[2]['accepted'][0].update(evidence=[]),False),
 ('unpinned-evidence',lambda x:x[2]['accepted'][0]['evidence'][0].pop('sha256'),False)]
for name,change,valid in source_controls:
 args=deepcopy(base)
 if change:change(args)
 a=outcome(lambda:original(*args));b=outcome(lambda:A.source_growth_contract(*args))
 check('exact-source-growth-parity-'+name,a==b and a[0]==('PASS'if valid else'REJECT'))
check('no-growth-needs-no-admission',original(old,deepcopy(old),None,ref0,ref1,[],[])==A.source_growth_contract(old,deepcopy(old),None,ref0,ref1,[],[])==[])
# Actual data retains source prefix; this does not infer root growth admission.
prior=json.loads((R/'campaign-code/theory423/review-continuity/source-followups-v1.json').read_bytes())
current=json.loads((R/'campaign-code/theory424/review-continuity/source-followups-v2.json').read_bytes())
check('actual-source-array-and-supplement-prefix',current['source_actions']==prior['source_actions'] and current['additional_source_followups'][:len(prior['additional_source_followups'])]==prior['additional_source_followups'])

def setup(root,events):
 (root/'.git').mkdir();(root/'discovery-frontier').mkdir();(root/L.LEGACY).write_bytes(raw(events[:1]));(root/'proof.txt').write_bytes(b'evidence')
 with L.root_lock(root)as lock:L.install(L.prepare_rollover(root),lock)
 h=A.CampaignLedger(root)
 if len(events)>1:
  h.stage_ledger_suffix(raw(events[1:]))
  with L.root_lock(root)as lock:h.install_staged({},lock)
 return A.CampaignLedger(root)
def scope(n,prefix):return dict(schema='ResearchCommitmentScope-v1',scope_id='active',automatic_promotions=0,opening_event_count=n,opening_prefix=prefix,carried_commitment_ids=['one'],must_attempt_commitment_ids=['one'],execution_batches=[dict(commitment_ids=['one'])],primary_deliverable='searchable typed atlas')
C=A.load_dependency('research_commitments_segmented_v1');canonical,_,_=C.load_canonical()
closure_controls=[('valid',None,None,None,(),True),
 ('missing-lane',lambda s:s['closure_evidence'].pop('atlas_publication'),None,None,(),False),
 ('empty-lane',lambda s:s['closure_evidence'].update(source_mechanisms=[]),None,None,(),False),
 ('false-evidence-pin',lambda s:s['closure_evidence']['prospective_search'][0].update(sha256='0'*64),None,None,(),False),
 ('duplicate-successor',lambda s:s['closure_evidence']['successor_scope'].append(s['closure_evidence']['successor_scope'][0]),None,None,(),False),
 ('old-successor-count',None,lambda s:s.update(opening_event_count=1),None,(),False),
 ('missing-pending-parent',None,lambda s:s.update(carried_commitment_ids=[]),None,(),False),
 ('missing-required-attempt',lambda s:s.update(must_attempt_commitment_ids=[]),None,None,(),False),
 ('missing-batch',lambda s:s.update(execution_batches=[]),None,None,(),False),
 ('wrong-scope',lambda s:s.update(scope_id='different'),None,None,(),False),
 ('unreported-line',None,None,None,('unreported',),False),
 ('different-original-question',None,None,lambda e:e[1].update(question_addressed='local'),(),False),
 ('nonroot-parent-closure',None,None,lambda e:e[1].update(outcome='closed',adjudicated_by='agent',completion_test_addressed='Original test',residual_commitment_ids=[]),(),False),
 ('weakened-original-test',None,None,lambda e:e[1].update(outcome='closed',adjudicated_by='root',completion_test_addressed='weaker',residual_commitment_ids=[]),(),False),
 ('missing-residuals',None,None,lambda e:e[1].update(outcome='closed',adjudicated_by='root',completion_test_addressed='Original test'),(),False)]
for name,change,nextchange,eventchange,lines,valid in closure_controls:
 with TemporaryDirectory(prefix='successor-closure-',dir=H)as td:
  root=Path(td);events,proof=fixture()
  if eventchange:eventchange(events)
  h=setup(root,events);s=scope(1,h.snapshot.prefix(1));n=scope(2,h.ledger_prefix())
  if nextchange:nextchange(n)
  nr=L.encode(n);(root/'successor.json').write_bytes(nr)
  s['closure_evidence']={lane:[deepcopy(proof)]for lane in ('prospective_search','source_mechanisms','atlas_publication')};s['closure_evidence']['successor_scope']=[L.pin_bytes('successor.json',nr)]
  if change:change(s)
  (root/'scope.json').write_bytes(L.encode(s))
  # Tiny independent old physical root is needed to exercise the original root-dependent branch.
  oldroot=root/'canonical';oldroot.mkdir();(oldroot/'discovery-frontier').mkdir();(oldroot/L.LEGACY).write_bytes(raw(events));(oldroot/'proof.txt').write_bytes(b'evidence');(oldroot/'successor.json').write_bytes(nr)
  a=outcome(lambda:canonical.closure_check(events,s,oldroot,lines));b=outcome(lambda:h.canonical_check('closure','scope.json',changed_lines=lines))
  check('wrapper-canonical-closure-parity-'+name,a==b and a[0]==('PASS'if valid else'REJECT'))
with TemporaryDirectory(prefix='successor-transport-',dir=H)as td:
 root=Path(td);events,_=fixture();h=setup(root,events[:1]);prefix=h.ledger_prefix();legacy=(root/L.LEGACY).read_bytes()
 check('typed-prefix-preserved',h.verify_prefix(prefix,1)==prefix)
 physical=dict(L.pin_bytes(L.LEGACY,legacy),events=1)
 check('exact-historical-physical-prefix-supported',h.verify_prefix(physical,1)=={k:physical[k]for k in ('bytes','sha256')})
 for name,ref,count in [('cast-logical',dict(prefix,path=L.LEGACY),1),('foreign-physical',dict(physical,path='other'),1),('boolean-event-count',physical,True),('wrong-manifest',dict(prefix,manifest=dict(prefix['manifest'],sha256='0'*64)),1)]:rejected('prefix-reject-'+name,lambda ref=ref,count=count:h.verify_prefix(ref,count))
 opening=h.stage_opening(events[1:]);order=[];write=L.atomic_write
 def watched(r,p,b,*,immutable):order.append(p);return write(r,p,b,immutable=immutable)
 with L.root_lock(root)as lock:
  with patch.object(L,'atomic_write',side_effect=watched):h.install_staged({'scope.json':L.encode(opening)},lock)
 check('evidence-first-alias-last',order[0]=='scope.json'and order[-1]==L.ALIAS)
 check('literal-legacy-preserved',(root/L.LEGACY).read_bytes()==legacy)
 h=A.CampaignLedger(root);capture=dict(pre_opening_ledger_prefix=prefix,ledger_prefix=opening['opening_prefix'],ledger_events=2,opening_ledger_suffix_events=1,opening_ledger_suffix_sha256=opening['opening_ledger_suffix_sha256'])
 check('exact-opening-capture',h.verify_opening_capture(capture,opening)['events']==1)
 bad=deepcopy(capture);bad['opening_ledger_suffix_sha256']='0'*64;rejected('changed-opening-suffix',lambda:h.verify_opening_capture(bad,opening))
 rejected('untyped-postrollover-prefix',lambda:h.verify_prefix({k:h.ledger_prefix()[k]for k in ('bytes','sha256')},2))
 for name,after,through in [('reverse',2,1),('boolean',True,2),('past-end',0,3)]:rejected('range-'+name,lambda after=after,through=through:list(h.iter_range(after,through)))
 rejected('no-staged-finalization',lambda:h.verify_finalized({}, {},staged=True))
 # Actual compact publication: root authorizes only the bounded partial event in the fixture.
 codec=A.compact_adapter.load_codec();rowraw=L.encode(dict(rows=[dict(commitment_id='one')]));rowref=dict(L.pin_bytes('rows.json',rowraw),json_pointer='/rows/0')
 event=dict(events[1],sequence=3,adjudicated_by='root',full_parent_closed=False,evidence=[rowref])
 proposal=L.encode(dict(original_prefix=h.ledger_prefix(),events=[event]));proposalpin=L.pin_bytes('proposal.json',proposal);artifacts={'rows.json':rowraw,'proposal.json':proposal};encoded=[codec.compact_event(event,0,proposalpin)]
 for name,change in [('parent',lambda e:e[0].update(commitment_id='wrong')),('authority',lambda e:e[0].update(automatic_promotions=True)),('proposal',lambda e:e[0]['exact_expanded_event']['manifest'].update(sha256='0'*64))]:
  changed=deepcopy(encoded)
  change(changed)
  rejected('compact-reject-'+name,lambda changed=changed:h.stage_compact_publication(proposalpin,changed,artifacts.__getitem__))
 start=h.ledger_prefix();result=h.stage_compact_publication(proposalpin,encoded,artifacts.__getitem__);successor=dict(opening_event_count=result['closing_events'],opening_prefix=result['successor_opening_prefix'])
 check('staged-finalized-exact',h.verify_finalized(successor,result,staged=True))
 with L.root_lock(root)as lock:h.install_staged(artifacts,lock)
 installed=A.CampaignLedger(root);receipt=installed.verify_installed_compact_suffix(start,2,proposalpin)
 check('actual-installed-compact-expansion',receipt['full_expansion_equal']is True and installed.verify_finalized(successor,result))
 rejected('closure-wrong-original-prefix',lambda:installed.verify_installed_compact_suffix(prefix,1,proposalpin))
 rejected('closure-changed-proposal-pin',lambda:installed.verify_installed_compact_suffix(start,2,dict(proposalpin,sha256='0'*64)))
 rejected('closure-physical-prefix-cast',lambda:installed.verify_installed_compact_suffix({k:start[k]for k in ('bytes','sha256')},2,proposalpin))
# Recheck all frozen candidate inputs; do not run author test writer inside sealed author directory.
for ref in allpins(packet):need(pin(ref['path'])==ref,'Sealed packet changed')
output=dict(schema='Theory424IndependentSuccessorLedgerAdapterReview-v1',status='PASS-ADVISORY',reviewed_packet=pin(packet_path),implementation=packet['implementation'],dependencies=deps,review_implementation=pin(str(Path(__file__).relative_to(R))),controls=controls,automatic_promotions=0,root_adjudicated=False,actual425_opening_or_closure_executed=False,global_writes=0,source_research_novelty_credit=0,administrative_effort=True,scope='Independent narrow logical transport, canonical closure wrapper hostile parity, exact frozen AST source-growth predicate, and owned disposable end-to-end fixture. No default425 admission.',qualifications=['Root must adopt425 copied helpers and retain every nontransport gate; this candidate does not supply that integration.','Source-growth predicate verifies structural pin presence; caller must retain checked_pin_tree(admission) for actual evidence digest verification.','Author fixture receipts were inspected and pinned, not rerun into the sealed author directory.','Actual final424 rollover proposal and postinstall receipt are separate pending reviews.'])
p=H/'independent-successor-adapter-review-v1.json';need(not p.exists(),'Immutable receipt exists');p.write_text(json.dumps(output,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status=output['status'],controls=len(controls),receipt=pin(str(p.relative_to(R))))))
