#!/usr/bin/env python3
"""INACTIVE draft Theory368 maintained read-only search CLI with bounded shared disk cache. Native execution is an explicit separate act."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import importlib
import json
from pathlib import Path
import re
import sys

ROOT=Path(__file__).resolve().parents[1]
DATA_KEYS={'atlas','grammar','coordinates','registry'}
CURRENT368_BACKEND='theory368_live_search_current'
CURRENT368_DATA=dict(atlas='atlas-deltas/theory368/atlas/manifest.json',
                    grammar='atlas-deltas/theory368/grammar-manifest.json',
                    coordinates='theory368-coordinate-delta.json',
                    registry='adjudication/theory267/operational-records-v1.jsonl.gz')


def validate_backend_data_pairing(backend, data):
    if (backend == CURRENT368_BACKEND
            and (type(data) is not dict or set(data) != DATA_KEYS
                 or any(type(data[key]) is not str or data[key] != CURRENT368_DATA[key]
                        for key in CURRENT368_DATA))):
        raise ValueError('current368 backend requires exact literal current368 data on every CLI route')
    # Explicit versioned historical configurations retain their own operators.
    # This does not assert every historical module declares one unique view.


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def read_json(path):
    raw=sys.stdin.read(4_000_001) if str(path)=='-' else Path(path).read_text()
    if len(raw)>4_000_000:raise ValueError('JSON input exceeds four-million-character cap')
    return json.loads(raw,parse_constant=lambda token:(_ for _ in ()).throw(ValueError('nonfinite JSON: '+token)))


def repository_path(value):
    if type(value) is not str or not value:raise ValueError('repository-relative data path required')
    path=Path(value)
    if path.is_absolute() or not (ROOT/path).resolve().is_relative_to(ROOT.resolve()):
        raise ValueError('data source must remain within the repository')
    if not (ROOT/path).is_file():raise ValueError('missing configured data source: '+value)
    return ROOT/path


def load_config(path):
    config=read_json(path)
    if type(config) is not dict or not {'backend','data'}<=config.keys():
        raise ValueError('configuration requires backend and data')
    backend=config['backend'];data=config['data']
    if type(backend) is not str or re.fullmatch(r'theory\d+_live_search(?:_current)?',backend) is None:
        raise ValueError('backend must name a local versioned live-search module')
    if not (ROOT/'apoly'/f'{backend}.py').is_file():raise ValueError('backend implementation unavailable: '+backend)
    if type(data) is not dict or set(data)!=DATA_KEYS:raise ValueError('data requires atlas/grammar/coordinates/registry only')
    validate_backend_data_pairing(backend, data)
    for value in data.values():repository_path(value)
    return config,{'path':str(Path(path).resolve()),'sha256':sha(path)}


def load_backend(config):
    module=importlib.import_module(config['backend'])
    if not hasattr(module,'AtlasObjectBoundSearch'):raise ValueError('backend lacks the live object API')
    return module


def bounded(value,low,high,label):
    if type(value) is not int or not low<=value<=high:raise ValueError(f'{label} must be an integer in [{low},{high}]')
    return value


def text(value,label):
    if type(value) is not str or not value.strip():raise ValueError(label+' must be nonempty text')
    return value


def native_request(args):
    request=read_json(args.request);given=read_json(args.given)
    if type(request) is not dict or set(request)!={'interface','inputs'}:
        raise ValueError('native request must contain exactly interface and inputs')
    text(request['interface'],'interface')
    if type(request['inputs']) is not list or not all(type(x) is str and x.strip() for x in request['inputs']):
        raise ValueError('inputs must be explicit object names, not inferred prose')
    if type(given) is not list:raise ValueError('given must be a list of explicit id/type/value objects')
    bounded(args.max_steps,1,32,'max-steps')
    if args.execute:
        text(args.reviewer,'reviewer');text(args.evidence,'evidence')
        bounded(args.checker_budget,0,128,'checker-budget')
        if not args.goal:raise ValueError('--execute requires independently supplied --goal JSON')
        goal=read_json(args.goal)
        if type(goal) is not dict:raise ValueError('expected goal must be a JSON object')
    else:
        if any(x is not None for x in (args.reviewer,args.evidence,args.checker_budget,args.goal)):
            raise ValueError('execution-only arguments require --execute')
        goal=None
    return request,given,goal


def validate_chart(query):
    from atlas_search_driver_v3 import AtlasSearchQueryV3
    from atlas_search_driver_v2 import AXES,HARD_AXES
    allowed=set(AtlasSearchQueryV3.__dataclass_fields__)|{'hard_axes','max_axis_debt'}
    if type(query) is not dict or set(query)-allowed:raise ValueError('unknown V3 query fields')
    text(query.get('name'),'chart name')
    for field in ('required_tokens','optional_tokens','relaxable_axes','adaptive_axes','expected_targets'):
        value=query.get(field,[])
        if type(value) is not list or len(value)>64 or not all(type(x) is str for x in value):
            raise ValueError(field+' requires a bounded string list')
    channels=query.get('channels',[])
    if type(channels) is not list or len(channels)>4 or any(type(c) is not list or len(c)>16 or not all(type(x) is str for x in c) for c in channels):
        raise ValueError('channels requires at most four lists of at most16 record IDs')
    if 'axes'in query and 'hard_axes'in query:raise ValueError('choose axes, not both axis aliases')
    axes=query.get('axes',query.get('hard_axes',{}))
    if type(axes) is not dict or set(axes)-set(AXES) or not all(type(v) is str for v in axes.values()):
        raise ValueError('axes requires known axis names and explicit string values')
    if set(query.get('relaxable_axes',[]))-set(AXES) or set(query.get('relaxable_axes',[]))&set(HARD_AXES):
        raise ValueError('unknown or hard relaxation axis')
    from atlas_search_driver_v3 import ADAPTIVE_AXES
    if set(query.get('adaptive_axes',[]))-set(ADAPTIVE_AXES):raise ValueError('unknown adaptive axis')
    ranges={'max_adapter_cost':(0,10000),'max_axis_debt':(0,10000),'max_adapter_hops':(0,4),
        'max_inputs':(1,4),'hops':(0,4),'beam_width':(1,128),'top_per_channel':(1,16),
        'max_relaxed_axes':(0,3),'chart_candidates':(1,4)}
    for key,(lo,hi) in ranges.items():
        if key in query:bounded(query[key],lo,hi,key)
    for key in ('mask_labels','seek_horns','seek_residuals','horn_first','require_cube_for_three'):
        if key in query and type(query[key]) is not bool:raise ValueError(key+' must be a literal boolean')
    if 'external_checker'in query:text(query['external_checker'],'external_checker')
    return AtlasSearchQueryV3.from_dict(query)


def chart(args,config):
    from theory324_chart_guard import run_chart
    query=read_json(args.request)
    overlay=read_json(args.overlay) if args.overlay else []
    adapters=read_json(args.adapters) if args.adapters else {}
    return run_chart(query,root=ROOT,manifest=config['data']['atlas'],
                     overlay=overlay,adapters=adapters)


def validate_adapters(adapters):
    """Keep coercive historical parsing behind an explicit operator boundary."""
    from atlas_search_driver_v2 import AXES,HARD_AXES
    if type(adapters) is not dict or set(adapters)-{'adapters','commuting_squares','commuting_cubes'}:
        raise ValueError('adapter file requires only adapters/commuting_squares/commuting_cubes')
    if any(type(v) is not list or len(v)>128 for v in adapters.values()):raise ValueError('adapter registry lists are bounded by128')
    names=set();required={'name','axis','source','target','guard','residual'}
    for row in adapters.get('adapters',[]):
        if type(row) is not dict or not required<=row.keys() or row.keys()-required-{'cost','authority'}:
            raise ValueError('adapter row needs name/axis/source/target/guard/residual and optional cost/authority')
        for key in ('name','axis','source','target','guard'):text(row[key],'adapter '+key)
        if row['name'] in names:raise ValueError('duplicate adapter name')
        names.add(row['name'])
        if row['axis'] not in AXES or row['axis'] in HARD_AXES:raise ValueError('unknown or hard adapter axis')
        if type(row['residual']) is not str:raise ValueError('adapter residual must be text')
        if 'authority'in row:text(row['authority'],'declared adapter authority')
        bounded(row.get('cost',1),0,10000,'adapter cost')
    for key,size in (('commuting_squares',2),('commuting_cubes',3)):
        for witness in adapters.get(key,[]):
            if (type(witness) is not list or len(witness)!=size or not all(type(x) is str for x in witness)
                    or len(set(witness))!=size or not set(witness)<=names):
                raise ValueError(key+' must name distinct supplied adapters with exact arity')


def grammar(args,config):
    from theory253_global_index import grammar_chain
    if not any((args.id,args.name,args.input_sort,args.output_sort)):
        raise ValueError('grammar requires at least one exact declaration selector')
    rows,handles=grammar_chain(ROOT,config['data']['grammar']);matches=[]
    for row in rows:
        inputs=row.get('input_sorts',[])
        if type(inputs) is str:inputs=[inputs]
        if args.id and row['id']!=args.id:continue
        if args.name and row.get('name')!=args.name:continue
        if args.input_sort and args.input_sort not in inputs:continue
        if args.output_sort and row.get('output_sort')!=args.output_sort:continue
        matches.append({'declaration':row,'source':asdict(handles[row['id']]),
            'declared_arity_matches_inputs':row.get('arity')==len(inputs) if 'arity'in row else None,
            'execution_binding_admitted_by_this_command':False})
    return {'matches':matches[:args.limit],'matched_before_cap':len(matches),
        'limit':args.limit,'authority':'exact declaration address; historical semantic_executable flag is not a current native binding'}


def coordinates(args,live):
    selectors={k:getattr(args,k) for k in ('id','carrier','coordinate_type','observer','coefficient','normalization')}
    axes=read_json(args.axes_json) if args.axes_json else None
    if not any(selectors.values()) and axes is None:raise ValueError('coordinates requires an exact typed selector')
    index=live.source.global_index;matches=[]
    for row in index.coordinates:
        if any(value is not None and row.get(key)!=value for key,value in selectors.items()):continue
        if axes is not None and row.get('axes')!=axes:continue
        handle=index.handle(row['id']);metadata=live.source.metadata.rows.get(row['id'],{})
        reviewed=live.source.reviewed.rows.get(row['id'])
        annotation={k:metadata[k] for k in ('source_interpretation_warning','coordinate_binding_supplement') if k in metadata}
        matches.append({'declaration':row,'source':asdict(handle),'active_annotations':annotation,
            'reviewed_role':reviewed,'scalar_equality_is_not_semantic_equivalence':True})
    return {'matches':matches[:args.limit],'matched_before_cap':len(matches),'limit':args.limit,
        'matching':'exact supplied carrier/type/observer/coefficient/normalization/ordered-axes fields; no value-only matching',
        'authority':'typed coordinate records and active source-role annotations, not a native construction or universal semantic equivalence'}


def dispatch(args,config):
    if args.command=='mechanisms':
        from theory358_mechanisms import ReviewedMechanismService
        return ReviewedMechanismService().run(read_json(args.state), round_id=args.round_id,
            allow_missing=args.abductive, limit=args.limit, index_limit=args.index_limit)
    if args.command in ('query','grammar','coordinates'):bounded(args.limit,1,16,'limit')
    if args.command=='info':
        backend=load_backend(config)
        return {'backend':config['backend'],'data':config['data'],
            'backend_declared_current':getattr(backend,'CURRENT',None),
            'data_pins':{k:{'path':p,'sha256':sha(repository_path(p))} for k,p in config['data'].items()},
            'commands':['info','query','interfaces','native','chart','grammar','coordinates','mechanisms'],
            'default_execution':False,'catalogue_default':False,
            'scope':'source visibility, common V3 chart proposals, exact declarations, and separately supplied native inputs remain distinct'}
    if args.command=='chart':return chart(args,config)
    if args.command=='grammar':return grammar(args,config)
    request=given=goal=None
    if args.command=='native':request,given,goal=native_request(args)
    if args.command=='interfaces':
        text(args.output_sort,'output-sort');bounded(args.limit,1,64,'limit')
        given=read_json(args.given)
        if type(given) is not list:raise ValueError('given must be a list of explicit objects')
    backend=load_backend(config)
    live=backend.AtlasObjectBoundSearch(given=given or [],
        use_catalogue=args.catalogue if args.command in ('native','interfaces') else False,config=config['data'])
    try:
        if args.command=='query':
            text(args.question,'question');live.verify()
            if args.receiver_scope:
                if not hasattr(live,'source_proposals'):raise ValueError('configured backend has no receiver portfolios')
                return live.source_proposals(args.question,args.receiver_scope,args.limit,args.polarity)
            if args.polarity:raise ValueError('--polarity requires --receiver-scope')
            return live.source.query(args.question,limit=args.limit)
        if args.command=='coordinates':
            live.verify();return coordinates(args,live)
        if args.command=='interfaces':
            if not hasattr(live,'interfaces'):raise ValueError('configured historical backend has no interface discovery')
            return live.interfaces(args.output_sort,args.limit)
        envelope=live.propose(request,max_steps=args.max_steps)
        if not args.execute:return {'mode':'planning-only','envelope':envelope}
        if envelope.get('translation',{}).get('status')!='bound':
            raise ValueError('native request did not bind; no checker executed')
        result=live.run(envelope,goal=goal,reviewer=args.reviewer,evidence=args.evidence,checker_budget=args.checker_budget)
        return {'mode':'explicit-native-execution','envelope':envelope,'result':result,
            'checker_budget':args.checker_budget,'reviewer':args.reviewer,'evidence':args.evidence}
    finally:live.close()


def parser():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--config',default=str(ROOT/'search-current.json'),help='explicit versioned config; default repository search-current.json')
    sub=p.add_subparsers(dest='command',required=True)
    sub.add_parser('info',help='report configured backend and pinned data paths without querying')
    q=sub.add_parser('query',help='advisory retrieval only; no native execution')
    q.add_argument('question');q.add_argument('--limit',type=int,default=4)
    q.add_argument('--receiver-scope',help='explicit reviewed reading scope, not a native input sort')
    q.add_argument('--polarity',choices=['supplied-witness','condition','separator','missing-witness'])
    i=sub.add_parser('interfaces',help='find registered interfaces from exact output sort and supplied raw objects; no execution')
    i.add_argument('--output-sort',required=True);i.add_argument('--given',required=True)
    i.add_argument('--catalogue',action='store_true');i.add_argument('--limit',type=int,default=16)
    n=sub.add_parser('native',help='plan supplied structured inputs; execute only with explicit review and goal')
    n.add_argument('--request',required=True,help='JSON file with exactly interface and inputs')
    n.add_argument('--given',required=True,help='JSON file containing explicit id/type/value object list')
    n.add_argument('--catalogue',action='store_true',help='opt in to the pinned small native input catalogue')
    n.add_argument('--max-steps',type=int,default=4);n.add_argument('--execute',action='store_true')
    n.add_argument('--goal',help='independently reviewed expected object-bound goal JSON, mandatory for execution')
    n.add_argument('--reviewer');n.add_argument('--evidence');n.add_argument('--checker-budget',type=int)
    c=sub.add_parser('chart',help='common V3 proposal chart over configured current atlas')
    c.add_argument('--request',required=True,help='one explicit V3 query JSON')
    c.add_argument('--overlay');c.add_argument('--adapters')
    g=sub.add_parser('grammar',help='exact declarations, never execution from flags')
    for option in ('id','name','input-sort','output-sort'):g.add_argument('--'+option)
    g.add_argument('--limit',type=int,default=4)
    c=sub.add_parser('coordinates',help='exact typed matching with live source-role annotations')
    for option in ('id','carrier','coordinate-type','observer','coefficient','normalization'):c.add_argument('--'+option)
    c.add_argument('--axes-json');c.add_argument('--limit',type=int,default=4)
    m=sub.add_parser('mechanisms',help='inherited reviewed proposal service, explicit typed state; no promotion')
    m.add_argument('--state',required=True);m.add_argument('--round-id',required=True)
    m.add_argument('--abductive',action='store_true');m.add_argument('--limit',type=int,default=4)
    m.add_argument('--index-limit',type=int,default=16)
    return p


def attach_declaration_cautions(result,args,config):
    if config['backend']!='theory368_live_search_current':return result
    path=ROOT/'theory344-inherited-declaration-correction.json'
    if sha(path)!='c6f7dced44a181a4081998870c37a70570a8bd63170b7e455606b4c58e8b36fd':
        raise ValueError('changed inherited current declaration correction')
    correction=read_json(path)
    result['current_declaration_cautions']=[correction]
    if args.command=='grammar':
        for row in result['matches']:
            if row['declaration']['id'] in correction['affected_declarations']:
                row['active_current_authority_annotation']=correction
    if args.command=='coordinates':
        for row in result['matches']:
            if row['declaration']['id']==correction['coordinate_clarification']['id']:
                row['active_coordinate_scope_clarification']=correction['coordinate_clarification']
    return result


def main(argv=None):
    p=parser();args=p.parse_args(argv)
    try:
        # Prevent two consumers from silently sharing a single exhausted stdin.
        json_inputs=[getattr(args,k,None) for k in ('request','given','goal','overlay','adapters','axes_json','state')]
        if json_inputs.count('-')>1:raise ValueError('at most one JSON input may use stdin')
        if hasattr(args,'limit'):bounded(args.limit,1,64 if args.command=='interfaces' else 16,'limit')
        config,ref=load_config(args.config)
        result=attach_declaration_cautions(dispatch(args,config),args,config)
        output={'schema':'AtlasSearchOperatorResult-v1','command':args.command,'configuration':ref,
            'backend':config['backend'],'data':config['data'],'result':result,
            'automatic_promotions':0,'atlas_mutated':False}
        print(json.dumps(output,sort_keys=True,indent=2,allow_nan=False))
        return 0
    except (ValueError,TypeError,KeyError,OSError,ImportError) as error:
        print(json.dumps({'status':'rejected','reason':str(error),'automatic_promotions':0}),file=sys.stderr)
        return 2


if __name__=='__main__':raise SystemExit(main())

