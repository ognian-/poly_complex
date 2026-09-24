import cmath,gzip,json,unittest
from pathlib import Path
from theory257_wave_two_kernels import WaveTwoKernels
from nonlinear_eml_local_system import macro_jet
from nonlinear_eml_higher_jet_tower import macro_series

class WaveTwoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root=Path(__file__).resolve().parents[1];cls.k=WaveTwoKernels(root)
        cls.rows=[json.loads(x) for x in gzip.open(root/'adjudication/theory257/selected-records-v1.jsonl.gz','rt')]
    def test_exact_derivative_hostile(self):
        self.assertEqual(macro_jet(0,1,0)['Hessian'][1][1],-2)
        series,_=macro_series(0,1,0,2)
        self.assertEqual(series.get((0,2),0),0)
    def test_independent_finite_difference(self):
        for x,y,n in ((.2,1.25,0),(.5,1.5,2)):
            r=cmath.exp(x);A=r-cmath.log(y)-2j*cmath.pi*n
            f=lambda z:r-cmath.log(r-cmath.log(z)-2j*cmath.pi*n)
            h=1e-4;finite=(f(y+h)-2*f(y)+f(y-h))/(h*h)
            derived=-1/(y*y*A)+1/(y*y*A*A)
            self.assertLess(abs(finite-derived),1e-6)
            self.assertGreater(abs(macro_jet(x,y,n)['Hessian'][1][1]-derived),.001)
    def test_all109_bound(self):
        results=[self.k.adjudicate(r) for r in self.rows if self.k.matches(r)]
        self.assertEqual(len(results),109);self.assertTrue(all(r['record_role_verified'] for r in results))
        self.assertEqual(sum(r['mathematical_claim_verified'] for r in results),86)
        self.assertEqual(sum('reviewed_claim_rejection' in r['retained_claim'] for r in results),23)
    def test_wrong_wedge_index_rejected(self):
        import copy
        r=next(r for r in self.rows if r['payload'].get('role')=='sr-koszul-triple');p=copy.deepcopy(r['payload']);p['witness']['index']=100000
        with self.assertRaises(ValueError):self.k.sr(p)

if __name__=='__main__':unittest.main()
