import unittest,json,hashlib,io
from pathlib import Path
R=Path(__file__).resolve().parents[3]
s=unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromName(x) for x in ['test_theory360_mellin','test_theory360_complex_support'])
b=io.StringIO();v=unittest.TextTestRunner(stream=b,verbosity=2).run(s)
p=R/'campaign-code/theory360/root/test-output.txt';p.write_text(b.getvalue());q=R/'campaign-code/theory360/root/test-receipt.json'
q.write_text(json.dumps({'tests':v.testsRun,'success':v.wasSuccessful(),'failures':len(v.failures),'errors':len(v.errors),'output':{'path':str(p.relative_to(R)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()},'automatic_promotions':0},indent=2)+'\n')
print('root tests',v.testsRun,v.wasSuccessful());assert v.wasSuccessful()
