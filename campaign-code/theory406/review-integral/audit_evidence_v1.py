"""Seal, full handoff counts, exact read-only source windows and reference checks."""
from pathlib import Path
import json,gzip,hashlib,subprocess
D=Path(__file__).parent;S=D.parent/'integral-history'
def load(p):
 p=Path(p);return json.load(gzip.open(p,'rt')if p.suffix=='.gz'else p.open())
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert sha(S/'advisory-packet-v1.json')=='7590bbd586fc70c86374788ad1265fa4bb5edd5d75340f872bfa0c229c98ba16'
assert sha(S/'seal-v1.json')=='9a1b3593b2b6d06ea1b473348f49e6732551f8d965566ef38aeeca1a3a040b27'
seal=load(S/'seal-v1.json');verified={}
def verify(ref):
 p=Path(ref['path']);k=str(p.resolve())
 if k not in verified:
  assert p.stat().st_size==ref['bytes'],str(p)
  actual=sha(p);assert actual==ref['sha256'],str(p);verified[k]=actual
 else:assert verified[k]==ref['sha256'],str(p)
for r in seal['files']:verify(r)
rec=load(S/'proposed-records-v1.json')['records'];lit=load(S/'literal-facet-handoff-v1.json.gz');sou=load(S/'source-consumer-probes-v1.json.gz')['rows'];dis=load(S/'discovery-consumer-probes-v1.json.gz')['rows'];win=load(S/'source-read-windows-v1.json.gz')['windows']
assert len(rec)==33 and len(lit['rows'])==727 and len(sou)==111 and len(dis)==926 and len(lit['crosslane_analytic_rows'])==35
assert len({z['ordinal']for z in rec})==33
assert all(z['automatic_promotions']==0 and z['full_parent_closed']is False and z['native_composable']is False for z in rec)
assert all(z['independent_execution_credit']==0 and z['original_source_predicate_closed']is False for z in sou)
assert all(z['independent_experiment_count']==0 and z['consumer_closed']is False for z in dis)
# All nested references reachable from this bounded review packet get byte/digest validation.
def walk(x):
 if isinstance(x,dict):
  if set(['path','sha256','bytes']).issubset(x):verify(x)
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for obj in[rec,lit,sou,dis,win]:walk(obj)
windows=[]
for i,w in enumerate(win):
 p=Path(w['source']['path']);a,b=w['lines'];body='\n'.join(p.read_text().splitlines()[a-1:b]);assert body==w['source_text'],(i,p)
 assert hashlib.sha256(body.encode()).hexdigest()==w['window_sha256']
 windows.append({'index':i,'source_id':w['source_id'],'path':str(p),'lines':[a,b],'digest_and_literal_window_verified':True,'review_depth':'deep mechanism reading'if i in[38,40,42,43,44,45]else'provenance/window verification; source-specific propagation guards read, no fresh theorem adjudication'})
# Read the missing VF/p-torsion primary source anchor directly, not only extraction windows.
p=Path('campaign-code/theory402/integral-history/hesselholt-text-v1.txt');a,b=425,455;text='\n'.join(p.read_text().splitlines()[a-1:b]);assert 'Lemma 1.12' in text and 'annihilated' in text
extra={'path':str(p),'sha256':sha(p),'lines':[a,b],'window_sha256':hashlib.sha256(text.encode()).hexdigest(),'mechanism':'For Fp algebras VF=p and Wn is killed by p^n; used on degree-zero Witt elements before applying d.'}
# Full current donor joins are mandatory only at root; do not fabricate their availability here.
join={'schema':'Theory406IntegralAnalyticJoinRequirements-v1','literal_row_ids':lit['crosslane_analytic_rows'],'count':35,'root_action':'Join each listed literal row to a current analytic donor and preserve every original consumer and guard. This reviewer does not supply or adjudicate that donor.','automatic_promotions':0}
(D/'analytic-only-join-requirements-v1.json').write_text(json.dumps(join,indent=2)+'\n')
out={'schema':'Theory406IntegralEvidenceAudit-v1','status':'PASS','repository_commit_at_review':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),'sealed_files':len(seal['files']),'unique_verified_file_references':len(verified),'counts':{'ordinals':len(rec),'literal_bindings':len(lit['rows']),'source_consumers':len(sou),'discovery_consumers':len(dis),'analytic_only_root_joins':35},'source_windows':windows,'additional_primary_anchor':extra,'source_mirror_written':False,'mathematical_authority_from_hashes':False,'all_broad_parents_retained':True,'automatic_promotions':0}
(D/'evidence-source-audit-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(verified),'file pins;',len(windows),'literal source windows;',out['counts'])
