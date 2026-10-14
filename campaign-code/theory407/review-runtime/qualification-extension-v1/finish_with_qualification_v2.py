#!/usr/bin/env python3
"""Exact original closure checks with two v2 snapshot names and two frontier pins.

This adapter first verifies the installed root-admitted six-row extension.
It does not skip any closure condition or alter frozen publication evidence.
"""
from pathlib import Path
from hashlib import sha256
import importlib.util,json,sys
from extend_qualifications_v1 import R,RECEIPT,NEW_Q,verify_installed,need,pin
ROLE='publication-engineering/finish_campaign_v1.py'
EXPECTED='23ac67b587443b2d62f0a363a6150cc8300daa4765e7924b6fbc8bf88e40fca8'
def reviewed_source():
 p=R/'campaign-code/theory407/publication-engineering/inherited_logic_v1.py'
 s=importlib.util.spec_from_file_location('t407_pinned_final_logic',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
 original=m.source_for(ROLE);need(sha256(original.encode()).hexdigest()==EXPECTED,'Exact inherited closure code changed')
 need(original.count('theory407-search-current-v1.json')==6 and original.count('theory407-search-manual-v1.md')==5,'Unexpected snapshot reference sites')
 code=original.replace('theory407-search-current-v1.json','theory407-search-current-v2.json').replace('theory407-search-manual-v1.md','theory407-search-manual-v2.md')
 old=" for key in ['current_scope_qualification','current_search_deployment_repair']:"
 new=" refs.update(current_qualification_extension='"+RECEIPT+"',current_qualified_record_manifest='"+NEW_Q+"')\n"+old
 need(code.count(old)==1,'Unique frontier pointer integration point required');code=code.replace(old,new)
 compile(code,__file__,'exec')
 return original,code
if __name__=='__main__':
 original,code=reviewed_source()
 if sys.argv[1:]==['--audit-adapter']:
  print(json.dumps(dict(status='PASS-STATIC',original_effective_sha256=EXPECTED,adapted_effective_sha256=sha256(code.encode()).hexdigest(),snapshot_filename_sites=11,added_frontier_pointer_keys=['current_qualification_extension','current_qualified_record_manifest'],closure_conditions_removed=0,automatic_promotions=0),sort_keys=True,indent=2))
 else:
  verify_installed(require_live=True)
  exec(compile(code,__file__,'exec'),dict(__name__='__main__',__file__=__file__))
