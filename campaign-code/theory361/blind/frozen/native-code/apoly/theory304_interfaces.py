"""Four exact supplied receivers; no atlas record or source-claim casts."""
import theory303_interfaces as old
from theory299_interfaces import fields
from theory295_native import wrap, dependency_pins
from theory261_search import ObjectRegistry, SearchEngine, Rule, InterfaceSpec, step, slot
from theory257_adjudication import ROOT, file_sha
from theory304_quotient import construct as quotient
from theory304_metric import construct as metric
from theory304_native import construct as curved
from theory304_massey import construct as massey


def quotient_service(value):
    keys = ('dimensions', 'down', 'up', 'core', 'lower_core', 'mode')
    fields(value, keys, 'finite-rational-quotient-refinement')
    return quotient({key: value[key] for key in keys})


def metric_service(value):
    keys = ('epsilon', 'codes', 'samples')
    fields(value, keys, 'sampled-addressed-triangle-response')
    return metric({key: value[key] for key in keys})


def curved_service(value):
    keys = ('precision', 'terms')
    fields(value, keys, 'native-polynomial-curved-Ore-jet')
    return curved({key: value[key] for key in keys})


def massey_service(value):
    keys = ('circle', 'triple', 'scaling')
    fields(value, keys, 'native-Heisenberg-defining-system')
    payload = {key: value[key] for key in ('coefficient', 'circle', 'triple')}
    if value['scaling'] is not None:
        payload['scaling'] = value['scaling']
    return massey(payload)


RULES = (
    Rule('quotient-cycle-refinement', ('QuotientCycleRefinementInput',),
         'QuotientCycleRefinementCertificate', wrap(quotient_service), 'T304-quotient-v1'),
    Rule('sampled-triangle-response-inverse', ('SampledTriangleResponseInput',),
         'SampledTriangleInverseCertificate', wrap(metric_service), 'T304-samples-v1'),
    Rule('native-curved-Ore-jet', ('NativeCurvedOreInput',),
         'NativeCurvedOreCertificate', wrap(curved_service), 'T304-curved-v1'),
    Rule('Heisenberg-Massey-defining-system', ('HeisenbergMasseyInput',),
         'HeisenbergMasseyCertificate', wrap(massey_service), 'T304-Massey-v1'))
INTERFACES = tuple(InterfaceSpec(r.name, r.inputs, r.output,
                               (step(r.name, slot(0)),)) for r in RULES)


def pins():
    code = ['apoly/theory304_interfaces.py', 'apoly/theory304_live_search_current.py']
    code += [f'apoly/theory304_{x}.py' for x in ('quotient', 'metric', 'native', 'massey')]
    return {**old.pins(), **dependency_pins(code),
            **{f'theory304-{x}.md': file_sha(ROOT/f'theory304-{x}.md')
               for x in ('quotient', 'metric', 'native', 'massey')}}


def engine(given, *, include_new=True):
    inherited = old.engine([])
    base = SearchEngine(ObjectRegistry([]))
    rules = tuple(r for key, r in inherited._rules.items() if key not in base._rules)
    interfaces = tuple(r for key, r in inherited._interfaces.items() if key not in base._interfaces)
    raw = set(inherited.registry.raw_types)
    if include_new:
        rules += RULES
        interfaces += INTERFACES
        raw |= {r.inputs[0] for r in RULES}
    return SearchEngine(ObjectRegistry(given, extra_raw_types=raw), extra_rules=rules,
                        extra_interfaces=interfaces, pins=pins())
