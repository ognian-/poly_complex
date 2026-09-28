import unittest
import sympy as s
from theory305_metric import Box,q,extract,fixture,receipt,certified_roots


class NoisyMetricTests(unittest.TestCase):
    def test_interval_arithmetic(self):
        a,b=Box(-1,2),Box(3,4)
        self.assertEqual((a*b).serial(),['-4','8'])
        self.assertEqual((1/b).serial(),['1/4','1/3'])
        with self.assertRaises(ValueError):(1/a)

    def test_noisy_noncentral_true_geometry(self):
        inputs,geometry=fixture(perturb=True)
        out=extract(**inputs)
        for row,(p,h) in zip(out['apices'],geometry):
            self.assertTrue(Box(*row['position']).contains(p))
            self.assertTrue(Box(*row['height']).contains(h))
        self.assertFalse(out['native_existence_certified'])

    def test_exact_data_compatibility(self):
        inputs,geometry=fixture(error='0')
        out=extract(**inputs)
        self.assertEqual(out['coefficient_contraction_bound'],'0')
        for row,(p,h) in zip(out['apices'],geometry):
            self.assertTrue(Box(*row['position']).contains(p))

    def test_all_supported_arities_and_signed_positions(self):
        for m in range(1,5):
            L=s.Matrix([[1,-1],[-1,1]]);samples=[]
            geometry=[(s.Rational(i-1,3),s.Rational(1,2*(i+2))) for i in range(m)]
            for z in range(-1,-2*m-1,-1):
                R=z*s.eye(2)
                for i,(p,h) in enumerate(geometry):
                    a=1/(2*h);lam=a/(1+2*(i+1));w=s.Matrix([1-p,p])
                    R-=a*w*w.T+h*L/2+a*lam*w*w.T/(z-lam)
                samples.append({'z':z,'response':[[str(v) for v in R.row(i)] for i in range(2)],'entry_error':'1/'+str(10**30)})
            out=extract(2,list(range(1,m+1)),samples)
            for row,(p,h) in zip(out['apices'],geometry):
                # Output rational bounds may exceed the untrusted-input text cap.
                self.assertLessEqual(s.Rational(row['position'][0]),p)
                self.assertLessEqual(p,s.Rational(row['position'][1]))
                self.assertLessEqual(s.Rational(row['height'][0]),h)
                self.assertLessEqual(h,s.Rational(row['height'][1]))

    def test_collision_refuses_not_no_path(self):
        inputs,_=fixture(epsilon=1)
        with self.assertRaises(ValueError):extract(**inputs)

    def test_uncertainty_too_large(self):
        inputs,_=fixture(error='1')
        with self.assertRaises(ValueError):extract(**inputs)

    def test_constant_energy_is_not_optional(self):
        inputs,_=fixture(error='0')
        for row in inputs['samples']:
            for a in range(2):
                for b in range(2):
                    row['response'][a][b]=str(q(row['response'][a][b])+(1 if a==b else -1))
        with self.assertRaises(ValueError):extract(**inputs)

    def test_remaining_matrix_samples_are_checked(self):
        inputs,_=fixture(error='0')
        out=extract(**inputs)
        self.assertEqual(len(out['remaining_sample_residual_boxes']),1)
        for row in out['remaining_sample_residual_boxes'][0]['residual_boxes']:
            self.assertEqual(row,[['0','0'],['0','0']])
        # This perturbation preserves every scalar H and the first m+1
        # matrix samples, but excludes a compatible native matrix response.
        for a in range(2):
            for b in range(2):
                value=q(inputs['samples'][-1]['response'][a][b])
                inputs['samples'][-1]['response'][a][b]=str(value+(1 if a==b else -1))
        with self.assertRaisesRegex(ValueError,'remaining sample boxes'):
            extract(**inputs)

    def test_literal_and_address_guards(self):
        inputs,_=fixture()
        with self.assertRaises(ValueError):extract(**dict(inputs,epsilon=0))
        with self.assertRaises(ValueError):extract(**dict(inputs,codes=[1,1]))
        with self.assertRaises(ValueError):extract(**dict(inputs,samples=inputs['samples'][:3]))
        with self.assertRaises(ValueError):q(0.25)

    def test_finite_probe_objective(self):
        out=receipt()
        self.assertEqual(len(out['cases']),3)
        self.assertFalse(out['global_noise_optimal_design_proved'])


if __name__=='__main__':unittest.main()
