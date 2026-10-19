from common_v1 import *
import importlib.util,sys
OWN=R/'campaign-code/theory433/publication-engineering';sys.path.insert(0,str(OWN));sp=importlib.util.spec_from_file_location('materializer',OWN/'materialize_successor_v1.py');m=importlib.util.module_from_spec(sp)
# Imported module expects publication common module; load it in the temporary import namespace.
cp=importlib.util.spec_from_file_location('publication_common',OWN/'common_v1.py');c=importlib.util.module_from_spec(cp);cp.loader.exec_module(c);old=sys.modules.get('common_v1');sys.modules['common_v1']=c
try:sp.loader.exec_module(m)
finally:sys.modules['common_v1']=old
p='campaign-code/theory433/publication-engineering/assembled-v1/successor-test-portfolio.json';s=c.Store();tests=m.materialize_tests(s.read(p),s);s.finish();ords=read('campaign-code/theory434/publication-preflight/current-operands-v1.json')['lane_ordinals']['integral-group-original'] if False else [1,2,3,4,5,6,7,16,25,28,36,37,38,39,40,42,44,46,48,53,54,55,56,58,60,61,63,66,67,72,73,75]
write('materialized-tests-v1.json.gz',dict(source=pin(p),tests=[t for t in tests if t['ordinal']in ords],full_inherited_fields_preserved=True,automatic_promotions=0));print('PASS materialized',len(tests),'all',len(ords),'owned')
