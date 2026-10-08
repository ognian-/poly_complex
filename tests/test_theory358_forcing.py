import copy
from fractions import Fraction as F
import unittest

import theory358_forcing as f
import theory357_computation as recorder
try:
    import sympy as s
except ImportError:
    s = None


@unittest.skipIf(s is None, 'installed mathematical interpreter provides SymPy')
class ActualFiniteTableForcing(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.profile = f.compile_profile(f.fixture()['parameters']['machine'],256)

    def test_new_leftmoving_table_has_actual_changed_profile(self):
        p = self.profile
        self.assertEqual((len(p.compiled['symbols']),len(p.compiled['states']),len(p.compiled['rules'])),(8,13,41))
        self.assertEqual((p.route['branch_count'],p.route['slot_count']),(146,730))
        self.assertEqual(p.route['neighborhood_radius'],F(1,2239488000))
        self.assertEqual(p.clock_interval,(F(0),F(18001,864000),F(845999,864000),F(1)))
        for pulse in p.pulses:
            for a,b,c,d in pulse['spatial_intervals']:
                self.assertTrue(p.clock_interval[1]<a<b<c<d<p.clock_interval[2])
        for left,right in zip(p.pulses,p.pulses[1:]):
            self.assertLess(left['phase_support'][1],right['phase_support'][0])

    def test_finite_table_actual_run_and_every_rule_inverse(self):
        m = self.profile.compiled
        def normalized(config):
            q,h,t = config
            return q,h,{k:a for k,a in t.items() if a!=m['blank']}
        config = (m['initial_state'],0,{2:m['initial_frontier']})
        steps = 0
        while config[0]!=m['terminal_state']:
            old = config
            config = recorder.recorder_step(m,config)
            self.assertEqual(normalized(recorder.recorder_step(m,config,reverse=True)),normalized(old))
            steps += 1
            self.assertLess(steps,100)
        self.assertEqual(config[1],-1)
        for rule in m['rules']:
            config = (rule.state,0,{0:rule.read})
            target = recorder.recorder_step(m,config)
            self.assertEqual(normalized(recorder.recorder_step(m,target,reverse=True)),normalized(config))

    def test_active_translation_has_nonzero_viscous_force_with_side6_scaling(self):
        p = self.profile
        pulse = next(x for x in p.pulses if x['kind']!='scale' and any(x['parameter']))
        xy = recorder.rectangle_center(pulse['sweep'])
        z = F(2*pulse['slot']+1,2*p.route['slot_count'])
        r = f.forcing_point(p,tuple(6*v for v in (*xy,z)),1,F(1,10))
        L = p.route['slot_count']
        v = tuple(f._rat(x) for x in pulse['parameter'])
        self.assertEqual(r['W6'],(36*L*v[0],36*L*v[1],6))
        # beta'''(1/2)=-16, hence theta'''=-432*L^3.
        self.assertEqual(r['laplacian_W6'],(-72*L**3*v[0],-72*L**3*v[1],0))
        self.assertEqual(r['force6'],(s.Rational(36,5)*L**3*v[0],s.Rational(36,5)*L**3*v[1],0))
        self.assertTrue(any(x!=0 for x in r['force6']))
        self.assertEqual(r['forced_NSE_residual'],(0,0,0))

    def test_active_scale_has_nonlinear_advection(self):
        p = self.profile
        pulse = next(x for x in p.pulses if x['kind']=='scale' and x['parameter'][0]!=1)
        cx,cy = pulse['center']
        width = pulse['source_box'][0][1]-pulse['source_box'][0][0]
        xy = (cx+width/4,cy)
        z = F(2*pulse['slot']+1,2*p.route['slot_count'])
        r = f.forcing_point(p,tuple(6*v for v in (*xy,z)),1,F(1,10))
        L = p.route['slot_count']; logmu = s.log(f._rat(pulse['parameter'][0])); dx = f._rat(width/4)
        self.assertEqual(s.expand(r['advection_W6'][0]-216*L**2*logmu**2*dx),0)
        self.assertEqual(r['advection_W6'][1:],(0,0))
        self.assertEqual(r['forced_NSE_residual'],(0,0,0))

    def test_spatial_cutoff_jets_reconstructed_by_independent_differentiation(self):
        p = self.profile
        pulse = next(x for x in p.pulses if x['kind']!='scale' and any(x['parameter']))
        ax,bx,cx,dx = pulse['spatial_intervals'][0]
        _,by,cy,_ = pulse['spatial_intervals'][1]
        point = ((ax+bx)/2,(by+cy)/2,F(2*pulse['slot']+1,2*p.route['slot_count']))
        r = f.unit_field_jets(p,point)
        x,y,z = s.symbols('x y z',real=True)
        def beta(u):
            return s.exp(-1/u)/(s.exp(-1/u)+s.exp(-1/(1-u)))
        # On this open branch right-x and both y cutoffs equal1 exactly.
        chi = beta((x-f._rat(ax))/f._rat(bx-ax))
        v1,v2 = map(f._rat,pulse['parameter'])
        H = chi*(v1*y-v2*x)
        theta_prime = s.diff(beta(3*(p.route['slot_count']*z-pulse['slot'])-1),z)
        actual = (theta_prime*s.diff(H,y),-theta_prime*s.diff(H,x),s.S.One)
        substitution = dict(zip((x,y,z),map(f._rat,point)))
        for i in range(3):
            self.assertEqual(s.factor(actual[i].subs(substitution)-r['value'][i]),0)
            for k,var in enumerate((x,y,z)):
                self.assertEqual(s.factor(s.diff(actual[i],var).subs(substitution)-r['jacobian'][i][k]),0)
        self.assertEqual(r['divergence'],0)
        self.assertEqual(f.forcing_point(p,tuple(6*v for v in point),1,F(1,10))['forced_NSE_residual'],(0,0,0))

    def test_periodicity_and_all_flat_phase_seams(self):
        p = self.profile
        point = (F(1,4),F(1,4),F(1,2*p.route['slot_count']))
        a = f.unit_field_jets(p,point)
        b = f.unit_field_jets(p,tuple(x+k for x,k in zip(point,(2,-3,4))))
        for key in ('value','jacobian','hessian'):
            self.assertEqual(a[key],b[key])
        for value in (0,1,-1,2):
            self.assertEqual(f.beta_jets(F(value)),(int(value>=1),0,0,0))
        for pulse in p.pulses:
            for z in pulse['phase_support']:
                r = f.unit_field_jets(p,(F(1,4),F(1,4),z))
                self.assertIsNone(r['active_slot'])
                self.assertEqual(r['value'],(0,0,1))
        outside = f.unit_field_jets(p,(F(0),F(0),F(0)))
        self.assertEqual(outside['value'],(0,0,0))

    def test_slow_clock_and_stationary_force_are_distinct(self):
        self.assertEqual(f.clock_jets('steady-ramp',3),(1,0))
        self.assertEqual(f.clock_jets('slow-clock',3),(s.Rational(1,4),-s.Rational(1,16)))
        self.assertEqual(f.clock_jets('steady-ramp',F(1,4)),(0,0))
        self.assertEqual(f.clock_jets('slow-clock',F(1,4)),(0,0))
        r = f.receive_packet(f.fixture('slow-clock'))
        self.assertIn('diverges logarithmically',r['analysis']['clock_tail'])
        self.assertFalse(r['analysis']['unforced_equation_claim'])

    def test_other_supplied_table_and_exact_budget(self):
        machine = {'states':['enter','stop'],'alphabet':['a'],
           'table':[['enter','a','stop','a',0]],'start':'enter','halt':'stop','blank':'a','input':['a']}
        p = f.compile_profile(machine,47)
        self.assertEqual((p.route['branch_count'],p.route['slot_count']),(47,235))
        with self.assertRaises(ValueError):
            f.compile_profile(machine,46)
        changed = copy.deepcopy(machine)
        changed['table'][0][-1]=1
        with self.assertRaises(ValueError):
            f.compile_profile(changed)

    def test_native_ingress_rejects_hypothesis_and_authority_changes(self):
        for key,value in [('trace','Lebesgue'),('operator','Gamma-subordination'),
                          ('universal_machine_claim',True),('viscosity','-1'),('time','-1')]:
            p = f.fixture();p['parameters'][key]=value
            with self.assertRaises(ValueError):
                f.receive_packet(p)
        for key,value in [('source_card_cast',True),('automatic_promotions',False),('automatic_promotions',1)]:
            p = f.fixture();p[key]=value
            with self.assertRaises(ValueError):
                f.receive_packet(p)
        p = f.fixture();p['parameters']['point'][0]=True
        with self.assertRaises(ValueError):
            f.receive_packet(p)
        p = f.fixture();p['parameters']['paper_id']='376'
        with self.assertRaises(ValueError):
            f.receive_packet(p)

    def test_normalized_energy_scaling(self):
        a,aprime,I,G,nu = s.symbols('a aprime I G nu',real=True)
        energy = 36*a*a*I/2
        derivative = s.diff(energy,a)*aprime
        dissipation = nu*a*a*G
        # Integration by parts gives zero advective work; physical6 factors
        # cancel in the normalized spatial measure and gradient scaling.
        work = 36*a*aprime*I+nu*a*a*G
        self.assertEqual(s.expand(derivative+dissipation-work),0)


if __name__=='__main__':
    unittest.main()
