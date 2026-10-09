"""Independent hostile checks of exact contained-witness address qualification."""
from pathlib import Path
from copy import deepcopy
import importlib.util, hashlib, json, tempfile
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[4]
OWN=Path(__file__).resolve().parent
MODULE_PATH='apoly/research_commitments.py'
QUAL='discovery-frontier/evidence-address-qualifications-v1.json'
def pin(p):
 raw=(ROOT/p).read_bytes();return dict(path=p,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
spec=importlib.util.spec_from_file_location('t366_independent_evidence_address_checker',ROOT/MODULE_PATH)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
registry=json.loads((ROOT/QUAL).read_text());entry=registry['entries'][0]
original=deepcopy(entry['original_evidence_ref']);witness=entry['repository_witness']
payload=(ROOT/witness['path']).read_bytes()
ledger_before=pin('discovery-frontier/commitments-v1.jsonl')
scope_before=pin('planning/after-theory366/scope-v1.json')
checks=[]
def record(name,passed,details=None):checks.append(dict(check=name,passed=bool(passed),details=details))
record('Witness SHA and bytes literally equal the frozen external evidence pin',hashlib.sha256(payload).hexdigest()==original['sha256']==witness['sha256']and len(payload)==original['bytes']==witness['bytes'])
record('Scope/ledger declared qualification hashes match actual unchanged bytes',scope_before['sha256']==registry['frozen_scope_sha256']and ledger_before['sha256']==registry['frozen_ledger_sha256'])
events=[json.loads(line)for line in(ROOT/'discovery-frontier/commitments-v1.jsonl').read_text().splitlines()]
affected=[e['sequence']for e in events if original in e.get('evidence',[])]
record('Exactly the seven named historical attempts use this original reference',affected==entry['affected_event_sequences']==[711,712,721,723,730,739,768]and len(events)==771)

def exercise(name,root,ref,expect_accept):
 reads=[];outside_reads=[];git_calls=[];error=None
 actual_read_bytes=Path.read_bytes;actual_read_text=Path.read_text
 def guard(p,fn,*args,**kwargs):
  target=p.resolve();reads.append(str(target))
  if not target.is_relative_to(root.resolve()):
   outside_reads.append(str(target));raise RuntimeError('Forbidden external payload read')
  return fn(p,*args,**kwargs)
 def rb(p,*args,**kwargs):return guard(p,actual_read_bytes,*args,**kwargs)
 def rt(p,*args,**kwargs):return guard(p,actual_read_text,*args,**kwargs)
 def no_git(*args,**kwargs):git_calls.append(str(args));raise RuntimeError('Unexpected subprocess read')
 try:
  with patch.object(Path,'read_bytes',rb),patch.object(Path,'read_text',rt),patch.object(m.subprocess,'check_output',no_git):m.check_ref(root,ref)
  accepted=True
 except Exception as exc:
  accepted=False;error=dict(type=type(exc).__name__,message=str(exc))
 record(name,accepted==expect_accept and not outside_reads and not git_calls,dict(expected_accept=expect_accept,actual_accept=accepted,contained_payload_reads=len(reads),outside_payload_reads=outside_reads,subprocess_calls=git_calls,rejection=error))

exercise('Actual qualified repository witness validates without any external read',ROOT,original,True)

with tempfile.TemporaryDirectory(prefix='t366-address-hostiles-')as td:
 base=Path(td);r=base/'repo';out=base/'outside';r.mkdir();out.mkdir()
 qp=r/QUAL;qp.parent.mkdir(parents=True);wp=r/witness['path'];wp.parent.mkdir(parents=True);wp.write_bytes(payload)
 safe_out=out/'payload.tex';safe_out.write_bytes(b'Known hostile outside payload, never read by validator.\n')
 def reset():qp.write_text(json.dumps(registry));wp.unlink(missing_ok=True);wp.write_bytes(payload)
 def case(name,transform,ref=None):
  reset();transform();exercise(name,r,deepcopy(original)if ref is None else ref,False)
 def edit(fn):
  d=deepcopy(registry);fn(d);qp.write_text(json.dumps(d))
 reset();exercise('Qualified frozen bytes work even when the external source is absent',r,original,True)
 case('Unsupported arbitrary external evidence rejected',lambda:None,{**original,'path':'../outside/payload.tex'})
 case('Literal spelling variation cannot infer an alias',lambda:None,{**original,'path':'../poly-assist/sources/arxiv/2609.12033/source/./main.tex'})
 case('Wrong original SHA rejected',lambda:None,{**original,'sha256':'0'*64})
 case('Wrong original byte count rejected',lambda:None,{**original,'bytes':original['bytes']+1})
 case('Original byte count required',lambda:None,{k:v for k,v in original.items()if k!='bytes'})
 case('Bool original byte count rejected',lambda:edit(lambda d:d['entries'][0]['original_evidence_ref'].update(bytes=False)),{**original,'bytes':False})
 case('String original byte count rejected',lambda:edit(lambda d:d['entries'][0]['original_evidence_ref'].update(bytes=str(original['bytes']))),{**original,'bytes':str(original['bytes'])})
 case('Negative original byte count rejected',lambda:edit(lambda d:d['entries'][0]['original_evidence_ref'].update(bytes=-1)),{**original,'bytes':-1})
 case('External commit aliases rejected before any subprocess read',lambda:edit(lambda d:d['entries'][0]['original_evidence_ref'].update(commit='HEAD')),{**original,'commit':'HEAD'})
 case('Wrong witness SHA rejected',lambda:edit(lambda d:d['entries'][0]['repository_witness'].update(sha256='1'*64)))
 case('Declared witness and original bad SHA cannot override actual payload SHA',lambda:edit(lambda d:(d['entries'][0]['repository_witness'].update(sha256='2'*64),d['entries'][0]['original_evidence_ref'].update(sha256='2'*64))),{**original,'sha256':'2'*64})
 case('Wrong witness byte count rejected',lambda:edit(lambda d:d['entries'][0]['repository_witness'].update(bytes=original['bytes']+1)))
 case('Witness bytes must be an integer, not bool',lambda:edit(lambda d:d['entries'][0]['repository_witness'].update(bytes=True)))
 case('Missing witness byte count rejected',lambda:edit(lambda d:d['entries'][0]['repository_witness'].pop('bytes')))
 case('Changed contained witness bytes rejected',lambda:wp.write_bytes(b'x'*len(payload)))
 case('Missing contained witness rejected',lambda:wp.unlink())
 case('Witness commit aliases rejected',lambda:edit(lambda d:d['entries'][0]['repository_witness'].update(commit='HEAD')))
 case('Explicit outside witness rejected without reading it',lambda:edit(lambda d:d['entries'][0]['repository_witness'].update(path='../outside/payload.tex')))
 case('Contained witness symlink escaping outside rejected',lambda:(wp.unlink(),wp.symlink_to(safe_out)))
 back=out/'back-inside.tex';back.symlink_to(wp)
 case('Escaped witness symlink returning inside cannot bypass lexical containment',lambda:edit(lambda d:d['entries'][0]['repository_witness'].update(path='../outside/back-inside.tex')))
 case('Unsupported external alias symlink returning inside cannot bypass qualification',lambda:None,{**original,'path':'../outside/back-inside.tex'})
 # Raw symlink/.. resolution may differ from lexical normalization; both boundaries must hold.
 folder=out/'deep';folder.mkdir();(r/'alias').symlink_to(folder,target_is_directory=True)
 case('Raw internal symlink-plus-dotdot escape rejected',lambda:edit(lambda d:d['entries'][0]['repository_witness'].update(path='alias/../payload.tex')))
 case('Wrong qualification schema rejected',lambda:edit(lambda d:d.update(schema='Other-v1')))
 case('Unreviewed qualification rejected',lambda:edit(lambda d:d.update(adjudicated_by='reader')))
 case('Missing root qualification rejected',lambda:edit(lambda d:d.pop('adjudicated_by')))
 case('Nonzero promotion qualification rejected',lambda:edit(lambda d:d.update(automatic_promotions=1)))
 case('Bool promotion field rejected',lambda:edit(lambda d:d.update(automatic_promotions=False)))
 case('Malformed qualification entries container rejected',lambda:edit(lambda d:d.update(entries={})))
 case('Malformed qualification entry rejected',lambda:edit(lambda d:d.update(entries=[None])))
 case('Malformed qualified witness rejected',lambda:edit(lambda d:d['entries'][0].update(repository_witness='bad')))
 case('Missing qualified witness rejected',lambda:edit(lambda d:d['entries'][0].pop('repository_witness')))
 case('Ambiguous duplicate qualification rejected',lambda:edit(lambda d:d['entries'].append(deepcopy(d['entries'][0]))))
 case('Invalid qualification JSON rejected',lambda:qp.write_text('{'))
 case('Missing qualification rejected without fallback',lambda:qp.unlink())
 outside_qual=out/'qualification.json';outside_qual.write_text(json.dumps(registry))
 case('Qualification symlink escaping repository rejected',lambda:(qp.unlink(),qp.symlink_to(outside_qual)))
 qp.unlink(missing_ok=True)

ledger_after=pin('discovery-frontier/commitments-v1.jsonl');scope_after=pin('planning/after-theory366/scope-v1.json')
record('Ledger771 remained byte-for-byte unchanged',ledger_before==ledger_after)
record('Complete37MB scope remained byte-for-byte unchanged',scope_before==scope_after)
receipt=dict(schema='Theory366IndependentEvidenceAddressRepairAudit-v1',status='PASS'if all(x['passed']for x in checks)else'FAIL',passed=all(x['passed']for x in checks),advisory_only=True,automatic_promotions=0,new_Source_instances=0,mathematical_proof_replays=0,external_payload_reads=0,ledger_rewritten=False,scope_rewritten=False,ledger=ledger_after,successor_scope=scope_after,input_pins=[pin(MODULE_PATH),pin(QUAL),pin(witness['path'])],checks=checks,authority='Exact address/evidence validation only; no mathematical promotion or relaxation to arbitrary external payload reads.')
target=OWN/'evidence-address-repair-audit-v1.json'
with target.open('x')as f:json.dump(receipt,f,sort_keys=True,indent=2);f.write('\n')
print(json.dumps(dict(status=receipt['status'],passed=receipt['passed'],checks=len(checks),failed=[x['check']for x in checks if not x['passed']])))
