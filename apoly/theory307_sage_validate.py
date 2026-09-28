"""Run on host Sage Python, preserving exact test authority."""
import io,unittest
from theory257_adjudication import ROOT,install,json_data,file_sha
import test_theory307_integral
out=io.StringIO()
r=unittest.TextTestRunner(stream=out,verbosity=2).run(unittest.defaultTestLoader.loadTestsFromModule(test_theory307_integral))
assert r.wasSuccessful(),out.getvalue()
p='apoly/test_theory307_integral.py'
install('theory307-sage-tests.json',json_data({'test_count':r.testsRun,'exit_code':0,'output':out.getvalue(),
 'source':{'path':p,'sha256':file_sha(ROOT/p)},'authority':'exact Sage computation, not Lean','automatic_promotions':0}))
print('PASS exact Sage tests',r.testsRun)
