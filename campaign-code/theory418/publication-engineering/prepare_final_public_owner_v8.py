"""Stage explicit actual public owner and retained supporting-engine metadata."""
from pathlib import Path
from hashlib import sha256
import json,ast,difflib
R=Path(__file__).resolve().parents[3];E=Path(__file__).parent;t=E/'finish_campaign_v7.py';s=t.read_text();a=s.replace("PUBLIC=D+'public-validation/review-v1.json'","PUBLIC='campaign-code/theory418/review-publication-final/review-v1.json'")
old=" local_component=native_review['supporting_engine_component']\n need(local_component in ('PrincipalProduct418','RecorderContinuation114_416','RecorderPrincipal415','Euler389'),'Explicit supporting engine component required')"
new=""" local_component=native_review.get('supporting_engine_component')
 if local_component is None:
  # Current zero-addition observation retains the exact preceding engine review.
  # Project only its component label; do not alter the sealed observation.
  need(expected['new_native_rules']==expected['new_native_interfaces']==0,'Missing component label cannot accompany native additions')
  inherited_ref=native_review['inherited_native_review'];need(pin(inherited_ref['path'])==inherited_ref,'Inherited supporting-engine review changed')
  inherited=read(inherited_ref['path']);cfg=read(capture['current_search']['path'])
  local_component=inherited.get('supporting_engine_component')
  need(local_component=='PrincipalProduct417' and cfg['native_principal_product_extension']['component']==local_component,'Unchanged actual supporting engine must be PrincipalProduct417')
  for field in ('local_supporting_engine_rules','local_supporting_engine_interfaces'):
   need(type(inherited.get(field))is int and inherited[field]==native_review[field],'Retained supporting-engine count changed')
 need(local_component in ('PrincipalProduct417','RecorderContinuation114_416','RecorderPrincipal415','Euler389'),'Explicit supporting engine component required')"""
assert old in a;a=a.replace(old,new);ast.parse(a);p=E/'proposed-helpers-v8/publication-engineering/finish_campaign_v7.py';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(a)
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
(E/'publication-helper-stage-diff-v8.patch').write_text(''.join(difflib.unified_diff(s.splitlines(True),a.splitlines(True),fromfile=str(t.relative_to(R)),tofile=str(p.relative_to(R)))));(E/'publication-helper-stage-map-v8.json').write_text(json.dumps(dict(schema='Theory418FinalPublicOwnerHelperStage-v8',files=[dict(staged=pin(p),destination=str(t.relative_to(R)),installed_before=pin(t))],changes=['Actual fresh public receipt owner','Missing supporting component label derived only from exact inherited review and identical frozen zero-addition configuration; corrected whitelist417'],root_adjudicated=False,automatic_promotions=0),indent=2)+'\n');(E/'install_qualified_helpers_v8.py').write_text((E/'install_qualified_helpers_v2.py').read_text().replace('publication-helper-stage-map-v2.json','publication-helper-stage-map-v8.json'));print(json.dumps(pin(p)))
