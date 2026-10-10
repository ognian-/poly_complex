"""A changed producer necessitates this new geometric naturality test."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone
import gzip,json,sys
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
def read(p):
 b=p.read_bytes();return json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),sha256=sha256(b).hexdigest(),bytes=len(b))
goal=read(O/'power-naturality-independent-goal-v1.json')
for p in goal['changed_input']:assert pin(R/p['path'])==p
old=R/'campaign-code/theory367/continuity-prep/punctured-skeleton-chain-shadow-v1'
source=read(old/'source95-primal-dual-tables-v1.json.gz')
chain=read(old/'Q-chain-map-columns-v1.json.gz')
tables=read(R/'campaign-code/theory368/root/actual-power-chain-columns-v3.json.gz')
power2=next(row for row in tables['rows'] if row['power']==2)
beta=next(row for row in source['classes'] if row['label']=='beta_1')
cell=next(c for c in chain['columns'] if c['degree']==3 and c['inserted_beta_v']==0)
assert cell['torus_axes']==[1,2]
B=dict(cell['X_chain']);dual=dict(beta['actual_X_cochain'])
ordinary_beta=sum(v*dual.get(a,0) for a,v in B.items())
actual={}
for a,v in B.items():
 for b,w in power2['columns']['3'][a]:actual[b]=actual.get(b,0)+v*w
actual={a:v for a,v in actual.items() if v}
actual_period=sum(v*dual.get(a,0) for a,v in actual.items())
naive_period=8*ordinary_beta
assert (naive_period,actual_period,naive_period-actual_period)==(0,1,-1)
context=read(R/'campaign-code/theory368/scope-design/geometry-context-v1.json')
metadata=read(R/'campaign-code/theory368/scope-design/runs/metadata-arm-v1/receipt.json')
mw={r['request_id']:r['raw'] for r in metadata['requests']}
affected=[]
for fid in ['t367-full95-integral-truncated-Milnor-adapter',
 't367-faithful-receiver-ring-return-and-equivariant-normalization',
 't367-full95-punctured-torus-three-skeleton-pinch-hypothesis']:
 for rr in context['operative_facet_records'][fid]['owner_receiver_interpretations']:
  affected.append(dict(parent=rr['parent'],facet_id=fid,
   full_original_interpretation_ref=rr['full_interpretation'],parent_closed=False,
   actual_current_watch=mw['facet.'+fid],current_watch_boundary='metadata-only; root fullSource later watch owed',
   substantive_attempt=dict(kind='construction',
    receiver_local_work='For the actual f, naive P2 (degree2 on every graph loop and every torus factor) acts by8 on Q degree3. The actual f2 on X gives beta1 period1 on B0, while beta1(B0)=0. On the chosen Q cell mapped to B0, the cohomological naturality square therefore has defect -1. The continuous singular DGA producer remains valid, but is not equivariant for this scalar power action.',
    evidence=[pin(O/'power-naturality-independent-goal-v1.json'),*goal['changed_input'],
      pin(R/'campaign-code/theory368/root/actual-power-chain-columns-v3.json.gz'),
      pin(old/'source95-primal-dual-tables-v1.json.gz'),pin(old/'Q-chain-map-columns-v1.json.gz')],
    authority='Exact necessary-input period calculation plus written power-action argument; scoped naive Q naturality obstruction, root adjudication pending',
    atlas_disposition='bounded-obstruction',
    remaining_operand='Supply a different explicitly non-scalar Q action and a marked naturality square if desired. The root obstruction rules out EVERY injective degree-preserving arithmetic-Frobenius equivariant KM embedding in characteristic2; a different topological action is not thereby ruled out.',
    reopening_conditions=['Changed Q marking or actual non-scalar action supplied; different coefficient/endofunctor receiver with its exact power action.',
     'Do not reopen arithmetic Frobenius for a non-power-of-two m over the fixed characteristic2 field.'],
    changes=dict(lines=['original-poly','KM','geometry'],inputs=[p['path'] for p in goal['changed_input']],
      commitment_ids=sorted({r['parent'] for r in context['operative_facet_records'][fid]['owner_receiver_interpretations']})),blocked=False)))
result=dict(schema='Theory368GeometryChangedPowerNaturalityPass-v1',status='PASS',automatic_promotions=0,
 frozen_at_utc=datetime.now(timezone.utc).isoformat(),independent_goal=pin(O/'power-naturality-independent-goal-v1.json'),
 code=pin(Path(__file__)),Q_degree3_cell=cell['Q_address'],graph_mark=chain['graph_generators'][cell['graph_index']],
 naive_P2_period=naive_period,actual_f2_period=actual_period,naturality_defect=-1,
 full_actual_X_chain=[[a,v] for a,v in sorted(actual.items())],affected_receiver_applications=affected,
 power_guard='All positive integers define topology maps; actual F2 Frobenius iterations only for powers of2.',
 scope='Only naive scalar graph/torus Q action excluded. New f and its strict singular-cochain producer are unaffected.',
 all_broad_parent_tests_preserved=True,root_adjudication_pending=True,full_Source_watch_still_pending=True,
 new_obligation=dict(question='Can a different marked non-scalar Q self-action retain the actual root-boundary power matrix and admit a naturality square?',
   parent='compiler-global-retained-choice',status='pending',test='Construct actual continuous marked Q action and cohomological/singular naturality square, with no Frobenius scalar cast.'))
with (O/'changed-power-naturality-receipt-v1.json').open('x') as f:json.dump(result,f,indent=2,sort_keys=True);f.write('\n')
print(dict(status='PASS',naive_P2_period=naive_period,actual_f2_period=actual_period,defect=-1,affected_incidences=len(affected)))
