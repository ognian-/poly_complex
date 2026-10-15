"""Qualified current router with a separately admitted recorder-to-geometry component.

All inherited Source and Euler operations delegate to the unchanged 389 router.
The public CLI has no candidate-admission switch. Root admission is mandatory.
"""
from __future__ import annotations
from pathlib import Path
from hashlib import sha256
import contextlib, importlib.util, io, json, sys

ROOT=next(p for p in Path(__file__).resolve().parents if (p/'apoly/theory261_search.py').is_file())
sys.path.insert(0,str(ROOT/'apoly'))
import current_atlas_search_389 as previous
frozen=previous.frozen
COMPONENT='campaign-code/theory415/root/native-composition/component_v1.py'
INTERFACE='Recorded-principal-power415'
OUTPUT='PrincipalPower60_415'
RULES=['literal-recorder-product415','recorded-principal-power415']
RAWS=['BinaryProductRequest415','PrincipalRelation60Seed415']
CONFIG_KEY='native_recorder_principal_extension'

def strict_read(path):
    raw=sys.stdin.read(4_000_001) if str(path)=='-' else Path(path).read_text()
    if len(raw)>4_000_000:raise ValueError('JSON input exceeds four-million-character cap')
    def pairs(items):
        out={}
        for k,v in items:
            if k in out:raise ValueError('duplicate JSON key')
            out[k]=v
        return out
    return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite JSON')))

def validate_admission(doc, *, candidate=False):
    # candidate=True is available only to explicit private Python review calls.
    # It is never exposed through an argv, configuration field or JSON request.
    status='CANDIDATE-NATIVE-COMPOSITION' if candidate else 'ADMITTED-NATIVE-COMPOSITION'
    if (type(doc)is not dict or doc.get('schema')!='Theory415NativeCompositionAdmission-v1'
        or doc.get('status')!=status or doc.get('root_adjudicated') is not (not candidate)
        or type(doc.get('automatic_promotions'))is not int or doc['automatic_promotions']!=0
        or doc.get('component')!='RecorderPrincipal415' or doc.get('rules')!=RULES
        or doc.get('interfaces')!=[INTERFACE] or doc.get('raw_types')!=RAWS
        or doc.get('entrypoint')!='apoly/current_atlas_search_415.py'
        or doc.get('component_entrypoint')!=COMPONENT):
        raise ValueError('Unadmitted recorder/principal native component')
    deps=doc.get('dependencies');evidence=doc.get('evidence')
    if type(deps)is not list or type(evidence)is not list or not evidence:
        raise ValueError('Pinned dependencies and explicit review evidence required')
    paths=[x['path'] for x in deps]
    router=str(Path(__file__).resolve().relative_to(ROOT))
    required={router,COMPONENT,'apoly/current_atlas_search_389.py','apoly/theory261_search.py',
        'campaign-code/theory415/integral-history/binary_multiplication_recorder_v1.py',
        'campaign-code/theory415/root/marking/principal_function_service_v1.py',
        'campaign-code/theory415/root/marking/extended-principal-functions-output-v1.json'}
    if not candidate:required.update({'apoly/policy_bound_search_415.py','AGENTS.md','discovery-frontier/policy-history/before-paper-execution-v1/AGENTS.md'})
    if len(paths)!=len(set(paths)) or not required<=set(paths):
        raise ValueError('Missing or duplicate native implementation dependencies')
    if type(doc.get('engine_contract_digest'))is not str or len(doc['engine_contract_digest'])!=64:
        raise ValueError('Fixed engine contract digest required')
    if not candidate:
        for key in ['mathematical_review','runtime_review','public_router_review']:
            if doc.get(key) not in evidence:raise ValueError('Missing explicit '+key)
    for pin in deps+evidence:previous.checked_read(ROOT,pin)
    return doc

def extension(config):
    spec=config.get(CONFIG_KEY)
    if spec is None:return None
    if type(spec)is not dict or spec.get('component')!='RecorderPrincipal415':raise ValueError('Wrong native component declaration')
    return validate_admission(json.loads(previous.checked_read(ROOT,spec['admission'])))

def component(doc):
    ref=next(p for p in doc['dependencies'] if p['path']==COMPONENT)
    raw=previous.checked_read(ROOT,ref)
    # Compile exactly the verified bytes; nested producer reads are guarded by
    # the component and the complete engine admission before/after execution.
    import types
    mod=types.ModuleType('admitted_recorder_principal415');mod.__file__=str(ROOT/COMPONENT)
    exec(compile(raw,mod.__file__,'exec'),mod.__dict__)
    return mod

def verify_engine(eng,doc):
    pins={p['path']:p['sha256'] for p in doc['dependencies']}
    if any(pins.get(path)!=expected for path,expected in eng._pins.items()):
        raise ValueError('Native engine dependency missing or different from admission')
    if eng._rules_digest!=doc['engine_contract_digest']:
        raise ValueError('Native engine contract differs from fixed admission')
    eng._verify()

