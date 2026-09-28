"""Independent exact reconstruction using frozen native matrices."""
import io,json,time,unittest
from sage.all import ZZ,GF,matrix,vector
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory304_lattice import unpack_matrix
from theory308_integral import receiver
from theory307_integral import exact_coset_enumeration,rational_ldl
from test_theory310_metric import SageGluingTests
class NativeMinimum(unittest.TestCase):
    def test_frozen_coset_and_radical(self):
        p=json.loads((ROOT/'theory310-residual.json').read_text());d=receiver();Q=d['Q'];r=p['minimum_six']
        U=matrix(ZZ,unpack_matrix(r['LLL_unimodular_change']));v=vector(ZZ,r['twice_half_vector'])
        self.assertEqual(abs(U.det()),1);self.assertEqual(v*Q*v,24)
        parity=[int(a)%2 for a in U.inverse()*v];self.assertEqual(parity,r['transformed_parity'])
        G=U.transpose()*Q*U;e=exact_coset_enumeration(G,parity,4,node_limit=100000,decomposition=rational_ldl(G))
        self.assertEqual(e,r['exact_enumeration']);self.assertTrue(e['complete']);self.assertFalse(e['vectors_twice'])
        W=(2*matrix.identity(ZZ,175)).stack(d['L'][:,12:].transpose()).row_module().basis_matrix()
        gram=W*Q*W.transpose()/4;self.assertEqual(gram.denominator(),1);self.assertTrue(all(a%2==0 for a in gram.diagonal()))
        for row in r['orbit']:
            x=vector(ZZ,row['twice_half_vector']);y=v
            for g in row['native_word']:y=d['actions'][g]*y
            self.assertEqual(x,y);self.assertEqual(x*Q*x,24)
            self.assertEqual(d['B'].augment(matrix(GF(2),175,1,list(x))).rank(),49)
if __name__=='__main__':
    stream=io.StringIO();suite=unittest.TestSuite([unittest.defaultTestLoader.loadTestsFromTestCase(SageGluingTests),unittest.defaultTestLoader.loadTestsFromTestCase(NativeMinimum)])
    start=time.monotonic();r=unittest.TextTestRunner(stream=stream,verbosity=2).run(suite)
    assert r.wasSuccessful(),stream.getvalue()
    install('theory310-sage-tests.json',json_data({'test_count':r.testsRun,'output':stream.getvalue(),'elapsed_seconds':time.monotonic()-start,
       'source':{'path':'apoly/theory310_sage_validate.py','sha256':file_sha(ROOT/'apoly/theory310_sage_validate.py')},
       'scope':'exact native matrix reconstruction and completed frozen-coset enumeration; not geometry formalization','automatic_promotions':0}))
    print('PASS Sage',r.testsRun)
