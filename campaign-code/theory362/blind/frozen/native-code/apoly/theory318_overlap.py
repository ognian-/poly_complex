"""Constant-correction Cech coboundary on the two-slit logarithm cover."""
from copy import deepcopy
from fractions import Fraction as Q
from theory317_transfer import rational
from theory257_adjudication import ROOT,install,json_data,file_sha

def receive_packet(p):
    if type(p) is not dict or set(p)!={'receiver','coefficient','trace','overlap_defect','cover_degree'}:
        raise ValueError('exact logarithm-cover fields required')
    if p['receiver']!='two-slit-logarithm-constant-correction' or p['coefficient']!='central-Q-times-projection':
        raise ValueError('named independent-coefficient receiver required')
    t=rational(p['trace']);d=p['cover_degree'];v=p['overlap_defect']
    if not 0<t<=1:raise ValueError('projection trace in(0,1]')
    if type(d) is not int or not 1<=d<=1000:raise ValueError('positive bounded finite cover degree')
    if type(v) is not list or len(v)!=2:raise ValueError('two addressed overlap occurrences required')
    a,b=map(rational,v);h=b-a
    return {'schema':'NativeCechProjectionObstruction-v1','input':deepcopy(p),
      'coboundary_matrix':[[-1,1],[-1,1]],'cochain_trace_dimensions':[str(2*t),str(2*t)],
      'cohomology_trace_dimensions':[str(t),str(t)],'image_closed':True,'positive_laplacian_eigenvalue':4,
      'obstruction_coefficient':str(h),'harmonic_representative':[str(-h/2),str(h/2)],
      'harmonic_energy':str(t*h*h/2),'correcting_constants':['0',str(-a)] if h==0 else None,
      'global_primitive_correction_exists':h==0,'pulled_back_obstruction':str(d*h),
      'integer_degree':[0,1],'coefficient_variable_distinct_from_spatial_variable':True,
      'arbitrary_sheaf_cohomology_claimed':False,'automatic_promotions':0}

def fixture():return {'receiver':'two-slit-logarithm-constant-correction','coefficient':'central-Q-times-projection',
                     'trace':'1/2','overlap_defect':['0','1'],'cover_degree':2}

if __name__=='__main__':
    r={'schema':'Theory318LogarithmCover-v1','actual_logarithm':receive_packet(fixture()),
       'fillable':receive_packet({**fixture(),'overlap_defect':['3/2','3/2']}),
       'proof':{'path':'theory318-overlap.md','sha256':file_sha(ROOT/'theory318-overlap.md')},
       'producer':{'path':'apoly/theory318_overlap.py','sha256':file_sha(ROOT/'apoly/theory318_overlap.py')},'automatic_promotions':0}
    assert not r['actual_logarithm']['global_primitive_correction_exists']
    assert r['fillable']['global_primitive_correction_exists']
    install('theory318-overlap-v2.json',json_data(r));print('PASS actual logarithm overlap obstruction')
