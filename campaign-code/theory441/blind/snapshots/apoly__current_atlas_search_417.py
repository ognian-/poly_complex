"""Qualified principal product component; inherited415 routes delegate unchanged.

The CLI accepts root-admitted native components only. There is no candidate
admission switch. Private review invokes validate_admission(candidate=True).
"""
from pathlib import Path
import contextlib, io, json, sys
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'apoly/theory261_search.py').is_file())
sys.path.insert(0,str(ROOT/'apoly'))
sys.path.insert(0,str(ROOT/'campaign-code/theory417/runtime'))
import current_atlas_search_416 as previous
from common417_v1 import checked, module, need
frozen=previous.frozen
strict_read=previous.previous.strict_read
native_inputs=previous.previous.native_inputs
COMPONENT='campaign-code/theory417/root/native-composition/component_v1.py'
CANDIDATE_COMPONENT='campaign-code/theory417/runtime/native_component_v1.py'
CONFIG_KEY='native_principal_product_extension'
INTERFACE='Principal174-original-product417'
OUTPUT='OriginalProductPullback417'
RULES=['construct-full174-function417','pullback-original-fixed-factor417']
RAWS=['PrincipalRelation174_417','OriginalFixedFactor417']

def validate_admission(doc, *, candidate=False):
    need(type(doc)is dict and doc.get('schema')=='Theory417NativeCompositionAdmission-v1'
        and doc.get('status')==('CANDIDATE-NATIVE-COMPOSITION' if candidate else 'ADMITTED-NATIVE-COMPOSITION')
        and doc.get('root_adjudicated') is (not candidate)
        and type(doc.get('automatic_promotions')) is int and doc['automatic_promotions']==0
        and doc.get('component')=='PrincipalProduct417'
        and doc.get('rules')==RULES and doc.get('interfaces')==[INTERFACE] and doc.get('raw_types')==RAWS
        and doc.get('entrypoint')=='apoly/current_atlas_search_417.py'
        and doc.get('component_entrypoint')==(CANDIDATE_COMPONENT if candidate else COMPONENT),'Unadmitted principal product component')
    deps=doc.get('dependencies');evidence=doc.get('evidence')
    need(type(deps)is list and type(evidence)is list and evidence,'Pinned dependencies and review evidence required')
    paths=[x['path']for x in deps]
    required={str(Path(__file__).resolve().relative_to(ROOT)),(CANDIDATE_COMPONENT if candidate else COMPONENT),'campaign-code/theory417/runtime/common417_v1.py',
        'apoly/current_atlas_search_416.py','apoly/current_atlas_search_415.py','apoly/current_atlas_search_389.py','apoly/theory261_search.py',
        'campaign-code/theory417/root/marking/catalog_principal174_v2.py','campaign-code/theory417/root/marking/principal174-compilation-v1.json',
        'campaign-code/theory417/root/marking/product312-compilation-v1.json'}
    need(len(paths)==len(set(paths)) and required<=set(paths),'Missing or duplicate component dependencies')
    need(type(doc.get('engine_contract_digest'))is str and len(doc['engine_contract_digest'])==64,'Fixed engine contract required')
    if not candidate:
        for key in ['mathematical_review','runtime_review','public_router_review']:
            need(doc.get(key) in evidence,'Explicit '+key+' required')
    for p in deps+evidence:checked(p)
    return doc

def extension(config):
    spec=config.get(CONFIG_KEY)
    if spec is None:return None
    need(type(spec)is dict and spec.get('component')=='PrincipalProduct417','Wrong principal product component declaration')
    return validate_admission(json.loads(checked(spec['admission'])))

def component(doc):
    return module(next(p for p in doc['dependencies']if p['path']==doc['component_entrypoint']),'theory417_native_principal_product')

def verify_engine(eng,doc):
    deps={p['path']:p['sha256']for p in doc['dependencies']}
    need(all(deps.get(p)==h for p,h in eng._pins.items()),'Engine dependency differs from admission')
    need(eng._rules_digest==doc['engine_contract_digest'],'Engine contract differs from fixed admission')
    eng._verify()

