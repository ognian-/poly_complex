"""Current qualified retrieval with an explicitly admitted native Euler component.

The frozen Source owner and its427 rules remain intact. The Euler component
adds three constructors and one interface at this current entrypoint. It has
no cross-component input casts, inferred payloads or raw certificates.
"""
from __future__ import annotations

import json
import sys

import theory368_search as frozen
from reviewed_frontier_qualified import QualifiedReviewedFrontier as ReviewedFrontier, checked_read
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def extension(config):
    spec=config.get("native_composition_extension")
    if spec is None:return None
    doc=json.loads(checked_read(ROOT,spec["admission"]))
    if (doc.get("schema")!="Theory389NativeCompositionAdmission-v1"
            or doc.get("root_adjudicated") is not True
            or doc.get("automatic_promotions")!=0
            or doc.get("status")!="ADMITTED-NATIVE-COMPOSITION"
            or doc.get("rules")!=["shared-Euler-factors388","shared-Euler-Beta388","interval-final-reciprocal388"]
            or doc.get("interfaces")!=["Euler-normalization388"]
            or doc.get("raw_types")!=["EulerRequest388"]
            or doc.get("entrypoint")!="apoly/current_atlas_search_389.py"):
        raise ValueError("Unadmitted native composition extension")
    deps=doc['dependencies']; evidence=doc['evidence']
    if type(deps)is not list or type(evidence)is not list or not evidence:
        raise ValueError('Native admission requires dependency and review evidence pins')
    paths=[p['path'] for p in deps]
    required={'apoly/current_atlas_search_389.py','apoly/theory389_interval_native.py','campaign-code/theory388/analytic/interval_lowering_v1.py','campaign-code/theory388/analytic/common_v1.py','apoly/theory261_search.py','apoly/theory258_constructors.py','apoly/theory260_equipment.py'}
    if len(paths)!=len(set(paths)) or not required<=set(paths):
        raise ValueError('Native admission omits or duplicates implementation dependencies')
    if doc.get('mathematical_review') not in evidence or doc.get('runtime_review') not in evidence:
        raise ValueError('Native admission omits explicit mathematics/runtime review evidence')
    for pin in deps+evidence:
        checked_read(ROOT,pin)
    return doc

def verify_engine_admission(eng,admission):
    if admission is None:return # private preadmission probe only; public dispatch always verifies extension()
    pins={p['path']:p['sha256'] for p in admission['dependencies']}
    if any(pins.get(path)!=expected for path,expected in eng._pins.items()):
        raise ValueError('Native engine dependency is absent or differs from fixed admission')

def native_extension(args,config,admission,inputs=None):
    from theory389_interval_native import engine
    if args.catalogue:raise ValueError("The Euler component requires explicit raw inputs")
    if args.command=="interfaces":
        given=frozen.read_json(args.given); eng=engine(given)
        verify_engine_admission(eng,admission)
        found=[]
        for obj in given:
            bound=eng.bind("Euler-normalization388",[obj["id"]])
            found.append(dict(name="Euler-normalization388",goal=bound.to_dict(),native=True))
        eng._verify()
        return dict(interfaces=found[:args.limit],matched_before_cap=len(found),checker_calls=0,component="Euler389")
    request,given,goal=inputs
    eng=engine(given); verify_engine_admission(eng,admission); translation=eng.translate(request)
    envelope=dict(translation=translation,component="Euler389",automatic_promotions=0)
    if translation["status"]=="bound":
        envelope["plan"]=eng.plan(translation["goal"],max_steps=args.max_steps)
    if not args.execute:return dict(mode="planning-only",envelope=envelope)
    if translation["status"]!="bound":raise ValueError("Euler request did not bind")
    result=eng.execute(envelope["plan"],goal=goal,reviewer=args.reviewer,evidence=args.evidence,checker_budget=args.checker_budget)
    eng._verify()
    return dict(mode="explicit-native-execution",envelope=envelope,result=result,checker_budget=args.checker_budget,reviewer=args.reviewer,evidence=args.evidence)


def dispatch_native(args,config,admission):
    inputs=frozen.native_request(args)
    request,given,goal=inputs
    if admission is not None and request['interface']=='Euler-normalization388':
        return native_extension(args,config,admission,inputs)
    backend=frozen.load_backend(config)
    live=backend.AtlasObjectBoundSearch(given=given,use_catalogue=args.catalogue,config=config['data'])
    try:
        envelope=live.propose(request,max_steps=args.max_steps)
        if not args.execute:return dict(mode='planning-only',envelope=envelope)
        if envelope.get('translation',{}).get('status')!='bound':
            raise ValueError('native request did not bind; no checker executed')
        result=live.run(envelope,goal=goal,reviewer=args.reviewer,evidence=args.evidence,checker_budget=args.checker_budget)
        return dict(mode='explicit-native-execution',envelope=envelope,result=result,checker_budget=args.checker_budget,reviewer=args.reviewer,evidence=args.evidence)
    finally:live.close()

def main(argv=None):
    parser = frozen.parser()
    # The option belongs to query, so native planning/execution cannot be redirected.
    parser._subparsers._group_actions[0].choices['query'].add_argument(
        '--reviewed-only', action='store_true', help='Retrieve reviewed written records without a Source owner')
    args = parser.parse_args(argv)
    owner = None
    try:
        inputs = [getattr(args, k, None) for k in
                  ('request', 'given', 'goal', 'overlay', 'adapters', 'axes_json', 'state')]
        if inputs.count('-') > 1:
            raise ValueError('At most one JSON input may use stdin')
        if hasattr(args, 'limit'):
            frozen.bounded(args.limit, 1, 64 if args.command == 'interfaces' else 16, 'limit')
        config, ref = frozen.load_config(args.config)
        admitted=extension(config)
        routed=(admitted is not None and args.command=='interfaces' and args.output_sort=='DirichletInterval388')
        if args.command in ('info', 'query'):
            owner = ReviewedFrontier(config)
        if args.command=='native':
            result=frozen.attach_declaration_cautions(dispatch_native(args,config,admitted),args,config)
        elif routed:
            result=native_extension(args,config,admitted)
        elif args.command == 'query' and args.reviewed_only:
            if args.receiver_scope or args.polarity:
                raise ValueError('Reviewed-only retrieval has no implicit receiver portfolio binding')
            result = {'reviewed_frontier': owner.query(args.question, args.limit)}
        else:
            result = frozen.attach_declaration_cautions(frozen.dispatch(args, config), args, config)
            if args.command == 'query':
                result['reviewed_frontier'] = owner.query(args.question, args.limit)
            elif args.command == 'info':
                result['reviewed_frontier'] = owner.info()
                if admitted is not None:
                    result['native_composition_extension']=dict(rules=admitted['rules'],interfaces=admitted['interfaces'],raw_types=admitted['raw_types'],component_dispatch=True,inherited_rules=427,inherited_interfaces=439,current_entrypoint_rule_union=430,current_entrypoint_interface_union=440,cross_component_casts=0)
        if owner is not None:
            owner.verify()
        print(json.dumps(dict(schema='AtlasSearchOperatorResult-v3', command=args.command,
                              configuration=ref, backend=config['backend'], data=config['data'],
                              result=result, automatic_promotions=0, atlas_mutated=False),
                         sort_keys=True, indent=2, allow_nan=False))
        return 0
    except (ValueError, TypeError, KeyError, OSError, ImportError) as error:
        print(json.dumps(dict(status='rejected', reason=str(error), automatic_promotions=0)), file=sys.stderr)
        return 2
    finally:
        if owner is not None:
            owner.close()


if __name__ == '__main__':
    raise SystemExit(main())
