"""Root integration adapters; declared actual operands remain explicit."""
from hashlib import sha256
import json
from theory257_adjudication import ROOT
import theory359_work2 as work
import theory359_metric as metric

def star(packet):
    out=work.receive_star(packet)
    return dict(out,accepted=True,output_sort='ActualAlignedStarFlowConstruction359',native_ingress_budget='canonical rational strings<=64chars, supplied numerator magnitude/denominator<=10^6',written_rational_theorem_exceeds_ingress_budget=True)

def higher_fixture():
    p=ROOT/'campaign-code/theory358/root/work2-poly-group-comparison.json'
    g=json.loads(p.read_text())
    return dict(schema='ActualChosenWork2HigherInput359',source_comparison=dict(path=str(p.relative_to(ROOT)),sha256=sha256(p.read_bytes()).hexdigest()),retained_tree=g['source_tree'],chosen_chords=g['chosen_chords'],max_filtration=4,coefficient_ring='Z[T0^+/-1,T1^+/-1,T2^+/-1,T3^+/-1]',original_C4_added=0,automatic_promotions=0)

def higher(packet):
    fields={'schema','source_comparison','retained_tree','chosen_chords','max_filtration','coefficient_ring','original_C4_added','automatic_promotions'}
    if type(packet)is not dict or set(packet)!=fields:raise ValueError('actual retained higher operands required')
    fixed=higher_fixture()
    for key in fields-{'max_filtration'}:
        if json.dumps(packet[key],sort_keys=True)!=json.dumps(fixed[key],sort_keys=True) or type(packet[key])is not type(fixed[key]):raise ValueError('changed retained source, choice, coefficient or completion: '+key)
    N=packet['max_filtration']
    if type(N)is not int or not 0<=N<=5:raise ValueError('bounded literal filtration0..5 required')
    return dict(work.higher_comparison(N),accepted=True,output_sort='ActualChosenWork2HigherConstruction359',formal_topological_kernel=False)

def full_metric(packet):return metric.construct(packet)
def local_moment(packet):return metric.moment(packet)
def gamma_trace(packet):return metric.gamma_trace(packet)
def elliptic(packet):
    from theory359_periods_checked import receive_packet
    return receive_packet(packet)
def hermitian(packet):
    from theory359_field_measure import hermitian as fn
    return fn(packet)
def milnor(packet):
    from theory359_field_measure import milnor as fn
    return fn(packet)
def cube_prior(packet):
    from theory359_field_measure import cube_prior as fn
    return fn(packet)
def galois_norm(packet):
    from theory359_hermitian_descent import hermitian_galois_norm
    return hermitian_galois_norm(packet)
