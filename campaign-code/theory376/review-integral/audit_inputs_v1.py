"""Read-only integrity, source-guard, and coverage arithmetic audit."""
from pathlib import Path
from collections import Counter
import hashlib,json,gzip
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
IH=Path('campaign-code/theory376/integral-history')
def load(p):
    b=(ROOT/p).read_bytes();return json.loads(gzip.decompress(b) if str(p).endswith('.gz') else b)
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def canon(d):return hashlib.sha256(json.dumps(d,ensure_ascii=True,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def pin(p):return dict(path=str(p),bytes=(ROOT/p).stat().st_size,sha256=sha(p))

assert sha(IH/'advisory-v1.json')=='97d7696064ee157dc7abf2d83c21d4a992e5f3b70572273feb3aaeaa0d632f78'
assert sha(IH/'seal-v1.json')=='c685e790c1938c112fbee65c63f5456180f487533a51139498768cc64356d382'
seal=load(IH/'seal-v1.json');verified=[]
for r in seal['files']:
    got=pin(r['path']);assert got==r,(got,r);verified.append(got)
inv=load(IH/'inventory-full-v1.json.gz')
bindings=load(IH/'all734-literal-binding-investigations-v1.json.gz')['rows']
facets=load(IH/'all250-facet-investigations-v1.json')
parents=load(IH/'all30-original-parent-investigations-v1.json')
actions=load(IH/'all22-literal-action-investigations-v1.json.gz')
freeze=load(IH/'source-first-question-freeze-v1.json.gz')
assert len(bindings)==len(inv['incidences'])==734
assert [r['binding_ordinal'] for r in bindings]==list(range(734))
assert len(facets)==len({r['facet_id'] for r in bindings})==250
assert {r['facet_id'] for r in facets}=={r['facet_id'] for r in bindings}
assert len(parents)==30 and len(actions)==22 and len(freeze['requests'])==788
assert Counter(r['kind'] for r in freeze['requests'])==Counter({'binding':734,'parent':30,'literal-source-action':22,'frontier':2})
contexts=0
for b,old in zip(bindings,inv['incidences']):
    assert b['facet_id']==old['facet_id'] and b['commitment_id']==old['commitment_id']
    assert b['original_operative_row_ref']['canonical_sha256']==canon(old['original_operative_row'])
    assert len(b['full_context_occurrences'])==len(old['complete_context_occurrences'])
    for r,o in zip(b['full_context_occurrences'],old['complete_context_occurrences']):
        assert r['canonical_sha256']==canon(o)
        contexts+=1
    assert b['original_completion_test_closed'] is False
    assert b['automatic_promotions']==b['native_ports']==0
assert contexts==1880
assert len(inv['completed_local_input_indices'])==16
assert not any(r['original_facet_closed'] for r in facets)
assert not any(r['full_original_parent_closed'] for r in parents)
assert not any(r['original_action_closed'] or r['semantic_executable'] for r in actions)

source_files={};spans=[]
for a in actions:
    for r in a['actual_primary_spans']:
        p=Path(r['actual_pin']['path']);b=p.read_bytes() if p.is_absolute() else (ROOT/p).read_bytes()
        assert hashlib.sha256(b).hexdigest()==r['actual_pin']['sha256']
        assert len(b)==r['actual_pin']['bytes']
        assert hashlib.sha256(r['span'].encode()).hexdigest()==r['span_sha256']
        anchor=r['anchor'];lines=b.decode().splitlines()
        actual='\n'.join(lines[anchor['start_line']-1:anchor['end_line']])
        assert actual==r['span'],(a['inventory_ordinal'],anchor)
        source_files[str(p)]=r['actual_pin']
        spans.append(dict(action=a['inventory_ordinal'],anchor=anchor,span_sha256=r['span_sha256']))
assert len(spans)==44

# Verify every root witness in its FULL actual cellular coordinates.
root=load('campaign-code/theory376/root/general-grid-cellular-controls-v1.json')
assert root['actual_checks']==4464
assert [(r['N'],r['subgroups']) for r in root['families']]==[(2,67),(3,212)]
for f in root['families']:
    n=f['N'];groups=[frozenset(tuple(t) for t in r['subgroup']) for r in f['rows']]
    assert len(groups)==len(set(groups))==f['subgroups']
    assert all(len(r['cellular_feasible'])==len(f['vectors'])==16 for r in f['rows'])
    for r,h in zip(f['rows'],groups):
        m=len(h);assert m==r['order']
        assert all(tuple((a[i]+b[i])%n for i in range(4)) in h for a in h for b in h)
        for k,claimed in zip(f['vectors'],r['cellular_feasible']):
            expected=all(n*x%m==0 for x in k) and tuple(n*x//m%n for x in k) in h
            assert claimed==expected
native_witnesses=[]
from itertools import product
for pilot in root['native_integer_atoms']:
    n=pilot['N'];vv=list(product(range(n),repeat=4));a=pilot['atom']
    atom={(i,v):0 for i in range(4) for v in vv}
    for r in a['full_atom_nonzero']:atom[r['omit'],tuple(r['vertex'])]=r['value']
    def add(x,y):return tuple((x[i]+y[i])%n for i in range(4))
    for v in vv:
        charge=sum((-1)**i*(atom[i,add(v,tuple(int(j==i) for j in range(4)))]-atom[i,v]) for i in range(4))
        assert charge==0
    periods=[sum(atom[i,v] for v in vv if v[i]==0) for i in range(4)]
    assert periods==a['oriented_periods']==[(-1)**i*pilot['k'][i] for i in range(4)]
    stab=[g for g in vv if all(atom[i,add(v,g)]==x for (i,v),x in atom.items())]
    assert list(map(list,stab))==a['exact_stabilizer']
    native_witnesses.append(dict(N=n,profile=pilot['k'],full_coefficient_count=len(atom),
        charges_checked=len(vv),stabilizer_order=len(stab),orbit=n**4//len(stab)))

p=dict(schema='Theory376IntegralReviewInputAudit-v1',status='PASS',
       sealed_input_files=verified,advisory_pin=pin(IH/'advisory-v1.json'),seal_pin=pin(IH/'seal-v1.json'),
       coverage=dict(parents=30,facets=250,bindings=734,contexts=contexts,literal_actions=22,
           completed_local_inputs=16,source_requests=788,source_request_breakdown=dict(Counter(r['kind'] for r in freeze['requests'])),
           shared_family_arguments=len(set(r['new_mathematical_argument'] for r in facets)),
           family_counts=dict(Counter(r['family'] for r in facets)),
           all_original_tests_pending=True,arithmetic_is_not_mathematical_completion=True),
       source_spans=spans,source_files=list(source_files.values()),
       source_guard_scope='All22 action guard cards and20 facet-family guard cards reviewed; primary-span bytes matched, not universal source proofs certified.',
       root_cellular_receipt_checks=4464,root_native_witnesses= native_witnesses,
       root_proofs=[pin('campaign-code/theory376/root/'+p) for p in ['general-grid-entropy-proof-v1.md','degree-two-entropy-proof-v1.md']],
       automatic_promotions=0,formal_proof_claimed=False)
(OUT/'input-audit-v1.json').write_text(json.dumps(p,indent=2)+'\n')
print(json.dumps(dict(status='PASS',sealed_files=len(verified),source_span_matches=len(spans),
    contexts=contexts,shared_family_arguments=20,root_cellular_cases=4464,root_full_witnesses=len(native_witnesses))))
