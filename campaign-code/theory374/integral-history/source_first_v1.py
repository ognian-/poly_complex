"""Fresh literal-source intake. Read-only mirrors; no authority mutation."""
from pathlib import Path
import json, gzip, hashlib, runpy, datetime, re
from collections import Counter, defaultdict

R=Path.cwd(); O=Path(__file__).resolve().parent
def canonical(x): return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pin(p):
    p=Path(p); b=p.read_bytes()
    return dict(path=str(p.relative_to(R)) if p.is_relative_to(R) else str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,x):
    b=canonical(x)+b'\n'; p=O/n
    p.write_bytes(gzip.compress(b,mtime=0) if n.endswith('.gz') else b)
    return pin(p)
ad=runpy.run_path(str(R/'campaign-code/theory374/continuity-prep/read_inventory_v1.py'))['Adapter']()
A=ad.compact_lane_payload('integral-history')
Q={q['commitment_id']:q for q in A['questions']}
requests=[]; bindings=[]
for i,r in enumerate(A['incidences']):
    old=r['original_registered_context']; current=r['current_context']
    literal=old.get('explicit_prospective_request',old.get('current_remaining_operand'))
    req=dict(id=f'binding.{i}',kind='binding',ordinal=i,parent=r['commitment_id'],facet=r['facet_id'],literal_question=literal,full_parent_question=Q[r['commitment_id']]['question'],current_remaining_operand=current.get('current_remaining_operand'),original_guards=r['original_operative_row']['guards'],current_guards=current.get('current_receiver_guards'),all_context_refs=r['all_context_refs'],original_reconstruction_chain=r['original_operative_reconstruction_chain'])
    requests.append(req); bindings.append(req)
for i,q in enumerate(A['questions']): requests.append(dict(id=f'parent.{i}',kind='parent',**q))
for x in ad.source_action_payload('integral-history')['source_actions']: requests.append(dict(id=f"sourceaction.{x['inventory_ordinal']}",kind='literal-source-action',**x))
for key,question in [
 ('higher-extension','Compute signed q0 through q4 from the minimal four-torus Koszul resolution to the actual 3-subdivided deck cellular complex. Does the Yoneda Ext4 representative equal all81 cube generators in coinvariants? Retain based deck whiskers.'),
 ('equivariant-selector','Can a deterministic translation-equivariant integral324cochain selector preserve all85 periods of the invariant rational cochain1/27 on one axis family? Compare orbit laws and retained choices, homology denominator3 separately.'),
 ('generic-radius','Check changed dense/mixed rational324cochains with the generic original full84 infinity-radius solver. Retain exact primal dual equations, DFS node and sector limits, all486 primitive and no cutoff optimality.'),
 ('orthogonal-reopening','Can the nonzero Laurent four-extension produce a strictly stronger obstruction than downstairs zero84 homology to a natural group/Work2/filler adapter? Compare strict Moore-loop degree shift and coefficients mod2 and mod3.'),
 ('history-nonabelian','Can a full initialized history receiver preserve nonabelian relators and loop component action under a folded finite-state reduction? Bounded Magnus and period shadows are not complete receivers.')]: requests.append(dict(id='frontier.'+key,kind='frontier',literal_question=question))
