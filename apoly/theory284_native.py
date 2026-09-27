"""Supplied bounded framed-depth constructor, not a source-record binding."""
from theory258_constructors import require
from theory260_planner import RULES as PRIMITIVES, out
from theory261_search import ObjectRegistry, SearchEngine, Rule, InterfaceSpec, step, slot, _interfaces
from theory283_native import engine as parent_engine, pins as parent_pins
from theory257_adjudication import ROOT, file_sha


def receiver(data):
    require(isinstance(data, dict) and set(data) == {'m', 'c', 'phase', 'coefficient'},
            'exact fields m,c,phase,coefficient required')
    m, c, phase = data['m'], data['c'], data['phase']
    require(type(m) is int and 0 <= m <= 64, 'literal integer m=0..64 required')
    require(type(c) is int and 1 <= c <= 4, 'literal integer c=1..4 required')
    require(type(phase) is int and phase in (-1, 1), 'literal phase +1 or -1 required')
    require(data['coefficient'] == 'Z', 'literal coefficient Z required')
    n = m // 2 + 1
    v = phase*c*(-n if m % 2 else 4*n*(2*n-1))
    return dict(m=m, c=c, phase=phase, first_order=n, first_response=v,
                zero_orders=list(range(n)), group='F2',
                operator='B*B; B=[[L,cU],[0,L]], L=4-x-x^-1-y-y^-1, U=phase*x^m',
                frame='fixed ordered matrix units; (id tensor tau)(Delta^n)[1,2]',
                coefficient='Z', analytic_spectrum_computed=False,
                arbitrary_unitary_reconstruction=False, source_record_binding=False)


def framed_depth(values):
    return out(receiver(values[0]))


RULE = Rule('framed-first-response-exact', ('FramedDepthInput',),
            'FramedDepthCertificate', framed_depth, 'T284-framed-depth-v1')
INTERFACE = InterfaceSpec(RULE.name, RULE.inputs, RULE.output, (step(RULE.name, slot(0)),))


def pins():
    return {**parent_pins(), 'apoly/theory284_native.py': file_sha(ROOT/'apoly/theory284_native.py')}


def engine(given):
    parent = parent_engine([])
    pr = {r.name for r in PRIMITIVES}
    pi = {r.name for r in _interfaces()}
    return SearchEngine(ObjectRegistry(given, extra_raw_types=parent.registry.raw_types|{'FramedDepthInput'}),
                        extra_rules=tuple(r for n, r in parent._rules.items() if n not in pr)+(RULE,),
                        extra_interfaces=tuple(r for n, r in parent._interfaces.items() if n not in pi)+(INTERFACE,),
                        pins=pins())
