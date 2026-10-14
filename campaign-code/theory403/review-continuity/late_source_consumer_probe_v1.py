"""Prospective current conditional-fibre source probe for three omitted consumers."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
import importlib.util,json
R=Path(__file__).resolve().parents[3];D=R/'campaign-code/theory403';O=Path(__file__).parent
spec=importlib.util.spec_from_file_location('f',D/'root-cantor/integer_filter_v1.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R))if p.is_relative_to(R)else '../poly-assist/sources/arxiv/2609.14957v1/source/main.tex',bytes=len(b),sha256=sha256(b).hexdigest())
def ref(p,q=''):return dict(manifest=pin(p),json_pointer=q,full_record_preserved=True)
A,q,h=m.transition();groups=[list(range(40)),list(range(40,81))];law=lambda j:tuple(F(sum(A[i][j]for i in g),q)for g in groups)
a,b=next((a,b)for a in groups[0]for b in groups[0]if law(a)!=law(b));outputs=[]
for j in [a,b]:
 counts=[0]*81;counts[j]=1;out=m.execute(dict(schema='Theory403IntegerFilterRequest-v1',partition=groups,counts=counts,history=[0]));assert tuple(map(F,out['next_coarse_law']))==law(j);outputs.append(out)
counts=[0]*81;counts[a]=2;counts[b]=3;out=m.execute(dict(schema='Theory403IntegerFilterRequest-v1',partition=groups,counts=counts,history=[0]));assert tuple(map(F,out['next_coarse_law']))==tuple((2*x+3*y)/5 for x,y in zip(law(a),law(b)))
probe=dict(schema='Theory403FreshConditionalFibreProbe-v1',status='PASS',partition=groups,same_observed_label=0,distinct_point_states=[a,b],next_coarse_laws=[list(map(str,law(a))),list(map(str,law(b)))],two_three_mixture=list(out['next_coarse_law']),conditional_fibre_averaging_verified=True,memoryless_all_initial_coarse_cast_rejected=True,original_transition_denominator=q,original_step=str(h),source=pin(R.parent/'poly-assist/sources/arxiv/2609.14957v1/source/main.tex'),source_lines=[480,660],source_local_hypotheses='The paper is a graph-history model. Only the exact law-of-total-probability mechanism is reapplied to the supplied original81-state stochastic matrix. Its graph-specific asymptotic/local-admissibility theorem is not transferred.',implementation=pin(D/'root-cantor/integer_filter_v1.py'),native_ports=0,automatic_promotions=0)
p=O/'conditional-fibre-probe-v1.json';p.write_text(json.dumps(probe,indent=2)+'\n')
sel=json.loads((D/'root/selected-records-input-v1.json').read_bytes());old=R/'campaign-code/theory402/review-continuity/source-consumer-probes-v1.json';oldrows=json.loads(old.read_bytes())['rows'];rows=[]
for n in [56,61,72]:
 c=sel['records'][n-1];i=next(i for i,r in enumerate(oldrows)if r['source_id']=='2609.14957v1-conditional-fibre-law'and r['consumer_test_ordinal']==n)
 application={56:'The actual original Work2 integer posterior preserves the distinct conditional fine laws and their exact2:3 mixture. Replacing the retained count vector by its current coarse label loses the next law.',61:'The finite conditional-fibre counterexample supplies a necessary state-retention guard for the proposed cable comparison. The cable also has retained interior initialization. A map between these conditional laws and the actual cable disintegration is missing; the graph-only receiver separately kills the original degree-two cups.',72:'The original81-state posterior now executes the source conditional-fibre averaging identity. This provides retained count operands for the four-DPP observation receiver, without establishing its changed partition positivity, invariant spans or higher-dimensional cup realization.'}[n]
 rows.append(dict(source_kind='supplemental',source_id='2609.14957v1-conditional-fibre-law',consumer_test_ordinal=n,full_inherited_source_consumer=ref(old,'/rows/'+str(i)),source_prospective_investigation=ref(p),receiver_specific_application=application,current_root_record=ref(D/'root/selected-records-input-v1.json','/records/'+str(n-1)),remaining_exact_source_operand=c['remaining_operand'],next_exact_test=c['next_exact_test'],independent_execution_credit=0,shared_experiment_family='conditional-fibre-original81-changed-two-priors',source_action_closed=False,automatic_promotions=0))
(O/'late-source-consumer-passes-v1.json').write_text(json.dumps(dict(schema='Theory403LateConditionalFibreConsumers-v1',rows=rows,shared_probe=pin(p),mathematical_families=1,whole_parent_closed=False,automatic_promotions=0),indent=2)+'\n')
print(json.dumps(probe,indent=2))
