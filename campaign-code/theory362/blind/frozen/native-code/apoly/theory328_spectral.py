"""Quantitative near-zero gap without an artificial positive coupling floor."""
from fractions import Fraction as F
import theory327_spectral as parent


def fixture():
    return {'receiver':'NearZeroMixedClusterGreen','operator':parent.fixture()['operator'],
            'output_norm':'actual L2 common-domain cluster reduced Green'}


def receive_packet(p):
    f=fixture()
    if type(p) is not dict or set(p)!=set(f) or p['receiver']!=f['receiver'] or p['output_norm']!=f['output_norm']:
        raise ValueError('literal actual mixed-domain Green receiver')
    op={'receiver':parent.fixture()['receiver'],'operator':p['operator'],'minimum_coupling':'0'}
    old=parent.analysis(op)
    e=abs(F(op['operator']['request']['coupling']))
    radius=F(op['operator']['request']['coupling_radius'])
    c=F(old['ground_overlap_uniform_lower']);delta=F(old['uncoupled_outer_gap_lower'])
    slope=2*c-radius/(delta-2*radius)
    if slope<=0:raise ValueError('actual overlap/Schur positive nearzero slope required')
    gap=e*slope
    return {'schema':'Theory328NearZeroGreen-v1','input':p,'inherited_actual_operator':old,
            'nearzero_linear_gap_slope':str(slope),'actual_internal_gap_lower':str(gap),
            'nonzero_coupling':bool(e),'positive_gap_at_zero_claimed':False,
            'reduced_ground_green_L2_upper':str(1/gap) if gap else None,
            'cluster_second_projector_uniform_bound':old['projector_second_mixed_HS_upper'],
            'geometric_K3_metric_identified':False,'automatic_promotions':0}


def certificate():return {'schema':'Theory328SpectralEvidence-v1','case':receive_packet(fixture()),'automatic_promotions':0}
