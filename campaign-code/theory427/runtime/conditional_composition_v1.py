"""Two-node C49 checked-service binding; no generic or native construction AST."""
from pathlib import Path
from hashlib import sha256
import json, subprocess, sys, tempfile
ROOT = Path(__file__).resolve().parents[3]
SERVICE = 'campaign-code/theory427/root/c49_expanded_observer_v1.py'
SERVICE_SHA256 = '3e5b9c0cf6eb7885ec7d5ccdc7d3f25b2e4828a10ceb3417479ab7b7b1b5d132'
RECEIVER = 'actual-C49-saturated-eight-geometric-cycles-three-periods'
GUARDS = [
    'Exact saturated eight-cycle lattice and three named actual periods only.',
    'Inverse uniqueness is conditional on actual period enclosure provenance and lattice membership.',
    'No inverse existence certificate, full98 operator, original marking or algebraic-cycle producer.',
    'Forward-generated boxes retain their service provenance; this software binding does not strengthen the inverse authority.',
]
def need(ok, message):
    if not ok:
        raise ValueError(message)
def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()
def parse(raw):
    need(len(raw) <= 24000, 'Input byte cap24000')
    def unique(pairs):
        out = {}
        for key, value in pairs:
            need(key not in out, 'Duplicate JSON field')
            out[key] = value
        return out
    return json.loads(raw, object_pairs_hook=unique,
                      parse_constant=lambda x: (_ for _ in ()).throw(ValueError('Nonfinite JSON')))
def service_pin():
    need(sha256((ROOT / SERVICE).read_bytes()).hexdigest() == SERVICE_SHA256,
         'Changed pinned C49 service')
def validate(request):
    need(type(request) is dict and set(request) == {'schema','receiver','nodes','terminal_claim'},
         'Exact composition fields required')
    need(request['schema'] == 'Theory427ConditionalCompositionRequest-v1' and request['receiver'] == RECEIVER,
         'Wrong composition schema or receiver')
    need(request['terminal_claim'] == 'conditional-unique-candidate',
         'Only conditional uniqueness may be requested')
    nodes = request['nodes']
    need(type(nodes) is list and len(nodes) == 2, 'Exactly two nodes required')
    byid = {}
    for node in nodes:
        need(type(node) is dict and type(node.get('id')) is str and node['id'] in ['observe','invert'],
             'Only named observe/invert nodes supported')
        need(node['id'] not in byid, 'Duplicate node ID')
        byid[node['id']] = node
    need(set(byid) == {'observe','invert'}, 'Both nodes required')
    a,b = byid['observe'],byid['invert']
    need(set(a) == {'id','operation','receiver','coefficients','depends_on'} and
         set(b) == {'id','operation','receiver','bindings','depends_on'}, 'Exact node fields required')
    for n in nodes:
        need(n['receiver'] == RECEIVER, 'Wrong node receiver')
        need(type(n['depends_on']) is list and all(type(v) is str for v in n['depends_on']),
             'Dependency IDs required')
        need(len(n['depends_on']) == len(set(n['depends_on'])) and
             all(v in byid for v in n['depends_on']), 'Duplicate or unavailable dependency')
    # Explicit DAG check before execution, including self-cycles and out-of-order nodes.
    done = set()
    while len(done) < 2:
        ready = [k for k,n in byid.items() if k not in done and set(n['depends_on']) <= done]
        need(bool(ready), 'Cyclic dependency graph')
        done.update(ready)
    need(a['operation'] == 'geometric-period-forward-observer' and a['depends_on'] == [] and
         b['operation'] == 'period-box-conditional-inverse' and b['depends_on'] == ['observe'],
         'Unsupported operation or dependency binding')
    need(type(a['coefficients']) is list and len(a['coefficients']) == 8 and
         all(type(x) is int and abs(x) <= 1000000 for x in a['coefficients']), 'Bounded eight integer coefficients required')
    need(b['bindings'] == {'elliptic_pushforward':'observe.result.elliptic_pushforward',
                           'period_boxes':'observe.result.period_boxes'}, 'Exact output/input bindings required')
    return a,b

def run(request):
    observe,_ = validate(request)
    service_pin()
    requests = [dict(schema='Theory427ExpandedObserverRequest-v1',receiver=RECEIVER,
                     mode='forward',coefficients=observe['coefficients'])]
    outputs,trace = [],[]
    with tempfile.TemporaryDirectory(prefix='t427-conditional-') as temp:
        for step in range(2):
            req = requests[step]
            p = Path(temp) / (str(step)+'.json')
            p.write_bytes(canonical(req))
            service_pin()
            child = subprocess.run([sys.executable,'-B',str(ROOT/SERVICE),str(p)],cwd=ROOT,
                                   capture_output=True,text=True,timeout=90)
            service_pin()
            need(p.read_bytes() == canonical(req), 'Changed child request')
            need(child.returncode == 0, 'Child service refused: '+child.stdout[:500])
            out = parse(child.stdout.encode())
            need(out.get('receiver') == RECEIVER and type(out.get('automatic_promotions')) is int
                 and out['automatic_promotions'] == 0, 'Child receiver or authority mismatch')
            need(out.get('status') == ('CHECKED-INSTANCE' if step == 0 else 'UNIQUE-CONDITIONAL-CANDIDATE'),
                 'Unexpected child authority class')
            result = out['result']
            need(result.get('native_composable') is False, 'Unexpected native authority')
            outputs.append(out)
            trace.append(dict(node='observe' if step == 0 else 'invert',request=req,
                              request_sha256=sha256(canonical(req)).hexdigest(),
                              response_sha256=sha256(canonical(out)).hexdigest(),response=out))
            if step == 0:
                requests.append(dict(schema='Theory427ExpandedObserverRequest-v1',receiver=RECEIVER,
                                     mode='inverse',elliptic_pushforward=result['elliptic_pushforward'],
                                     period_boxes=result['period_boxes']))
    inv = outputs[1]['result']
    need(inv.get('existence_certified') is False and inv.get('interval_consistency_only') is True,
         'Conditional guard missing')
    need(inv['coefficients'] == observe['coefficients'], 'Roundtrip coefficient mismatch')
    return dict(schema='Theory427ConditionalCompositionResponse-v1',status='CHECKED-CONDITIONAL-COMPOSITION',
                receiver=RECEIVER,trace=trace,primitive_service_calls=2,roundtrip_coefficients_verified=True,
                candidate_coefficients=inv['coefficients'],existence_certified=False,
                conditional_statement=inv['conditional_statement'],retained_guards=GUARDS,
                remaining='Full original receiver comparison and inverse existence are not supplied.',
                native_composable=False,generic_composition=False,automatic_promotions=0)
if __name__ == '__main__':
    try:
        need(len(sys.argv)==2,'Exactly one request path required')
        p=Path(sys.argv[1]);raw=p.read_bytes();out=run(parse(raw));need(p.read_bytes()==raw,'Caller changed')
        print(json.dumps(out,indent=2,allow_nan=False))
    except (ValueError,TypeError,KeyError,IndexError,OSError,subprocess.TimeoutExpired) as e:
        print(json.dumps(dict(status='GUARDED-REFUSAL',reason=str(e),automatic_promotions=0)))
        sys.exit(2)
