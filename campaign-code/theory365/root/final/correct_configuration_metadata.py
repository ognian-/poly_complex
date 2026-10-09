"""Append-only metadata correction; actual backend/data/native contracts unchanged."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json,shutil
R=Path(__file__).resolve().parents[4]
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,sha256=sha256(b).hexdigest(),bytes=len(b))
def write(p,x):
 q=R/p;assert not q.exists(),p;q.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
post=read('campaign-code/theory365/postchange/receipt.json');assert post['status']=='PASS'and post['request_count']==205
old=read('theory365-search-current-v1.json');assert old['runtime_revision']['new_native_rules']==0 and old['explicit_literal_arithmetic_ports']['new_native_rules']==3
assert(R/'search-current.json').read_bytes()==(R/'theory365-search-current-v1.json').read_bytes()
native=read('campaign-code/theory365/runtime-prep/native-controls-v1.json');assert native['native_rules']==423 and native['native_interfaces']==435
new=deepcopy(old);new['runtime_revision']['new_native_rules']=3;new.update(documentation_revision='theory365-v2',manual='theory365-search-manual-v2.md',status='Reviewed actual current5 backend; corrected inherited runtime_revision rule-count metadata, actual all205branch watches preserved under frozenv1')
write('theory365-search-current-v2.json',new)
s=(R/'theory365-search-manual-v1.md').read_text().replace('theory365-search-current-v1.json','theory365-search-current-v2.json').replace('theory365-search-manual-v1.md','theory365-search-manual-v2.md')
s+='\nConfiguration qualification: frozenv1 incorrectly retained runtime_revision.new_native_rules=0 while its actual backend, explicit ports and dependency manifest already had3. Version2 corrects that descriptive count. All backend/data/service/dependency/native contract bytes are unchanged; actual205 current branches remain frozen underv1. No proof or native result is revised, and this metadata correction introduces no new mathematical producer requiring a replay. Actual default CLI receipts usev2.\n'
assert not(R/'theory365-search-manual-v2.md').exists();(R/'theory365-search-manual-v2.md').write_text(s)
for target,src in [('search-current.json','theory365-search-current-v2.json'),('search-manual.md','theory365-search-manual-v2.md')]:shutil.copyfile(R/src,R/target)
write('theory365-search-activation-v2.json',dict(schema='Theory365MetadataQualifiedRootSearchActivation-v2',adjudicated_by='root',parent=pin('theory365-search-activation-v1.json'),configuration=pin('theory365-search-current-v2.json'),manual=pin('theory365-search-manual-v2.md'),actual_v1_source_watch=pin('campaign-code/theory365/postchange/receipt.json'),native_control=pin('campaign-code/theory365/runtime-prep/native-controls-v1.json'),unchanged_backend=pin('apoly/theory365_live_search_current.py'),unchanged_service=pin('apoly/theory365_services.py'),unchanged_data=new['data'],unchanged_dependency=pin('theory365-search-revision-dependencies.json'),changed_descriptive_field=dict(path='/runtime_revision/new_native_rules',old=0,new=3),native_semantics_unchanged=True,source_query_semantics_unchanged=True,manual_recipe_semantics_unchanged=True,new_producer_change=False,source_replays=0,qualification='Original frozenv1 inaccurate descriptive count retained; actual3finiteports/423rules435interfaces independently verified. Version2 fixes currentdefaults without retrospective evidence rewriting.',automatic_promotions=0))
print('Corrected current countmetadata byappendonlyv2; actualbackend/data/native/source semantics unchanged')
