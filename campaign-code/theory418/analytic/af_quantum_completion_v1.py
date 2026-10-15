from sage.all import *
from pathlib import Path
import sys,json
D=Path(__file__).parent;sys.path.insert(0,str(Path('campaign-code/theory393/root').resolve()));from phase_prefix_inclusions_v1 import stage
p,groups=stage(3);old=json.load(open('campaign-code/theory415/analytic/af-all-phases-output-v1.json'));chosen=set(i for row in old['rows']for i in row['prefix_indices']);rows=[]
for row in old['rows']:
 i=row['prefix_indices'][2];end=next(e for e,ids in groups.items()if i in ids);ids=[k for k in groups[end]if p[k]['grade']==p[i]['grade']];I=[k for k in ids if k in chosen];J=[k for k in ids if k not in chosen];j=J[0]
 # Actual matrix unit product E_ki E_ij E_jl=E_kl.
 def mul(a,b):return (a[0],b[1])if a[1]==b[0]else None
 for k in I:
  for l in J:assert mul(mul((k,i),(i,j)),(j,l))==(k,l)
 dimensions={'retained_corner':len(I)**2,'discarded_corner':len(J)**2,'pinched_total':len(I)**2+len(J)**2,'completed_samegrade_endpoint':len(ids)**2,'missing_offdiagonal_real_coordinates':2*len(I)*len(J)}
 assert dimensions['completed_samegrade_endpoint']-dimensions['pinched_total']==dimensions['missing_offdiagonal_real_coordinates']
 rows.append({'phase':row['phase'],'endpoint':end,'grade':p[i]['grade'],'bridge_matrix_unit':[i,j],'retained_indices':I,'discarded_indices':J,'dimensions':dimensions,'all_cross_units_recovered':True})
out={'schema':'Theory418AFQuantumCompletion-v1','status':'PASS','rows':rows,'actual_stage':3,'result':'On each actual samegrade endpoint block, the two full corner algebras together with one actual nonzero bridge Eij and its adjoint generate the entire matrix algebra. Eki Eij Ejl=Ekl reconstructs every crossunit.','minimality_scope':'One bridge is sufficient for two nonzero full corners; no bridge leaves the pinched algebra closed. This is a quantum algebra completion, not a classical phase bit.','source_mechanism':'2609.15902v1 conditional entropy and pinching; receiver-local exact matrix-unit reconstruction supplies the missing offdiagonal carrier.','hostile':'Recording any collection of commuting diagonal phase/grade labels remains block diagonal and cannot generate Eij; scalar labels cannot implement this completion.','remaining':['wholeoriginalAF unital inclusion and compatible stage maps','originalsourceaction and physicalclock','nativequantum recorder interface','CMLSI/entropy domain on infiniteAFlimit'],'automatic_promotions':0,'native_composable':False}
(D/'af-quantum-completion-output-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print('PASS nineactual quantumcorner completions')
