"""Append-only runtime capacity migration: keep the first math closure intact."""
import ast
import inspect
import json
import textwrap
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory261_search import SearchEngine as Old
from theory321_search_capacity import SearchEngine as New

def build():
 before=inspect.getsource(Old.__init__)
 expected=before.replace('len(rules) <= 256','len(rules) <= 512').replace('len(interfaces) <= 256','len(interfaces) <= 512')
 expected=expected.replace('paths = {ROOT / "apoly" / name for name in SOURCE_FILES}',
  'paths = {ROOT / "apoly" / name for name in SOURCE_FILES}\n        paths.add(Path(__file__).resolve())')
 assert ast.dump(ast.parse(textwrap.dedent(expected)))==ast.dump(ast.parse(textwrap.dedent(inspect.getsource(New.__init__))))
 for name,value in Old.__dict__.items():
  if callable(value) and name!='__init__':assert getattr(New,name) is value,name
 old='theory321-runtime-dependencies.json';rows=json.loads((ROOT/old).read_text())['pins']
 for row in rows:assert file_sha(ROOT/row['path'])==row['sha256'],row['path']
 paths={r['path'] for r in rows}|{old,'apoly/theory321_capacity_freeze.py','apoly/theory321_runtime.py','apoly/theory321_search_capacity.py'}
 install('theory321-runtime-dependencies-v2.json',json_data({'schema':'Theory321RuntimeDependencies-v2',
  'parent':{'path':old,'sha256':file_sha(ROOT/old)},'capacity':512,
  'constructor_AST_difference':'two fixed registry caps and added new-source pin only','all_operational_methods_inherited':True,
  'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in sorted(paths)],'automatic_promotions':0}))
 print(file_sha(ROOT/'theory321-runtime-dependencies-v2.json'))
if __name__=='__main__':build()
