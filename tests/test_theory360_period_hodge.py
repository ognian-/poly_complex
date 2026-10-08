import copy
import pytest
from itertools import product
import theory360_period_hodge as m

def packet():
 return dict(schema=m.SCHEMA,permutation=[0,1,2,3,4],sheets=[0,0,0,0],branch='positive-sector-cube-root',orientation='three-positive-A-B-A-inverse-B-inverse-loops',sample=dict(segments=[0,1,2],parameters=['1/7','2/7','3/7']),automatic_promotions=0,source_card_cast=False,original_C4_added=0)

def test_actual_point_and_native_closed():
 o=m.receive_packet(packet())
 assert o['accepted'] and o['analysis']['actual_equation_exact_zero'] and o['analysis']['all_coordinates_nonzero']
 assert o['analysis']['native_chain_boundary']=={}
 assert len(o['analysis']['regular_residue_form_periods'])==80
 assert o['analysis']['global_family_integral_index_with_inherited_cycles']==729
 assert not o['analysis']['full_integral_basis']

def test_change_affine_constant_and_sheets():
 p=packet();p['permutation']=[1,2,0,3,4];p['sheets']=[2,1,2,0]
 a=m.receive_packet(p)['analysis']
 assert a['actual_equation_exact_zero']
 assert a['native_top_coordinates']!=m.receive_packet(packet())['analysis']['native_top_coordinates']

def test_all64_parameter_pieces_equations():
 p=packet();p['sample']['parameters']=['1/3']*3
 for seg in product(range(4),repeat=3):
  p['sample']['segments']=list(seg)
  a=m.receive_packet(p)['analysis']
  assert a['actual_equation_exact_zero'] and a['all_coordinates_nonzero']

@pytest.mark.parametrize('field,value',[('automatic_promotions',True),('source_card_cast',True),('original_C4_added',4),('branch','other'),('orientation','reversed'),('sheets',[True,0,0,0]),('permutation',[0,1,2,3,3])])
def test_typed_hostiles(field,value):
 p=packet();p[field]=value
 with pytest.raises(ValueError):m.receive_packet(p)

def test_sample_domains_and_budget():
 for part,value in [('segments',[False,0,0]),('parameters',['1.0','0','0']),('parameters',['-1/3','0','0']),('parameters',['1/121','0','0'])]:
  p=packet();p['sample'][part]=value
  with pytest.raises(ValueError):m.receive_packet(p)

def test_output_cannot_be_raw_input():
 with pytest.raises(ValueError):m.receive_packet(m.receive_packet(packet()))

def test_resonance_keeps_residue_and_gamma_limits():
 K=m.field();z=K.gen()
 assert m.monodromy_gamma(0)==(z-z*z,1,1)
 assert m.monodromy_gamma(-3)==(-(z-z*z),1,1)
 assert m.monodromy_gamma(3)[0]==0
 assert m.pochhammer_beta(0,1)[0]!=0
 assert m.pochhammer_beta(1,3)[0]==0
 assert m.pochhammer_beta(-3,0)[0]==0
