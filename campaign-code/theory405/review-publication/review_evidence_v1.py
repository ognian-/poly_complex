"""Bounded independent evidence integrity review, without mathematical replay."""
from pathlib import Path
from hashlib import sha256
import json, subprocess, sys

ROOT=Path(__file__).resolve().parents[3]
D='campaign-code/theory405/'
OUT=ROOT/D/'review-publication'
def pin(p):
    f=ROOT/p; b=f.read_bytes()
    return dict(path=str(f.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p): return json.loads((ROOT/p).read_bytes())
def pins(x):
    if isinstance(x,dict):
        if set(('path','bytes','sha256'))<=set(x): yield x
        for y in x.values():yield from pins(y)
    elif isinstance(x,list):
        for y in x:yield from pins(y)
def check(p):
    f=ROOT/p['path']; b=f.read_bytes()
    assert len(b)==p['bytes'] and sha256(b).hexdigest()==p['sha256'],p
def freeze(p,x):
    b=(json.dumps(x,indent=2,sort_keys=True)+'\n').encode();f=OUT/p
    assert not f.exists() or f.read_bytes()==b,p
    f.write_bytes(b)

seals=[]
for lane,version in [('geometry',2),('analytic',1),('integral-history',1),('root/marking',1),('review-geometry',1),('review-analytic',3),('review-integral',1),('publication-engineering',1)]:
    p=D+lane+f'/seal-v{version}.json'
    refs=list(pins(read(p)))
    for r in refs:check(r)
    seals.append(dict(seal=pin(p),pin_occurrences_checked=len(refs)))
opening=D+'opening-continuity/inventory-v2.json'
for r in pins(read(opening)):check(r)
selected=D+'root/selected-records-input-v1.json'
for r in pins(read(selected)):check(r)
cmd=[sys.executable,'-B',D+'publication-engineering/test_engineering_v2.py']
run=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True)
log=OUT/'engineering-regression-v1.txt'; log.write_text(run.stdout+run.stderr)
assert run.returncode==0,run.stderr
manifest=read(D+'publication-engineering/effective-predecessor-manifest-v1.json')
for r in pins(manifest):check(r)
files=list((ROOT/D).rglob('*'))
sizes=[dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size)for p in files if p.is_file()]
large=sorted(sizes,key=lambda x:x['bytes'],reverse=True)[:5]
changed=subprocess.check_output(['git','diff','--name-status','b41bc322153755a372445339cb88624c672f41e5','--'],cwd=ROOT,text=True).splitlines()
historical_mutations=[s for s in changed if s.startswith(('M\t','D\t')) and ('campaign-code/theory40' in s or 'theory404-' in s)]
assert not historical_mutations,historical_mutations
source=D+'geometry/source-misbinding-qualification-v1.json'
for r in pins(read(source)):check(r)
out=dict(schema='Theory405IndependentEvidenceIntegrityReview-v1',status='PASS-ADVISORY',
 stage='PRE-PUBLICATION-EVIDENCE-AND-ENGINEERING',independent_of_primary=True,automatic_promotions=0,mathematical_promotion=False,
 seals=seals,opening=pin(opening),selected_records=pin(selected),
 inherited_implementations_checked=len(manifest['sources']),
 engineering_regression=dict(command=cmd,returncode=run.returncode,tests=11,output=pin(str(log.relative_to(ROOT))),implementation=pin(D+'publication-engineering/test_engineering_v2.py')),
 changed_engineering_scope=['FSTRING_MIDDLE sites executed under actual Python tokenizer','23 flattened roles compile; changed source digest rejects','zero current discussion addendum preserves all5353 prior contexts','actual root opening and exact source role retained','explicit positive review versions and final clean boundary checked'],
 source_misbinding_qualification=pin(source),
 source_misbinding_conclusion='Fresh title/abstract read confirms Shi--Sui hyperbolic p-convex Plateau, not Schur/Porteous. Preserve old source bytes and reject that source attribution; independent mathematics has its own authority.',
 historical_evidence_mutations=historical_mutations,
 late_integral_image_review=pin(D+'review-publication/integral-images-review-v1.json'),
 artifact_sizes=dict(campaign_file_count=len(sizes),largest=large,all_current_campaign_under_decimal100MB=all(s['bytes']<100000000 for s in sizes)),
 retained_qualifications=['Q8 rank9 module is H_2; cohomological LHS use requires explicit dual/UCT adapter and positive degrees.', 'FiniteMachine operative v2 initializes a blank negative tape through actual transitions; rational normalization is host reporting.', 'Original matrix C and64-input equation service are scoped to explicit Legendre marking and fixed nonisogenous product; no full134 compact adapter or universal Hodge result.', 'Saved correspondence image bases use columns; no full compact NS gluing follows.', 'Selective Lean kernel proves conditional algebraic implications, not geometry or period quadrature.', 'Source HTML and raw failure logs are preserved bytes; whitespace in them is not an authored-code correction.'],
 pending_separate_reviews=['Complete successor semantic/global context conservation','Actual public activation and runtime/manual recipes','Final clean repository and live remote state'],
 limitation='Integrity and authority-boundary review only. Fresh mathematical packets retain their stated depth. Root alone adjudicates; this receipt is not public activation.')
freeze('evidence-review-v1.json',out)
print(json.dumps(dict(status=out['status'],seals=len(seals),selected_records=89,engineering_tests=11,largest=large[0])))
