"""Receiver-local constructors and explicit sort-to-interface discovery."""
from copy import deepcopy
from itertools import product, islice
from pathlib import Path
import ast
import hashlib
import theory268_search as prev
from theory258_constructors import require
from theory260_planner import out, RULES as PRIMITIVES
from theory261_search import ObjectRegistry, SearchEngine, Rule, InterfaceSpec, step, slot, _interfaces
from theory265_search import exact, call
from theory264_search import clean
from theory269_hodge import endpoint_chart
from theory269_solid import nilpotent_roos_shadow
from theory269_ac import search as ac_search
from theory267_search import state_words
import theory264_ac_receiver as ac

RAW=('EndpointChartInput','FiniteJordanRoosInput','OrientedACSearchInput')

def endpoint(values):
    p=values[0];exact(p,('block','chart'))
    return out(call(endpoint_chart,**p))

def roos(values):
    p=values[0];exact(p,('size','period'))
    require(type(p['size']) is int and 1<=p['size']<=8,'native block size 1..8')
    require(type(p['period']) is int and 1<=p['period']<=4,'native periodic time 1..4')
    return out(call(nilpotent_roos_shadow,**p))

def oriented(values):
    p=values[0];exact(p,('source','target','atoms','peak','work','budget'))
    for key,maximum in [('atoms',8),('peak',16),('work',256),('budget',4096)]:
        require(type(p[key]) is int and 0<=p[key]<=maximum,'bounded literal integer '+key)
    result=call(ac_search,state_words(p['source']),target=state_words(p['target']),
        budget=p['budget'],limits=ac.Limits(p['atoms'],p['peak'],p['work']))
    return out(clean(result),{'found':'constructed','capped_infeasible':'obstructed','budget_stop':'budget-stop'}[result['status']])

RULES=(Rule('endpoint-chart',('EndpointChartInput',),'EndpointChartCertificate',endpoint,'T269-chart-v1'),
 Rule('finite-Jordan-Roos',('FiniteJordanRoosInput',),'FiniteJordanRoosCertificate',roos,'T269-Roos-v1'),
 Rule('oriented-AC-search',('OrientedACSearchInput',),'OrientedACSearchResult',oriented,'T269-AC-v1'))
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)

def implementation_pins():
    root=Path(__file__).resolve().parents[1];pending=[Path(__file__).resolve()];seen={}
    while pending:
        path=pending.pop()
        if path in seen:continue
        raw=path.read_bytes();seen[path]=hashlib.sha256(raw).hexdigest()
        for node in ast.walk(ast.parse(raw)):
            names=([node.module] if isinstance(node,ast.ImportFrom) and node.module else
                   [a.name for a in node.names] if isinstance(node,ast.Import) else [])
            for name in names:
                local=root/'apoly'/(name.split('.')[0]+'.py')
                if local.is_file():pending.append(local)
    return {str(p.relative_to(root)):h for p,h in sorted(seen.items())}

def engine(given):
    parent=prev.engine([]);base_rules={r.name for r in PRIMITIVES};base_interfaces={r.name for r in _interfaces()}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=parent.registry.raw_types|set(RAW)),
      extra_rules=tuple(r for n,r in parent._rules.items() if n not in base_rules)+RULES,
      extra_interfaces=tuple(r for n,r in parent._interfaces.items() if n not in base_interfaces)+INTERFACES,
      pins=implementation_pins())

def discover(native,output_sort,limit=16):
    """Enumerate admitted macro interfaces, not historical grammar flags.

    Claimed raw sorts only organize requests. Payload guards are deferred to
    explicit execution; no missing input is synthesized or source-cast.
    """
    require(type(output_sort)is str and bool(output_sort.strip()),'exact output sort required')
    require(type(limit)is int and 1<=limit<=64,'limit 1..64')
    native._verify();snap=native.registry.snapshot();by_sort={}
    for oid,row in sorted(snap['objects'].items()):by_sort.setdefault(row['type'],[]).append(oid)
    requests=[];holes=[];total=0;matched=[]
    for name,interface in sorted(native._interfaces.items()):
        if interface.output_type!=output_sort:continue
        matched.append(name);choices=[by_sort.get(s,[]) for s in interface.input_types]
        missing=[{'position':i,'sort':s} for i,s in enumerate(interface.input_types) if not choices[i]]
        if missing:
            holes.append({'interface':name,'missing':missing,'input_sorts':list(interface.input_types)})
            continue
        count=1
        for options in choices:count*=len(options)
        total+=count
        for names in islice(product(*choices),max(0,limit-len(requests))):
            request={'interface':name,'inputs':list(names)}
            binding=native.translate(request)
            requests.append({'request':request,'translation':binding,
                'payload_guards_checked':False,'requires_independent_goal_and_explicit_execution':True})
    return {'output_sort':output_sort,'matched_interfaces':matched,'requests':requests,'holes':holes,
       'sort_matching_combinations_before_cap':total,'truncated':total>len(requests),
       'registry_digest':native.registry.digest,'checker_calls':0,'automatic_promotions':0,
       'scope':'registered macro-interface and supplied raw-sort discovery; not semantic applicability or atlas casting'}
