import copy
from fractions import Fraction as F
import unittest
import theory346_metric as m


def test_genuine_metric_coupling_and_concavity_hostile():
    out=m.certificate(); middle=out['actual']['degrees'][1]
    assert middle['laplacian']==[['1','-1/6'],['0','4/3']]
    assert middle['det_z_plus_l_coefficients']==['1','7/3','4/3']
    assert out['actual']['betti']==[1,0,0]
    assert out['positive_spectrum_comparison']==['1/3','3']
    assert out['positive_perturbation_concavity_claimed'] is False
    # Exact central quotient of S(s)=1+(1-s²)^-1 is positive, not concave.
    s=F(1,2)
    assert (2*(1+1/(1-s*s))-4)/(s*s)==F(8,3)


def hostile_receiver_rejection(attack):
    p=copy.deepcopy(m.fixture())
    if attack=='d_squared':p['differentials'][1]=[['1','1']]
    if attack=='metric':p['grams'][1]=[['1','2'],['2','1']]
    if attack=='box':p['metric_lower']='3/4'
    if attack=='trace':p['trace']='normalized-von-Neumann'
    if attack=='bool':p['dimensions'][0]=True
    try:m.receive_packet(p)
    except ValueError:return
    raise AssertionError('hostile packet accepted: '+attack)


def test_kernel_projector_changes_with_metric():
    p=m.fixture();p['differentials']=[[['1','0'],['0','0']],[['0','0']]]
    p['grams'][0]=[['1','1/2'],['1/2','1']]
    out=m.receive_packet(p)['analysis']['result']
    assert out['actual']['degrees'][0]['harmonic_projector']==[['0','0'],['1/2','1']]
    assert out['actual']['betti']==[1,1,1]
    assert out['actual']['degrees'][2]['gap_lower'] is None


class MetricTests(unittest.TestCase):
    def test_coupling(self):test_genuine_metric_coupling_and_concavity_hostile()
    def test_kernel(self):test_kernel_projector_changes_with_metric()
    def test_hostiles(self):
        for attack in ('d_squared','metric','box','trace','bool'):
            with self.subTest(attack=attack):hostile_receiver_rejection(attack)


if __name__=='__main__':unittest.main()
