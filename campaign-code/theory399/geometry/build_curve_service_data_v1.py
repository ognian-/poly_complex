from sage.all import *
from pathlib import Path
import json,hashlib
P=Path(__file__).parent
allrows={}
for component,path,stop in [('J11','campaign-code/theory399/geometry/probe_localization_rosati_v1.py','curve=lambda'),('J7','campaign-code/theory399/geometry/probe_ns40_quotient_v1.py','G=matrix')]:
 ns={'__file__':str(P/'build_curve_service_data_v1.py')};exec(Path(path).read_text().split(stop)[0],ns)
 D=ns['D'];mul=ns['mul'];adj=ns['adj'];half=ns['half'];mon=ns['mon'];powers=[mon(0,i)for i in range(5)]
 tensor=[[[str(half(mul(d,mul(powers[i],adj(powers[j])))))for j in range(5)]for i in range(5)]for d in D]
 poly=[243,0,0,0,0,24,0,0,0,0,1]if component=='J11'else[27,0,0,0,0,0,1]
 # J7=(T2+3)(T2-3T+3)(T2+3T+3)=T6+27.
 allrows[component]={'tensor':tensor,'Frobenius_polynomial_low_to_high':poly,'output_block_offset':15 if component=='J11' else 0,'labels':ns['labels']}
(P/'curve-pairing-data-v1.json').write_text(json.dumps({'schema':'Theory399CurvePairingData-v1','rows':allrows,'quotient_norm_pairing_factor':2,'automatic_promotions':0},indent=2)+'\n');print('PASS generated actual norm-pairing tensors')
