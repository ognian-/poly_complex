from common_v1 import *
import runpy

def run(d):
 strict(d,'schema sampler event_eta normalizer_n normalizer_bits','Theory387GammaNormalizerSquare-v1');eta=rational(d['event_eta'])
 if eta!=Q(12,49):raise ValueError('literal one-event mass')
 sampler=runpy.run_path(str(P/'gamma_boost_v1.py'))['run'](d['sampler']);a=Q(sampler['shape'])
 request=dict(schema='Theory386NormalizationDAG-v1',a=str(a),b='1',n=d['normalizer_n'],bits=d['normalizer_bits'],relative_tolerance='1/20',operation_budget=20000,common_event_eta=str(eta),source_law='declared-disjoint-product-bits-and-one-common-event')
 normalizer=runpy.run_path(str(ROOT/'campaign-code/theory386/review-analytic/normalization_dag_v2.py'))['run'](request);lo,hi=map(Q,normalizer['Dirichlet_normalization']);assert lo<=a<=hi
 return dict(status='checked-same-law-Gamma-normalizer-square',sampler=sampler,current_reviewed_normalizer=normalizer,request=request,exact_Beta_for_changed_family=str(1/a),exact_Dirichlet_constant=str(a),same_shapes_on_both_paths=[str(a),'1'],one_event_mass=str(eta),normalization_relative_constant_error_bound=str(max(a-lo,hi-a)/a),law_coupling_error=sampler['unconditional_normalized_bad_bound'],unshifted_Fisher_error=sampler['Fisher_error_at_total1'],separate_costs={'source_bits':sampler['bit_cost'],'bounded_power_multiplications':sampler['power_multiplications_bound'],'outward_numeric_nodes':normalizer['arithmetic_nodes']},density_error_does_not_replace_coupling_error=True,source_port='declared disjoint product fair bits; external premise, not physical source',actual_native_source_port=False,current_reciprocal_repair_is_prior_input=True,automatic_promotions=0)
if __name__=='__main__':cli(run)
