"""Assemble exact candidate transport rows; independent runtime/root admission remain required."""
from pathlib import Path
from hashlib import sha256
import json,copy
R=Path(__file__).resolve().parents[3];D='campaign-code/theory389/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p);p=p.relative_to(R) if p.is_absolute() else p;b=(R/p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
rows=copy.deepcopy(read(D+'root/root-service-proposals-v1.json')['services'])
for c in read(D+'analytic/callable-contracts-v1.json')['contracts']:
 mode=c['id'].split('-')[-1]
 rows.append(dict(id=c['id'],name='Checked '+mode+' analytic receiver',capability='checked-instance',input_schema=c['schema'],output_schema='Theory389AnalyticCheckedResult-v1',
 implementation=pin(D+'root/analytic_service_adapter_v1.py'),arguments=['--mode',mode,'--input','{input}'],environment='sage',max_input_bytes=4000000,timeout_seconds=200,
 dependencies=[pin(D+'analytic/checks_v1.py'),pin('campaign-code/theory361/run-python.sh'),pin('campaign-code/theory358/run-python.sh')],
 evidence=[pin(D+'analytic/primary-proofs-v1.md'),pin(D+'review-analytic-scale/seal-v1.json')],
 guards=['Exact receiver schema and rational-string inputs; checked finite parameter budget only.','Physical state, original generator/domain, central Fourier and whole-law identifications retain their written guards.','Thorin: at most8 c values in(0,128], clock in(0,128], low in[2^-64,1), cutoff in(1,128]; Heisenberg: at most64 integral character pairs with absolute values<=1000000.'],
 positive_example=pin(c['example_input']['path']),native_source_port=False,native_composable=False,automatic_promotions=0,source_mechanisms=[],authority='Reviewed scoped mathematics; candidate callable transport, pending independent public registry review.',command='python3 apoly/checked_source_service_qualified.py execute '+c['id']+' --input PATH.json'))
c=read(D+'integral-history/service-proposals-v1.json')['services'][0]
rows.append(dict(id=c['id'],name='Integral Heisenberg affine bar-cycle integration',capability='checked-instance',input_schema=c['input_schema'],output_schema=c['output_schema'],
 implementation=pin(c['script']['path']),arguments=['--input','{input}'],environment='python',max_input_bytes=40000,timeout_seconds=20,dependencies=[],evidence=[pin(D+'integral-history/heisenberg-geometric-straightening-v1.json')],
 guards=['Normalized integral bar3cycle of at most64 nonzero terms; bounded integer group coordinates and coefficients; orientation dx^dy^dz.','A signed smooth-singular cycle is not asserted to be a nonoverlapping cellular triangulation; original Work2 map is not inferred.'],
 positive_example=pin(c['positive']['path']),changed_example=pin(c['changed']['path']),hostile_example=pin(c['hostile']['path']),native_source_port=False,native_composable=False,automatic_promotions=0,source_mechanisms=[],authority='Root mathematical review and independent registry transport review pending.',command='python3 apoly/checked_source_service_qualified.py execute '+c['id']+' --input PATH.json'))
assert len(rows)==len({r['id'] for r in rows})==10
p=R/D/'root/service-candidates-v1.json';p.write_text(json.dumps(dict(schema='Theory389CheckedServiceCandidates-v1',services=rows,automatic_promotions=0,root_adjudicated=False),indent=2,sort_keys=True)+'\n')
print(json.dumps({'candidate_services':len(rows),'registry_total_if_admitted':165,'root_adjudicated':False}))