def run_component(args,doc,inputs=None):
    need(not args.catalogue,'Explicit raw divisor and fixed factor occurrences required')
    C=component(doc)
    if args.command=='interfaces':
        given=strict_read(args.given);eng=C.engine(given);verify_engine(eng,doc)
        a=[x['id']for x in given if x['type']==RAWS[0]];b=[x['id']for x in given if x['type']==RAWS[1]]
        need(len(a)*len(b)<=64,'At most64 explicitly bound interface pairs')
        rows=[dict(name=INTERFACE,goal=eng.bind(INTERFACE,[x,y]).to_dict(),native=True)for x in a for y in b]
        return dict(interfaces=rows[:args.limit],matched_before_cap=len(rows),checker_calls=0,component='PrincipalProduct417')
    request,given,goal=inputs
    eng=C.engine(given);verify_engine(eng,doc);translation=eng.translate(request)
    envelope=dict(translation=translation,component='PrincipalProduct417',automatic_promotions=0)
    if translation['status']=='bound':envelope['plan']=eng.plan(translation['goal'],max_steps=args.max_steps)
    if not args.execute:return dict(mode='planning-only',envelope=envelope)
    need(translation['status']=='bound','Continuation request did not bind')
    result=eng.execute(envelope['plan'],goal=goal,reviewer=args.reviewer,evidence=args.evidence,checker_budget=args.checker_budget)
    verify_engine(eng,doc)
    for p in doc['dependencies']+doc['evidence']:checked(p)
    return dict(mode='explicit-native-execution',envelope=envelope,result=result,checker_budget=args.checker_budget,
        primitive_cost_boundary='Engine callbacks, actual principal constructor matrix operations, geometric pullback calls and dependency checks are distinct units.')

def main(argv=None):
    parser=frozen.parser();parser._subparsers._group_actions[0].choices['query'].add_argument('--reviewed-only',action='store_true')
    args=parser.parse_args(argv)
    try:
        paths=[getattr(args,k,None)for k in ['request','given','goal','overlay','adapters','axes_json','state']]
        need(paths.count('-')<=1,'At most one JSON input may use stdin')
        config,ref=frozen.load_config(args.config);doc=extension(config)
        request=strict_read(args.request)if args.command=='native'else None
        routed=doc is not None and ((args.command=='native' and type(request)is dict and request.get('interface')==INTERFACE)
            or(args.command=='interfaces' and args.output_sort==OUTPUT))
        if routed:
            if hasattr(args,'limit'):frozen.bounded(args.limit,1,64,'limit')
            result=run_component(args,doc,native_inputs(args,request)if args.command=='native'else None)
            print(json.dumps(dict(schema='AtlasSearchOperatorResult-v3',command=args.command,configuration=ref,backend=config['backend'],data=config['data'],result=result,automatic_promotions=0,atlas_mutated=False),sort_keys=True,indent=2));return 0
        if args.command=='info' and doc is not None:
            stream=io.StringIO()
            with contextlib.redirect_stdout(stream):code=previous.main(argv)
            if code:return code
            out=json.loads(stream.getvalue());out['result']['native_principal_product_extension']=dict(component='PrincipalProduct417',rules=RULES,interfaces=[INTERFACE],raw_types=RAWS,
                inherited_Source_rules=427,inherited_Source_interfaces=439,Euler389_rules=3,Euler389_interfaces=1,Recorder415_rules=2,Recorder415_interfaces=1,
                RecorderContinuation416_rules=2,RecorderContinuation416_interfaces=1,new_component_rules=2,new_component_interfaces=1,current_entrypoint_rule_union=436,current_entrypoint_interface_union=443,cross_component_casts=0)
            print(json.dumps(out,sort_keys=True,indent=2));return 0
        if args.command=='native' and str(args.request)=='-':
            original=sys.stdin
            try:sys.stdin=io.StringIO(json.dumps(request));return previous.main(argv)
            finally:sys.stdin=original
        return previous.main(argv)
    except(ValueError,TypeError,KeyError,OSError,ImportError)as exc:
        print(json.dumps(dict(status='rejected',reason=str(exc),automatic_promotions=0)),file=sys.stderr);return 2

if __name__=='__main__':raise SystemExit(main())
