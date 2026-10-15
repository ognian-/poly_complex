"""Read-only exact417 bridge smoke check using real root admissions and role advice."""
from pathlib import Path
import sys,json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory417/';sys.path.insert(0,str(R/D/'publication-prep'))
from publication_io_v1 import read,pin
from publication_evidence_v2 import validate_evidence_roles,service_contract_bridge,native_bridge,trajectory_publication_view,validate_independent_runtime_role_map
from campaign_context_v2 import load_capture
from native_admission_v4 import native_counts_from_config

def main():
 advice=read(D+'publication-engineering/publication-adoption-advice-v1.json');a=advice['proposed_evidence_adoption'];roles=validate_evidence_roles(a,pin);r=read(roles['runtime']['path']);n=read(roles['native']['path']);cap=load_capture()
 service=service_contract_bridge(read,pin,a,r,roles['root_contracts']);independent=validate_independent_runtime_role_map(a,read,pin);native=native_bridge(read,pin,a,r,n,cap);t,scope,counts=trajectory_publication_view(read,pin,a)
 config=native_counts_from_config(read(D+'review-runtime/installed-frontend-probe-config-v1.json'),read,pin)
 result=dict(schema='Theory417ActualEvidenceInputValidation-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,root_evidence_adoption_written=False,actual_root_native_service_support_admissions_checked=True,proposed_role_mapping_only=True,service_bridge=service,independent_roles=independent,native=native,trajectory=counts,configuration={k:v for k,v in config.items()if k!='native_extensions'},implementation=pin(__file__),evidence_helper=pin(D+'publication-prep/publication_evidence_v2.py'),native_helper=pin(D+'publication-prep/native_admission_v4.py'),native_receipt_helper=pin(D+'publication-prep/native_receipt_projection_v1.py'),trajectory_helper=pin(D+'publication-prep/trajectory_schema_v1.py'))
 p=R/D/'publication-engineering/evidence-input-validation-v1.json';raw=(json.dumps(result,sort_keys=True,indent=2)+'\n').encode();assert not p.exists()or p.read_bytes()==raw;p.write_bytes(raw);print(json.dumps(pin(str(p.relative_to(R)))))
if __name__=='__main__':main()
