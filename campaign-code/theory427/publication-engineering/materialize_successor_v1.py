"""Read-only recursive materialization of referenced successor portfolios.
Full inherited test dictionaries survive. An explicit override replaces only its
named current field; all predecessor values remain available at the pinned source.
"""
from pathlib import Path as _BootstrapPath
from hashlib import sha256 as _bootstrap_sha256
_BOOTSTRAP_ROOT=_BootstrapPath(__file__).resolve().parents[3]
_BOOTSTRAP_PINS={'campaign-code/theory427/publication-engineering/common_v1.py': 'c01cf3575a6f1424a261c648a16ecd0f68b57ae566148046cb2f20ba8523f26a'}
for _path,_digest in _BOOTSTRAP_PINS.items():
 if _bootstrap_sha256((_BOOTSTRAP_ROOT/_path).read_bytes()).hexdigest()!=_digest:raise ValueError('Changed publication dependency: '+_path)
from common_v1 import *
def inherited_test(reference,s,depth=0):
 need(depth<64,'Recursive portfolio reference cycle/depth')
 value=s.resolve(reference);need(type(value)is dict,'Original test is not object')
 if 'exact_inherited_test'in value and 'overrides'in value:
  t=inherited_test(value['exact_inherited_test'],s,depth+1);t.update(copy.deepcopy(value['overrides']));return t
 return copy.deepcopy(value)

def materialize_tests(portfolio,store=None):
 s=store or Store()
 if 'tests'in portfolio:out=copy.deepcopy(portfolio['tests'])
 else:
  need(portfolio.get('schema') in ['Theory425ReferencedSuccessorPortfolio-v1','Theory426ReferencedSuccessorPortfolio-v1','Theory427ReferencedSuccessorPortfolio-v1'],'Unsupported compact successor schema');out=[]
  for occurrence in portfolio['test_occurrences']:
   t=inherited_test(occurrence['exact_inherited_test'],s);t.update(copy.deepcopy(occurrence['overrides']));t['source']=copy.deepcopy(occurrence['exact_inherited_test']);out.append(t)
 need([t['ordinal']for t in out]==list(range(1,len(out)+1)),'Nonconsecutive test portfolio')
 if store is None:s.finish()
 return out
if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('portfolio');p.add_argument('--output');a=p.parse_args();s=Store();portfolio=s.read(a.portfolio);tests=materialize_tests(portfolio,s);s.finish()
 if a.output:write_owned(a.output,dict(tests=tests,source=pin(a.portfolio),automatic_promotions=0))
 print(json.dumps(dict(tests=len(tests),ordinals=[t['ordinal']for t in tests],automatic_promotions=0,original_fields_preserved=True)))
