from pathlib import Path
from hashlib import sha256
import json,gzip
R=Path(__file__).resolve().parents[3];D='campaign-code/theory386/';O=D+'root/'
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
p=D+'review-geometry/coverage-family-review-v1.json';d=read(p);rows=[]
for i,q in enumerate(d['facet_reviews']):
 if 'nearby CM/brane'not in q['qualification']:continue
 fid=q['facet_id']
 if fid=='370-frontier-certified-Gamma-normalization-DAG':
  application='The actual peer reviewed v2 Euler DAG meets this exact finite cost/error completion test. Eight local bindings are completed inputs, while their broader parents and other facets remain open.'
 elif 'Gamma-twist' in fid:
  application='Reviewed positive-real numerical normalization is available, but neither the arithmetic plus/minus field twist nor composite15 reflex/H1/cycle data is computed by it. CM15 parity now rejects the historical even/even reference, with odd/odd replacement only a candidate.'
 elif 'Nielsen' in fid:
  application='The actual ruled chart and history-retaining Heisenberg bundle are available. Neither identifies the full alpha+dx/2 metric, primitive period, two-torsion flat line or degree2 alternative with an original heat/Gamma map.'
 elif 'cocycle' in fid:
  application='The full addressed signed cubical power composition supplies coefficient-correct maps on declared powers with81 relative marks. The retained nontrivial geometric deck lift carry still prevents inferring a based or original-history action.'
 elif any(s in fid for s in ['metric','spin','normal-coordinate']):
  application='Actual local ruled branch derivatives and weighted Work2 minimizers are now supplied. Metric transport still requires the full (DF)^T(g at F)DF, prior and chart compatibility; determinant one or a unique discrete minimum supplies no normal chart or geometric/Markov intertwiner. The CIR metric explicitly adds independent noise.'
 else:
  application='The reviewed three-branch local Hamiltonian routes embed into the actual ruled surface using the enlarged injective theta chart, with full nonlinear third jets and singular law retaining discrete history. Historical global371 S+1/inverse, all transitions, analytic remainder, native and categorical requirements remain unsupplied.'
 rows.append(dict(facet_id=fid,literal_receiver=dict(manifest=pin(p),json_pointer='/facet_reviews/'+str(i),full_record_preserved=True),geometry_binding_ordinals=q['bindings'],reviewed_receiver_application=application,remaining_operand=q['current_reviewed_residual'],whole_local_test_completed=fid=='370-frontier-certified-Gamma-normalization-DAG',original_literal_guards_retained=True,independent_experiment_per_binding=False,automatic_promotions=0))
assert len(rows)==16
out=dict(schema='RootPostchangePeerApplications-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,rows=rows,proof=pin(O+'postchange-peer-applications-v1.md'),peer_reviews=[pin(D+x)for x in ['review-analytic/review-v1.json','review-analytic/fullreview-v1.md','review-integral/review-v1.json','review-integral/chart-domain-correction-v1.md','review-prismatic/review-v1.json','review-prismatic/surprise-proof-v1.md']],exact_local_completion=pin(O+'local-normalization-completion-v1.json'),all_original_contexts_retained=True)
b=(json.dumps(out,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();f=R/O/'postchange-peer-applications-v1.json';assert not f.exists();f.write_bytes(b);print(len(rows))
