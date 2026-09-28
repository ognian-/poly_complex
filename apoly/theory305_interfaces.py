"""Four supplied receivers, never historical source-record casts."""
import theory304_interfaces as old
from theory299_interfaces import fields
from theory295_native import wrap, dependency_pins
from theory261_search import ObjectRegistry, SearchEngine, Rule, InterfaceSpec, step, slot
from theory257_adjudication import ROOT, file_sha
from theory305_native import construct
from theory305_metric import extract, q
from theory304_metric import _literal as noisy_literal
from theory305_refinement import k7_client
from theory305_massey import R, C, d1, mul


def noisy_service(value):
    keys=('epsilon','codes','samples')
    fields(value,keys,'noisy-addressed-native-triangle-model')
    codes=value['codes'];source=value['samples']
    if type(codes) is not list or not 1<=len(codes)<=4:
        raise ValueError('one to four literal addressed codes required')
    if type(source) is not list or len(source)!=2*len(codes):
        raise ValueError('exactly 2m literal noisy sample records required')
    # Use the inherited 512-bit external literal boundary, not the internal
    # interval arithmetic parser. Generated exact enclosure endpoints may
    # legitimately be much larger and are not reparsed through this cap.
    epsilon=noisy_literal(value['epsilon'])
    codes=[noisy_literal(c) for c in codes]
    samples=[]
    for row in source:
        if type(row) is not dict or set(row)!={'z','response','entry_error'}:
            raise ValueError('exact z/response/entry_error sample fields required')
        response=row['response']
        if (type(response) is not list or len(response)!=2
                or any(type(r) is not list or len(r)!=2 for r in response)):
            raise ValueError('literal 2x2 response matrix required')
        samples.append({'z':noisy_literal(row['z']),
                        'entry_error':noisy_literal(row['entry_error']),
                        'response':[[noisy_literal(v) for v in r] for r in response]})
    return extract(epsilon=epsilon,codes=codes,samples=samples)


def laurent_service(value):
    keys=('precision','terms')
    fields(value,keys,'native-completed-Laurent-C-Ore-jet')
    return construct({k:value[k] for k in keys})


def k7_service(value):
    keys=('filled','weighted','retain_facet')
    fields(value,keys,'addressed-Work2-K7-chain')
    return k7_client(**{k:value[k] for k in keys})


def massey_service(value):
    keys=('g','h','scaling')
    fields(value,keys,'ordered-integral-Heisenberg-circle-nerve')
    for key,n in (('g',4),('h',4),('scaling',3)):
        row=value[key]
        if type(row) is not list or len(row)!=n or any(type(x) is not int or abs(x)>1000000 for x in row):
            raise ValueError('bounded integer group elements and diagonal scaling required')
    g,h=value['g'],value['h'];p,c,r=value['scaling']
    transform=lambda v:(p*v[0],c*v[1],p*c*v[2],r*v[3])
    coefficient=q(c*(p-p*p))/2
    discrepancy=R(transform(g),transform(h))-p*p*c*R(g,h)
    assert discrepancy==coefficient*d1(C,g,h)
    return {'schema':'Theory305OrderedMasseyEvaluation-v1',
            'value':str(R(g,h)),'product':list(mul(g,h)),
            'scaling_coboundary_coefficient':str(coefficient),
            'cochain_discrepancy':str(discrepancy),
            'strict_cochain_naturality_claimed':False,'full_DGA_comparison_constructed':False,
            'automatic_promotions':0}


RULES=(
 Rule('noisy-triangle-certified-enclosure',('NoisyTriangleEnclosureInput',),'NoisyTriangleEnclosureCertificate',wrap(noisy_service),'T305-noisy-v1'),
 Rule('native-Laurent-C-Ore-jet',('NativeLaurentOreInput',),'NativeLaurentOreCertificate',wrap(laurent_service),'T305-Laurent-v1'),
 Rule('Work2-K7-metric-refinement',('Work2K7MetricRefinementInput',),'Work2K7MetricRefinementCertificate',wrap(k7_service),'T305-K7-v1'),
 Rule('ordered-Heisenberg-Massey-evaluation',('OrderedHeisenbergMasseyInput',),'OrderedHeisenbergMasseyCertificate',wrap(massey_service),'T305-ordered-v1'))
INTERFACES=tuple(InterfaceSpec(r.name,r.inputs,r.output,(step(r.name,slot(0)),)) for r in RULES)


def pins():
    code=['apoly/theory305_interfaces.py','apoly/theory305_live_search_current.py']
    code += [f'apoly/theory305_{k}.py' for k in ('native','metric','refinement','massey')]
    evidence=[f'theory305-{k}.md' for k in ('native','metric','refinement','massey')]
    evidence += ['theory173-k7-incidence-carrier.json']
    return {**old.pins(),**dependency_pins(code),**{p:file_sha(ROOT/p) for p in evidence}}


def engine(given,*,include_new=True):
    inherited=old.engine([]);base=SearchEngine(ObjectRegistry([]))
    rules=tuple(r for key,r in inherited._rules.items() if key not in base._rules)
    interfaces=tuple(r for key,r in inherited._interfaces.items() if key not in base._interfaces)
    raw=set(inherited.registry.raw_types)
    if include_new:
        rules+=RULES;interfaces+=INTERFACES;raw|={r.inputs[0] for r in RULES}
    return SearchEngine(ObjectRegistry(given,extra_raw_types=raw),extra_rules=rules,
                        extra_interfaces=interfaces,pins=pins())
