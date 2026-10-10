"""Root's explicit provisional whitelist; admission waits for fresh reviews."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,x):
 b=(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode();f=R/p
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
# These identifiers were selected by root after reading the complete derivations.
analytic={
 'literal-twisted-coefficient-receiver':(['gamma-native-finite-ancilla','rdic-normalized-diffuse-gamma','group-tree-path-presentation'], 'Original81 state, conditional expectation, Sobolev core, native seams and whole initialized history; central degrees outside the band and multiplication recovery remain.'),
 'normal-S-range-log7':(['gamma-native-finite-ancilla','gamma-relative-optimal-entropy','rdic-normalized-diffuse-gamma'],'Sharp range entropy constant and original81/core comparisons remain; normal support/order conventions and the conditional reference are retained.'),
 'strict-reset-two-degree7-choices':(['gamma-relative-optimal-entropy','gamma-native-finite-ancilla','376-fold-full-tail-history'],'Select and compare a full-law/native marked-history action; finite moments do not select its degree7 extension.'),
 'practical-whole-clock-Gamma-evaluator':(['foxh-positive-heat-producer','gamma-stein-jump','eml-generator-laws'],'Extend the outward evaluator to requested parameters/error with actual normalization, derivative and native law/state attachment; measured cost is input-specific.'),
 'actual64atom-whole-observer-loss':(['foxh-positive-heat-producer','gamma-stein-jump','rdic-normalized-diffuse-gamma'],'Construct an actually accurate practical finite producer and whole-observer certificate, keeping physical shape and distinct tails.'),
 'correctly-inverseweighted-damped-Stein':(['gamma-stein-jump','foxh-positive-heat-producer','eml-generator-laws'],'Construct usable inverse-weighted evaluator/law attachment and characterize a full parameter family; only fixed parameters, finite mixtures or an integrable squared envelope are admitted.'),
 'actual-band-cb-sector-component':(['gamma-native-finite-ancilla','rdic-normalized-diffuse-gamma','ricci-spectral-rdic-bridge'],'Uniform increasing-band/global cb calculus and original81 core/state map; the twelve-term band bound is not a global constant.'),
 'actual-recorder-free-central-state-comparison':(['gamma-native-finite-ancilla','rdic-normalized-diffuse-gamma','376-object-retained-transition','376-fold-full-tail-history','group-tree-path-presentation'],'A global/initialized stationary law and original81/native state/reference/core/forcing comparison; actual normalized corners are distinct carriers.'),
 'finite-defect-and-reverse-Lipschitz-hostiles':(['gamma-relative-optimal-entropy','gamma-native-finite-ancilla','rdic-normalized-diffuse-gamma'],'A receiver-correct two-sided metric quotient or different observer, controlled absolute entropy and the original native analytic domains.')}
rows=[]
for c in read('campaign-code/theory372/analytic/candidates-v1.json')['candidates']:
 short=c['candidate_id'].removeprefix('t372-analytic-');assert short in analytic
 ps,remaining=analytic[short]
 rows.append(dict(id=c['candidate_id'],statement=c['statement'],parents=ps,guards=['Actual finite-tracial coefficient receiver, normalized trace and declared conditional expectation; finite-tracial ancillas only for the concrete complete inequalities.','Literal seven marks and transported corner marks; no original81/native input inferred.','Full domains, branch, variance, source foundations, corrected interval endpoints and mathematical limits in the root qualification and evidence are operative.'],remaining_operand=remaining,integration_lane='analytic',evidence=[pin('campaign-code/theory372/analytic/proofs-v1.md'),pin('campaign-code/theory372/analytic/exact-constructors-v1.json'),pin('campaign-code/theory372/analytic/outward-evaluator-v1.json')],record_kind='scoped-result'))
g=read('campaign-code/theory372/geometry/candidates-v1.json')
for kind in ['scoped','pending']:
 for c in g[kind]:
  rows.append(dict(id=c['id'],statement=c.get('statement',c.get('question')),parents=c['parents'],guards=c['guards'],remaining_operand=c['remaining_operand'],integration_lane='geometry',evidence=[pin('campaign-code/theory372/geometry/'+p) for p in c['evidence_paths']],record_kind='scoped-result' if kind=='scoped' else 'pending-question'))
for c in read('campaign-code/theory372/integral-history/candidates-qualified-v1.json')['records']:
 rows.append(dict(id=c['id'],statement=c['result'],parents=c['parents'],guards=[c['receiver_guards']],remaining_operand=c['next_actual_test'],integration_lane='integral-history',evidence=c['evidence'],record_kind='scoped-result',formal_verification_claimed=bool(c['formal_authority'])))
# Each unfinished result receives a literal successor question. It is not a
# second mathematical family or training example.
for r in list(rows):
 if r['record_kind']!='scoped-result':continue
 rows.append(dict(r,id=r['id'].replace('t372-','t372-frontier-',1),statement=r['remaining_operand'],record_kind='pending-question',formal_verification_claimed=False,scoped_producer=r['id']))
# Orthogonal lead found while considering the actual q5 curve producer. Only
# this prospective question is admitted here; no source theorem is asserted.
rows.append(dict(id='t372-frontier-symmetric-products-object-per-dimension',record_kind='pending-question',statement='Investigate actual symmetric powers of the supplied genus-two C5 curve, divisor addition, Abel-Jacobi maps and stable-range projective bundles as retained algebraic objects per dimension. Compare original poly boundary/deck/law tensors and group/Fold/Gamma receivers explicitly.',remaining_operand='Pin primary symmetric-product/Abel-Jacobi proofs and construct actual law/transition maps with original boundary, coefficient, prior and polarization guards; matching dimension or fundamental-group rank does not supply the original receiver.',parents=['object-variety-law-adapter','376-object-retained-transition','object-jacobian-metric-gamma-rdic','group-tree-path-presentation','hsi-polynomial-fibre-fold'],guards=['A prospective source/receiver question only; no new algebraic object comparison proved.','Use actual C5, retained basepoint and divisor-addition variance; original punctured-poly cycles and boundary data remain distinct.'],integration_lane='geometry',evidence=[pin('campaign-code/theory372/geometry/CM15-actual-curve-quotients-positive-Fermat-bridge-v1.json')]))
assert len(rows)==68 and len({r['id'] for r in rows})==68
freeze('campaign-code/theory372/root/provisional-selection-v1.json',dict(schema='RootProvisionalSelection-v1',records=rows,root_read_derivations=True,admitted=False,fresh_reviews_required=True,automatic_promotions=0))
print(json.dumps(dict(status='PROVISIONAL-ONLY',records=len(rows),scoped=sum(r['record_kind']=='scoped-result' for r in rows))))
