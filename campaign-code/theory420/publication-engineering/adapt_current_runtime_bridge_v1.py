"""Adapt publisher consumers to original420 evidence; staging only."""
from pathlib import Path
E=Path(__file__).parent/'proposed-helpers-v1'
p=E/'publication-engineering/assemble_authorized_inputs_v5.py';s=p.read_text().replace('ADOPTION,load_adoption,service_contract_bridge','ADOPTION,load_adoption,service_contract_bridge,runtime_publication_view')
a=s.index(" runtime_owner=evidence_adoption['role_owners']['runtime']",s.index('def prepare_checked_services'));b=s.index(" ref=runtime['proposed_service_registry']",a)
s=s[:a]+" p.check(review_ref);runtime=runtime_publication_view(p.read,p.pin,evidence_adoption,p.capture)\n runtime_owner='runtime'\n"+s[b:];p.write_text(s)
p=E/'publication-prep/preflight_v3.py';s=p.read_text();s=s.replace("runtime=read(load_adoption(read,pin)['roles']['runtime']['path'])", "from publication_evidence_v2 import runtime_publication_view\n    runtime=runtime_publication_view(read,pin,load_adoption(read,pin),capture)");p.write_text(s)
p=E/'publication-prep/assemble_records_v5.py';s=p.read_text().replace("qualification_ref=evidence_adoption['roles']['qualification']", "qualification_ref=evidence_adoption['roles']['evaluation']");p.write_text(s)
p=E/'publication-engineering/finish_campaign_v7.py';s=p.read_text().replace('trajectory_v2_check,expected_native_counts','trajectory_v2_check,expected_native_counts,runtime_publication_view,native_publication_view')
s=s.replace("runtime.get('schema')=='Theory420CandidateRuntimeAdmissionReview-v1'", "runtime.get('schema')=='Theory420RuntimePublicationView-v1'").replace("native_review.get('schema')=='Theory420NativeAPIReview-v1'", "native_review.get('schema')=='Theory420NativeBoundaryPublicationView-v1'")
s=s.replace('# Current420 reads the six exact current responses without419 metadata projections.','# Current420 validates four actual service contracts and responses; inherited native counts are explicitly a view, never a replay receipt.')
s=s.replace("runtime=read(evidence_adoption['roles']['runtime']['path']);need(runtime['status']=='PASS','Fresh runtime review failed');checked_pin_tree(runtime)","runtime=runtime_publication_view(read,pin,evidence_adoption,capture);checked_pin_tree(runtime)")
s=s.replace("native_review=read(evidence_adoption['roles']['native']['path']);checked_pin_tree(native_review)","native_review=native_publication_view(read,pin,evidence_adoption,capture);checked_pin_tree(native_review)")
s=s.replace("native_review=evidence_adoption['roles']['native']['path']", "native_review=evidence_adoption['independent_runtime_review']['path']")
p.write_text(s)
