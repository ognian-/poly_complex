#!/usr/bin/env python3
"""Frozen bounded blind written-atlas sentinel; no native execution or promotion."""
import datetime, hashlib, json, pathlib, shutil, subprocess, sys, time
ROOT=pathlib.Path(__file__).resolve().parents[3]
OUT=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
from reviewed_frontier_qualified_435 import QualifiedReviewedFrontier
CFG='theory437-search-current-v2.json'
QUERIES=[
 ('classical-hodge','rational Hodge algebraic cycle Chow filtered period comparison'),
 ('categorical-kahler','categorical Kahler off diagonal response native geometric same object nonlinear moment'),
 ('discrete-lie','equivariant chain building apartment measurable boundary rigidity'),
 ('condensed-perfectoid','finite free condensed solid completed tensor limit perfectoid descent'),
 ('orthogonal-subfactor','subfactor Jones Markov positive trace planar completion')]
def save(p,x):
 p=OUT/p; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def pin(p):
 b=(ROOT/p).read_bytes(); return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()=='509623ec07e4bd5775a7d947eafb429886b69513'
config=json.loads((ROOT/CFG).read_bytes())
files=['AGENTS.md','benchmark-halo-protocol.md','search-manual.md',CFG,'benchmark-clients/manifest.json','benchmark-clients/manifest-v31.json','apoly/reviewed_frontier_qualified_435.py','apoly/current_atlas_search_qualified_435.py','apoly/theory368_search.py']+[f'benchmark-clients/{x}-v31.json' for x,_ in QUERIES[:4]]+[config[k]['path'] for k in ['current_written_atlas','current_written_grammar']]
for p in files:
 d=OUT/'snapshots'/p.replace('/','__'); d.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(ROOT/p,d)
save('question-freeze-v1.json',dict(schema='BlindHaloQuestionFreeze-v1',campaign=438,baseline_commit='509623ec07e4bd5775a7d947eafb429886b69513',created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),config=pin(CFG),queries=[dict(role=x,query=q,limit=5) for x,q in QUERIES],search_mode='read-only reviewed435 owner.query; same backend as public reviewed-only CLI',bounds=dict(queries=5,top_k=5,native_calls=0,source_mirror_reads=0),pins=[pin(p) for p in files],automatic_promotions=0,blinding='No Theory438 proposal, successor narrative or new literature suggestion read. Existing pre438 reviewed records are the allowed visible slice.'))
start=time.time(); owner=QualifiedReviewedFrontier(config)
save('visible-evidence-pins-v1.json',dict(schema='ReviewedVisibleEvidencePins-v1',manifest=owner._manifest_ref,dependencies=owner._pins,automatic_promotions=0))
save('info-v1.json',owner.info())
for role,q in QUERIES:
 t=time.time(); answer=owner.query(q,5)
 save('calls/'+role+'.json',dict(query=q,limit=5,method='QualifiedReviewedFrontier.query',config=pin(CFG),elapsed_seconds=time.time()-t,result=answer,automatic_promotions=0,atlas_mutated=False,native_execution=False))
 print(role,'done',round(time.time()-t,2),flush=True)
owner.verify(); owner.close()
save('execution-v1.json',dict(schema='BlindHaloExecution-v1',elapsed_seconds=time.time()-start,status='passed',queries=5,automatic_promotions=0,native_calls=0,source_mirror_reads=0))
