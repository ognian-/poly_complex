from pathlib import Path
import json,hashlib,datetime
from sage.all import ZZ,matrix
import lattice_flag_homotopy_v1 as checker
R=Path(__file__).resolve().parent;root=R.parents[3]
p=root/'campaign-code/theory381/geometry/cm11-bar-matrices-v1.json'
b=p.read_bytes();source=dict(path=str(p.relative_to(root)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
proposal=R/'cm11-before-quotient-probe-v1.json';assert not proposal.exists();proposal.write_text(json.dumps(dict(created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),source=source,question='Does the literal t00 projection of the actual CM11 bar/exterior Frobenius discrepancy factor through the binomial coefficient, and yield an actual retained p-adic nullhomotopy on that quotient?',proposal='Project only the cochain complex and discrepancy map. Frobenius itself generally does not descend to this scalar quotient. Test p23 wedge(0,3) and changedp67 wedge(0,2).',automatic_promotions=0),indent=2)+'\n')
rows=[]
for row in json.loads(b)['rows']:
 prime=row['prime'];col=2 if prime==23 else 1
 d=matrix(ZZ,row['differential']);H=matrix(ZZ,row['retained_homotopy']);P2=matrix(ZZ,row['degree2_Frobenius']);S=matrix(ZZ,row['exterior_section']);W=matrix(ZZ,row['exterior_Frobenius'])
 assert d.row(0)==-matrix.identity(ZZ,65).row(10)
 value=int(H[10,col]);f=int((P2*S-S*W)[0,col]);assert f==-value and value in [-2,6]
 payload=dict(schema=checker.SCHEMA,prime=2,retained_exponent=1,source_dimensions=[0,1],target_dimensions=[1,1],source_differentials=[[[]]],target_differentials=[[[-1]]],map=[[[]],[[f]]],lower_homotopy=[[[0]]],source_flags=[[[],[[1]]],[[],[[2]]]],target_flags=[[[[2]],[[1]]],[[[4]],[[2]]]],source_operator=None,target_operator=None)
 out=checker.check(payload);assert out['solution_exists'];h=out['homotopy'][0][0][0];assert h['numerator']==value and h['denominator']==1
 for kind,data in [('input',payload),('output',out)]:
  q=R/f'cm11-p{prime}-flag-{kind}-v1.json';assert not q.exists();q.write_text(json.dumps(data,indent=2,sort_keys=True)+'\n')
 rows.append(dict(reduction_prime=prime,wedge_column=col,binomial_row=10,tensor_row=0,homotopy=value,discrepancy=f,retained_residue_mod2=0,mod4_discrepancy=f%4,Frobenius_on_quotient_inferred=False))
q=R/'cm11-quotient-checks-v1.json';assert not q.exists();q.write_text(json.dumps(dict(status='PASS',source=source,rows=rows,automatic_promotions=0,scope='Actual projected discrepancy/homotopy, supplied coefficient flags; not a Frobenius-stable quotient or geometric Nygaard identification.'),indent=2)+'\n')
print('PASS',rows)
