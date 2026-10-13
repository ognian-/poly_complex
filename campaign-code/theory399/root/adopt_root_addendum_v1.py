"""Explicit root adoption of the sealed changed-receiver review; append-only."""
import copy,hashlib,json
from pathlib import Path
R=Path(__file__).resolve().parents[3];D=R/'campaign-code/theory399';H=D/'root'
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(name,obj):
 p=H/name;assert not p.exists();p.write_text(json.dumps(obj,indent=2,sort_keys=True,ensure_ascii=False)+'\n');return pin(p)
a=D/'surprise-integral-review/root-addendum';j=json.loads((a/'advisory-packet-v1.json').read_text())
for k in ['derivations','probe','service_calls','service_independent','source_and_geometry','consumer_questions']:
 p=j[k];assert pin(R/p['path'])==p
text='''# Theory399 root additive mathematical adjudication

This supplements, preserves and adopts mathematical-adjudication-v1.md.
Root read the sealed surprise-integral-review/root-addendum derivation and
actual changed-receiver results. Its exact Krylov ranks 5, 9, 9 refine the
six-label first-moment rank5 to minimal finite linear time-invariant memory9.
The explicit nine-dimensional invariant realization and z=4 resolvent are
accepted. Initial hidden response and the positive Gram remain required.
The two positive wrap couplings remain; this does not give the original
seven-edge native graph, state, clock, or microscopic history. This observer
is outside the separate service raw-hidden-dimension6 limit.

The reduced Palm versus full conditional DPP distinction in the earlier root
decision is confirmed on fresh triple blocks. Full conditioning on singleton
blocks is unchanged; selected nonsingleton blocks obstruct the chain square.
The published v1 probe remains historical evidence with this qualification.
The J11 finite-rational-point bound now explicitly includes the inherited Weil
polynomial and nonzero torsion-class provenance pinned by the addendum. No
all-Chow, all-fields or characteristic-zero conclusion is imported.

The changed hidden5 public service input has minimal memory5 and chosen
integral index12; independent z=2 reconstruction and six hostile controls
support the declared bounded checker. Five strict service contracts and the
actual runtime review are accepted for subsequent root publication:205 total
checked services,0 new native rules/interfaces. Deterministic trajectory
availability holdouts,39 states,78 traces and40 calls give four executed
families, training ESS0 and no evidence of learned ranking improvement.
No full original binding, broader parent or standing hard gate is closed.
'''
p=H/'mathematical-adjudication-v2.md';assert not p.exists();p.write_text(text)
old=H/'selected-records-input-v1.json';s=json.loads(old.read_text());s['previous_selection']=pin(old);s['previous_decisions']=s['root_decisions'];s['root_decisions']=pin(p);s['fresh_reviews'].append(pin(a/'advisory-packet-v1.json'))
for r in s['records']:
 r['evidence'].append(pin(p));r['current_guard_adjudication']=pin(p)
 if r['ordinal'] in [56,66,72,75]:r['evidence'] += [pin(a/'advisory-packet-v1.json'),pin(a/'derivations-v1.md')]
 if r['ordinal']==56:
  r['statement']='The declared six-label Work2 compression has two positive wrap couplings beyond the original seven-edge native grid. Exact hidden Krylov ranks5,9,9 give minimal finite linear time-invariant memory9, with an explicit realization and z=4 resolvent. The exact cable comparison retains all85 linear marks and full84-constraint energy with shifted graph periods; it does not identify the native metric or clock.'
  r['next_exact_test']='Compose the explicit nine-memory realization with an original native metric/state and physical-clock map accounting for both wrap couplings and all84 marked constraints; test arithmetic action and retained initial history together.'
  r['guards'].append('Nine-state minimality is finite linear time-invariant minimality for this declared six-label quotient. It is outside the separate service raw-hidden-dimension6 budget.')
  r['evidence'].append(pin(a/'probe-output-v1.json'))
 if r['ordinal']==66:r['evidence'].append(pin(a/'source-and-geometric-input-pins-v1.json'))
 if r['ordinal']==72:
  r['statement']+=' Full conditioning on singleton blocks leaves K unchanged; a selected nonsingleton block gives a nonconstant Kfull1 and the chain obstruction. Fresh triple-block controls verify both branches.'
  r['evidence'].append(pin(a/'probe-output-v1.json'))
print(json.dumps(write('selected-records-input-v2.json',s)))
