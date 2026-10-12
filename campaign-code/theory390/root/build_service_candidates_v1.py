"""Prepare exact callable contracts; this file does not admit a registry."""
import copy
import hashlib
import json
from pathlib import Path

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory390/'


def read(p): return json.loads((R/p).read_bytes())
def pin(p):
    path = Path(p)
    if not path.is_absolute(): path = R/path
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(R)), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
def write(p, x):
    b = (json.dumps(x, indent=2, sort_keys=True)+'\n').encode()
    f = R/p
    if f.exists(): assert f.read_bytes() == b, 'Immutable candidate changed: '+p
    else: f.write_bytes(b)
    return pin(p)


fixtures = {}
checks = read(D+'root/experiments/service-validation-v1.json')['tests']
for name, testid in [('positive-hostile','positive-reject-negative-metric'),
                     ('positive-infeasible','positive-unique-negative-section-infeasibility'),
                     ('compression-changed','compression-gasket-changed-metric'),
                     ('compression-hostile','compression-reject-rank')]:
    case = next(t for t in checks if t['id']==testid)
    fixtures[name] = write(D+'root/experiments/'+name+'-public-input-v1.json',case['input'])
for name, z in [
    ('primitive-positive',dict(schema='PrimitivePolarizedOrbitInput-v1',n=7,q=3,a=1,primitive_factors=[7])),
    ('primitive-hostile',dict(schema='PrimitivePolarizedOrbitInput-v1',n=7,q=1,a=1,primitive_factors=[7])),
    ('k3-positive',dict(schema='K3ActualExtensionRequest-v1',receiver='theory389-literal-K3-D-C0-minus-C1',polarization_type=[1,1],extension='nonzero-xi-tensor-s')),
    ('k3-hostile',dict(schema='K3ActualExtensionRequest-v1',receiver='theory389-literal-K3-D-C0-minus-C1',polarization_type=[1,1],extension='nonzero-xi-tensor-s',claim_full_p=True))]:
    fixtures[name] = write(D+'root/experiments/'+name+'-public-input-v1.json',z)

rows = []
def add(sid, name, script, inschema, outschema, positive, changed, hostile, dependencies, evidence, guards, timeout=120, environment='sage', sources=()):
    rows.append(dict(id=sid,name=name,input_schema=inschema,output_schema=outschema,
        implementation=pin(script),arguments=['--input','{input}'],environment=environment,
        dependencies=[pin(p) for p in sorted(set(dependencies)) if p!=script],
        evidence=[pin(p) for p in evidence],guards=guards,
        positive_example=pin(positive),changed_example=pin(changed),hostile_example=pin(hostile),
        max_input_bytes=4_000_000,timeout_seconds=timeout,
        capability='checked-instance',native_source_port=False,native_composable=False,
        automatic_promotions=0,source_mechanisms=list(sources),
        command='python3 apoly/checked_source_service_qualified.py execute '+sid+' --input PATH.json',
        authority='Receiver-local written proof and exact computation; current candidate contract requires separate root admission.'))

base = ['campaign-code/theory361/run-python.sh']
metric = ['campaign-code/theory387/root/metric_profile_service_v1.py']
geo_proofs=[D+'geometry/geometry-derivations-v1.md',D+'review-geometry-root/review-v1.json',D+'root/geometry-scale-adjudication-v1.md']
root_proofs=[D+'root/root-derivations-v1.md',D+'review-geometry-root/review-v1.json',D+'root/geometry-scale-adjudication-v1.md']
add('t390-positive-chain','Positive retained graded chain section and exact cone certificate',D+'root/positive_public_service_v1.py',
    'PositiveChainSectionInput-v1','PositiveChainSectionResult-v1',D+'root/experiments/edge-input-v1.json',D+'root/experiments/gasket-0-first-input-v1.json',fixtures['positive-hostile']['path'],
    base+metric+[D+'root/positive_chain_service_v1.py','campaign-code/theory389/root/chain_composition_service_v1.py'],
    root_proofs+[D+'root/experiments/service-validation-v1.json','campaign-code/theory390/trajectory-review/positive-wrapper-validation-v1.json'],
    ['Exact rational graded chain data, positive-definite metric, an already feasible signed chain section, and nonnegative stochastic degree-zero projection.',
     'Only degree-zero section entries are constrained probabilities. Feasible optimality or unique-section infeasibility is certified exactly; numerical proposal exhaustion is checked-partial.',
     'No integral/equivariant section or original geometric/operator realization is inferred.'],timeout=300,sources=['2609.34751'])
add('t390-compression-metric','Marked metric inverse-compression defect',D+'root/compression_metric_service_v1.py',
    'MetricCompressionDefectInput-v1','MetricCompressionDefectResult-v1',D+'root/experiments/compression-gasket-input-v1.json',fixtures['compression-changed']['path'],fixtures['compression-hostile']['path'],
    base+metric,root_proofs+[D+'root/experiments/service-validation-v1.json'],
    ['Finite rational positive-definite metric and full-rank marked embedding, dimensions at most64.',
     'Non-strict positive-similarity spectral bound; no Euclidean numerical-range, unbounded-domain or geometric metric identification.'],sources=['2609.16708v1'])