freeze=save('source-first-question-freeze-v1.json.gz',dict(schema='Theory374IntegralHistoryLiteralQuestionFreeze-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),baseline=pin(R/'theory374-baseline.json'),blind_seal=pin(R/'campaign-code/theory374/blind/seal-v1.json'),scope=pin(R/'campaign-code/theory374/root/mathematical-scope-v1.md'),counts=ad.counts('integral-history'),requests=requests,constructors_selected=False,automatic_promotions=0))
rows=[]; files=[]
for p in sorted((R/'literature').glob('*/mechanisms/*.jsonl')):
    files.append(pin(p))
    for line_number,line in enumerate(p.read_bytes().splitlines(),1):
        if not line.strip(): continue
        x=json.loads(line)
        if x.get('mechanism_id'): rows.append(dict(physical_ordinal=len(rows),file=files[-1],line_number=line_number,line_sha256=hashlib.sha256(line).hexdigest(),source=x))
snapshot=save('physical-source-rows-v1.json.gz',dict(rows=rows,files=files,physical_count=len(rows),unique_mechanism_ids=len({r['source']['mechanism_id'] for r in rows}),deduplication=False))
stop=set('the and or of to in for with actual native full retained source receiver original question guards mathematical pending automatic'.split())
def terms(x): return set(w for w in re.findall(r'[a-z][a-z0-9_]{2,}',json.dumps(x,ensure_ascii=False).lower()) if w not in stop and len(w)<40 and not re.fullmatch('[a-f0-9]{20,}',w))
index=defaultdict(list)
for i,r in enumerate(rows):
    x=r['source']
    for w in terms({k:x.get(k) for k in ('source_claim','inputs','operation','outputs','guards','atlas_hypotheses','cheap_test','residual')}): index[w].append(i)
proposals=[]
for req in requests:
    scores=Counter()
    for w in terms(req):
        for i in index.get(w,[]): scores[i]+=max(1,100000//(1+len(index[w])))
    hits=sorted(scores.items(),key=lambda p:(-p[1],p[0]))
    proposals.append(dict(request_id=req['id'],complete_eligible_physical_order=hits,eligible_count=len(hits),bounded_reads=[i for i,s in hits[:3]],selection_authority='lexical proposal only'))
exposure=save('all-source-first-proposals-v1.json.gz',dict(freeze=freeze,snapshot=snapshot,ranking='Inverse physical-occurrence token frequency; stable ordinal ties; complete positive-overlap output.',proposals=proposals,automatic_promotions=0))
# Physically consume every literal source-action anchor, preserving spans and digests.
def anchors(x):
    if isinstance(x,dict):
        if 'path' in x and 'start_line' in x and 'end_line' in x: yield x
        for v in x.values(): yield from anchors(v)
    elif isinstance(x,list):
        for v in x: yield from anchors(v)
action_spans=[]
for req in requests:
    if req['kind']!='literal-source-action': continue
    seen=set();spans=[]
    for a in anchors(req):
        key=(a['path'],a['start_line'],a['end_line'])
        if key in seen: continue
        seen.add(key);p=R/a['path']
        if p.is_file():
            b=p.read_bytes();ls=b.decode(errors='replace').splitlines();digest=hashlib.sha256(b).hexdigest()
            spans.append(dict(anchor=a,actual_pin=pin(p),digest_agrees=a.get('sha256') in (None,digest),span='\n'.join(ls[a['start_line']-1:a['end_line']])))
        else: spans.append(dict(anchor=a,status='MISSING-READONLY-MIRROR-PRODUCER'))
    action_spans.append(dict(request_id=req['id'],inventory_ordinal=req['inventory_ordinal'],spans=spans))
delivery=save('literal-action-primary-spans-v1.json.gz',action_spans)
selected=[]
for req,pp in zip(requests,proposals):
    if req['kind'] not in ('parent','frontier'): continue
    for i in pp['bounded_reads']:
        r=rows[i];spans=[]
        for a in r['source'].get('anchors',[]):
            p=R/a['path']
            if p.is_file():
                ls=p.read_text(errors='replace').splitlines();spans.append(dict(anchor=a,actual_pin=pin(p),span='\n'.join(ls[a['start_line']-1:a['end_line']])))
        selected.append(dict(request_id=req['id'],physical_ordinal=i,source=r['source'],physically_read_spans=spans))
bounded=save('bounded-parent-frontier-primary-spans-v1.json.gz',selected)
# Historical source reopening: preserve primary source references, never reasoning-trace authority.
historical=[]
for p in sorted(Path('/home/ogi-agent/github/openai/math').rglob('*.tex')):
    if 'reasoning_traces' in str(p): continue
    if any(w in str(p).lower() for w in ('milnor','dg','abelian','lie','expansion','section')): historical.append(pin(p))
hp=save('historical-source-readonly-pins-v1.json',historical)
save('source-first-receipt-v1.json',dict(status='PASS',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),freeze=freeze,physical_snapshot=snapshot,complete_exposure=exposure,literal_primary_spans=delivery,bounded_parent_frontier_spans=bounded,historical_pins=hp,requests=len(requests),counts=ad.counts('integral-history'),constructors_selected=False,mirror_mutations=0,native_ports=0,automatic_promotions=0))
print(json.dumps(dict(requests=len(requests),physical_rows=len(rows),action_anchor_spans=sum(len(r['spans']) for r in action_spans),bounded_primary_rows=len(selected),historical_primary_files=len(historical),counts=ad.counts('integral-history')),indent=2))
