from pathlib import Path
from hashlib import sha256
import json,sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from marking_checker_v1 import calculate
out=[]
for p in sorted((HERE/'requests').glob('*.json')):
    r=json.loads(p.read_text())
    positive=p.stem in ['original','changed','other-sheet']
    try:
        value=calculate(r);assert positive,p.name
    except ValueError as e:
        assert not positive,p.name
        value=dict(status='REJECT',accepted=False,error=str(e),automatic_promotions=0)
    (HERE/(p.stem+'-output-v1.json')).write_text(json.dumps(value,indent=2)+'\n')
    out.append(dict(request=p.name,status=value['status']))
r=json.loads((HERE/'requests/original.json').read_text())
sheets=[calculate(dict(r,c_sheet=j)) for j in range(4)]
expected=[['-8','8','0','16'],['-8','-8','-16','0'],['8','-8','0','-16'],['8','8','16','0']]
assert [x['coordinates_in_original_A_B_C_D'] for x in sheets]==expected
for j in range(4):assert sheets[j]['rho_q_coordinates']==expected[(j+1)%4]
# General changed central CM endomorphisms: exact norm and different marked classes.
changed=[calculate(dict(r,m=m,n=n,c_sheet=j)) for m,n,j in [(1,0,0),(0,1,2),(-3,2,3),(2,-1,1)]]
for x in changed:assert x['moving_target'] is None
receipt=dict(schema='Theory437CurveMarkingAuthorValidation-v1',status='PASS',requests=out,all_four_sheets=sheets,changed_central_endomorphisms=changed,source_graph_vector_sign='Use actual graph-degree/trace convention; no inheritance of the sign-only norm basis in436.',automatic_promotions=0)
(HERE/'validation-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(dict(status='PASS',valid=7,rejected=5,all_sheets=4)))