closure=read(D+'root/cube-dependency-closure-v1.json')
add('t390-cube-scale','Actual Work2 cube scale subcomplex and integral indices',D+'root/cube_scale_service_v1.py',
    'ActualCubeScaleInput-v1','Theory390ActualCubeScaleAttachment-v1',D+'root/experiments/cube-service-positive-input-v1.json',D+'root/experiments/cube-service-changed-input-v1.json',D+'root/experiments/cube-service-hostile-input-v1.json',
    base+[p['path'] for p in closure['repository_modules']]+closure['explicit_data'],root_proofs+[D+'root/experiments/service-validation-v1.json'],
    ['Actual addressed coordinate cube with one to three sorted distinct axes and origin in the3-period cell grid.',
     'Integral symmetric subcomplex has H0 image2^dimension Z; full85/95 attachments and arbitrary metric adjoints remain separate.'],sources=['Lang1998'])
geo_deps=base+[D+'geometry/primitive_orbit_service_v1.py',D+'geometry/k3_extension_service_v1.py']
add('t390-primitive-orbit-norm-guard','Primitive cyclotomic polarized orbit norm',D+'root/geometry_public_service_v1.py',
    'PrimitivePolarizedOrbitInput-v1','PrimitivePolarizedOrbitResult-v1',fixtures['primitive-positive']['path'],D+'root/experiments/primitive-public-input-v1.json',fixtures['primitive-hostile']['path'],geo_deps,
    geo_proofs+[D+'trajectory-review/geometry-wrapper-validation-v1.json'],
    ['Strict bounded integer primitive cyclotomic action, unit exponent and transitive arithmetic inverse-pair orbit.',
     'A supplied primitive-factor declaration is a hypothesis, not a constructed geometric marking. Actual CM7/prime-Jacobian bindings have separate written authority.'])
add('t390-actual-k3-extension-ext-evaluation','Actual retained K3 extension Ext and evaluation dimensions',D+'root/geometry_public_service_v1.py',
    'K3ActualExtensionRequest-v1','K3ActualExtensionResult-v1',fixtures['k3-positive']['path'],D+'root/experiments/k3-public-input-v1.json',fixtures['k3-hostile']['path'],geo_deps,
    geo_proofs+[D+'trajectory-review/geometry-wrapper-validation-v1.json'],
    ['Literal retained K3 D, nonzero extension, positive bounded integral polarization type on actual product elliptic abelian variety.',
     'Ext dimensions rely on the written geometric construction. Diagonal evaluation and semiregularity require g>=2. No numeric Cech class or source full-p object is produced.'])
contract=read(D+'analytic/callable-contracts-v1.json')
for s in contract['services']:
    name=s['id'].removeprefix('t390-analytic-').removesuffix('-checker')
    add(s['id'],'Theory390 '+name+' certified receiver checker',D+'root/analytic_public_service_v1.py',
        s['schema'],s['schema'].removesuffix('-v1')+'Result-v1',D+'analytic/'+name+'-input-v1.json',s['valid_changed_input']['path'],s['hostile_input']['path'],
        base+[D+'analytic/checks_v1.py',D+'analytic/physical_v1.py',D+'analytic/law_v1.py'],
        [D+'analytic/primary-proofs-v1.md',D+'analytic/validation-v1.json',D+'analytic/callable-contracts-v1.json'],
        [s['domain'],s['guards'],'Exact source, state, domain and independence premises remain operative. Numerical intervals have exact rational outward endpoints. Infinite/geometric claims require their separate written proofs.'],timeout=300)
tag=read(D+'integral-history/service-proposals-v1.json')['services'][0]
add(tag['id'],'Specified retained tag machine with exact stack transitions',tag['script']['path'],tag['input_schema'],tag['output_schema'],tag['positive_input']['path'],tag['changed_input']['path'],tag['hostile_input']['path'],[],
    [D+'integral-history/integral-derivations-v1.md',D+'integral-history/full-native-inverse-audit-v1.json',D+'integral-history/validation-v1.json'],
    [tag['guard'],'This executes the specified finite machine on initialized words. It does not register a native atlas Source rule, arbitrary-state total macro or physical ODE map.'],timeout=60,environment='python',sources=['OpenAI-math-376','OpenAI-math-44'])
assert len(rows)==len({x['id'] for x in rows})==12
old=read('atlas-deltas/theory389/checked-source-services-v1.json')
write(D+'root/proposed-service-registry-v1.json',dict(schema='Theory390CandidateCheckedServiceRegistry-v1',
    previous_registry=pin('atlas-deltas/theory389/checked-source-services-v1.json'),
    inherited_services=len(old['services']),new_services=len(rows),services=old['services']+rows,
    receiver_qualifications=old['receiver_qualifications'],required_qualification_service_ids=old['required_qualification_service_ids'],
    root_adjudicated=False,automatic_promotions=0,native_ports=0))
print(json.dumps(dict(status='candidate-contracts-frozen-not-admitted',new_services=12,total=177)))
