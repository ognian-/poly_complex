from pathlib import Path
import json,gzip,hashlib
from sage.all import matrix,ZZ,QQ,lcm
D=Path(__file__).parent;p=Path('campaign-code/theory388/root/cm11-metric-chain-v1.json');x=json.loads(p.read_text());F=matrix(ZZ,x['column_action']);E=matrix(ZZ,x['fixed_basis']);P=matrix(ZZ,x['integral_retraction']);R=matrix(QQ,x['reynolds']);G=matrix(QQ,x['positive_rosati_gram']);M=matrix(ZZ,x['fixed_vectors_to_coinvariant_periods']);assert F**5==matrix.identity(ZZ,25)and F*E==E
# Changed actualtensorreceiverCM11 lattice tensor9regulargridpositions.
J=matrix.ones(QQ,9,9)/9;RR=R.tensor_product(J);assert RR**2==RR;den=lcm(v.denominator()for v in RR.list());assert den==45
Z=9*M;sn,U,V=Z.smith_form();ds=[abs(int(v))for v in sn.diagonal()];assert ds==[45]*5
# Changedretainedoldposition2tie atd=-4versus-5.
s=Path('campaign-code/theory383/integral-history/source_controls_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('\nws=')],ns);schedule=ns['schedule'];attempts=[]
for prefix in[(3,),(-1,),(-1,3),(3,-1)]:
 a=prefix+(3,-1,-1,-1);b=a+(-1,);ra,rb=schedule(a),schedule(b);pa=len(prefix)+1
 if(ra[-1]['I']-ra[-1]['O'],rb[-1]['I']-rb[-1]['O'])==(-4,-5):
  ca,cb=schedule(a+(3,3)),schedule(b+(3,3));attempts.append({'prefixes':[a,b],'old_position':pa,'score_gaps':[-4,-5],'before':[ra,rb],'continued':[ca,cb],'acceptance':[pa in ca[-1]['accepted'],pa in cb[-1]['accepted']]})
assert any(a['acceptance']==[True,False]for a in attempts)
out={'schema':'Theory388RetainedCrossline-v1','actual_CM11_input':{'path':str(p),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()},'new_tensor_receiver':'Actualrank25CM11integraldivisorlattice tensorZ[C3²] of9Work2gridpositions; groupC5xC3²','rational_Reynolds_shape':RR.dimensions(),'minimal_projection_denominator':int(den),'fixed_to_coinvariant_matrix':[list(r)for r in Z],'fixed_to_coinvariant_Smith':ds,'equivariant_integral_section':False,'obstruction':'Eachof5independentfixedclasseshascoinvariantperioddivisible45. Aunitperiodcannothaveequivariantintegralpreimage. TheactualCM11C5obstructionandWork2gridC3²obstructionmultiplyinthedeclaredtensorreceiver.','metric':'G_CM11tensorI9 positiveandinvariant; fixedspaceorthogonalReynoldsRR. Noncanonicalintegralsectionexistsonunderlyingfreequotientbutcannotbeequivariant; rationalminimumrequiresdenominator45.','retained_Thompson':attempts,'recorder_status_guard':'Oldpositionandcandidatesetsdeterminefutureacceptance; matchingclippedscorealonecannotdefinetheinitializedrecorderstate. Noarbitrarybijectiontosource376declared.','automatic_promotions':0}
(D/'retained-crossline-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,default=int).encode(),mtime=0));print('actualCM11 tensorWork2fixedindex45^5; oldpositionties',len(attempts))