def native_inputs(args,request=None):
    request=strict_read(args.request) if request is None else request
    given=strict_read(args.given)
    if type(request)is not dict or set(request)!={'interface','inputs'}:raise ValueError('Exact interface/inputs request required')
    frozen.text(request['interface'],'interface')
    if type(request['inputs'])is not list or not all(type(x)is str and x.strip() for x in request['inputs']):raise ValueError('Explicit input occurrence names required')
    if type(given)is not list:raise ValueError('Explicit raw object list required')
    frozen.bounded(args.max_steps,1,32,'max-steps')
    if args.execute:
        frozen.text(args.reviewer,'reviewer');frozen.text(args.evidence,'evidence');frozen.bounded(args.checker_budget,0,128,'checker-budget')
        if not args.goal:raise ValueError('Execution requires separately supplied --goal')
        goal=strict_read(args.goal)
        if type(goal)is not dict:raise ValueError('Explicit expected goal object required')
    else:
        if any(x is not None for x in [args.goal,args.reviewer,args.evidence,args.checker_budget]):raise ValueError('Execution-only fields require --execute')
        goal=None
    return request,given,goal

def run_component(args,doc,inputs=None):
    if args.catalogue:raise ValueError('The recorder/principal component requires explicit raw occurrences')
    C=component(doc)
    if args.command=='interfaces':
        given=strict_read(args.given);eng=C.engine(given);verify_engine(eng,doc)
        left=[x['id'] for x in given if x['type']==RAWS[0]];right=[x['id'] for x in given if x['type']==RAWS[1]]
        if len(left)*len(right)>64:raise ValueError('At most64 explicitly bound interface pairs')
        found=[dict(name=INTERFACE,goal=eng.bind(INTERFACE,[a,b]).to_dict(),native=True) for a in left for b in right]
        verify_engine(eng,doc)
        return dict(interfaces=found[:args.limit],matched_before_cap=len(found),checker_calls=0,component='RecorderPrincipal415')
    request,given,goal=inputs
    eng=C.engine(given);verify_engine(eng,doc);translation=eng.translate(request)
    envelope=dict(translation=translation,component='RecorderPrincipal415',automatic_promotions=0)
    if translation['status']=='bound':envelope['plan']=eng.plan(translation['goal'],max_steps=args.max_steps)
    if not args.execute:return dict(mode='planning-only',envelope=envelope)
    if translation['status']!='bound':raise ValueError('Recorder/principal request did not bind')
    result=eng.execute(envelope['plan'],goal=goal,reviewer=args.reviewer,evidence=args.evidence,checker_budget=args.checker_budget)
    verify_engine(eng,doc)
    for pin in doc['dependencies']+doc['evidence']:previous.checked_read(ROOT,pin)
    return dict(mode='explicit-native-execution',envelope=envelope,result=result,checker_budget=args.checker_budget,reviewer=args.reviewer,evidence=args.evidence,
        primitive_cost_boundary='Checker callbacks, actual source steps, seven-rule recorder transitions and principal-constructor calls are distinct units.')

def main(argv=None):
    parser=frozen.parser()
    parser._subparsers._group_actions[0].choices['query'].add_argument('--reviewed-only',action='store_true')
    args=parser.parse_args(argv)
    try:
        paths=[getattr(args,k,None) for k in ['request','given','goal','overlay','adapters','axes_json','state']]
        if paths.count('-')>1:raise ValueError('At most one JSON input may use stdin')
        config,ref=frozen.load_config(args.config);doc=extension(config)
        request=strict_read(args.request) if args.command=='native' else None
        routed=doc is not None and ((args.command=='native' and type(request)is dict and request.get('interface')==INTERFACE)
            or (args.command=='interfaces' and args.output_sort==OUTPUT))
        if routed:
            if hasattr(args,'limit'):frozen.bounded(args.limit,1,64,'limit')
            result=run_component(args,doc,native_inputs(args,request) if args.command=='native' else None)
            print(json.dumps(dict(schema='AtlasSearchOperatorResult-v3',command=args.command,configuration=ref,backend=config['backend'],data=config['data'],result=result,automatic_promotions=0,atlas_mutated=False),sort_keys=True,indent=2,allow_nan=False));return 0
        if args.command=='info' and doc is not None:
            stream=io.StringIO()
            with contextlib.redirect_stdout(stream):code=previous.main(argv)
            if code:return code
            packet=json.loads(stream.getvalue())
            packet['result']['native_recorder_principal_extension']=dict(component='RecorderPrincipal415',rules=RULES,interfaces=[INTERFACE],raw_types=RAWS,
                inherited_Source_rules=427,inherited_Source_interfaces=439,Euler389_rules=3,Euler389_interfaces=1,new_component_rules=2,new_component_interfaces=1,
                current_entrypoint_rule_union=432,current_entrypoint_interface_union=441,cross_component_casts=0)
            print(json.dumps(packet,sort_keys=True,indent=2,allow_nan=False));return 0
        # Re-read input only on the unchanged inherited route. Stdin requests
        # cannot be re-read, so pass the already parsed JSON through a local
        # stream for that single delegated call, without mutating its parser.
        if args.command=='native' and str(args.request)=='-':
            original=sys.stdin
            try:sys.stdin=io.StringIO(json.dumps(request));return previous.main(argv)
            finally:sys.stdin=original
        return previous.main(argv)
    except (ValueError,TypeError,KeyError,OSError,ImportError) as exc:
        print(json.dumps(dict(status='rejected',reason=str(exc),automatic_promotions=0)),file=sys.stderr);return 2

if __name__=='__main__':raise SystemExit(main())
