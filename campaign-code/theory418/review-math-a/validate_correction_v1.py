from sage.all import *
from pathlib import Path
import ast,json
from fractions import Fraction
P=Path(__file__).parent
source=(P/'corrected_noninteger_mellin_v2.py').read_text();ns={'__file__':str(P/'corrected_noninteger_mellin_v2.py')};exec(source[:source.index('rows=[]')],ns)
high=next(node for node in ast.walk(ast.parse(source))if isinstance(node,ast.FunctionDef)and node.name=='high')
ns.update(a=QQ(1),b=QQ(1)/2,u=QQ(6));exec(compile(ast.Module(body=[high],type_ignores=[]),'<review-high-branch>','exec'),ns)
C,R=ns['C'],ns['R'];high=ns['high']
assert not high(C(R(0,QQ(1)/100)),True).real().is_finite()
assert high(C(R(QQ(1)/5,QQ(1)/1000)),True).real().is_finite()
assert high(C(R(QQ(1)/10**20)),False).real().is_finite()
ind=json.loads((P/'independent-analysis-output-v1.json').read_text())['Mellin']
fixed=json.loads((P/'corrected-noninteger-mellin-output-v2.json').read_text())['cases']
comparisons=[]
for row,j in zip(ind,[2,1,3]):
 val=QQ(Fraction(row['independent_value']));lo,hi=map(QQ,fixed[j]['value_interval']);assert lo<val<hi
 comparisons.append(dict(parameters=[row['u'],row['a'],row['b']],independent_value=row['independent_value'],in_corrected_interval=True))
cli=[]
for name,expected in [('positive','PASS'),('changed','PASS'),('hostile','REJECT'),('duplicate','REJECT'),('fine','PASS')]:
 p=P/f'mellin-{name}-response-v2.json';z=json.loads(p.read_text());assert z['status']==expected
 cli.append(dict(case=name,status=z['status']))
fine=json.loads((P/'mellin-fine-response-v2.json').read_text());lo,hi=map(QQ,fine['result']['value_interval']);assert lo<QQ(Fraction(ind[0]['independent_value']))<hi
out=dict(schema='Theory418ReviewMellinCorrectionValidation-v1',status='PASS',automatic_promotions=0,analytic_branch_disk_hostile_rejected=True,valid_holomorphic_disk_accepted=True,real_near_endpoint_accepted=True,independent_comparisons=comparisons,public_checker_cases=cli,fine_display=fine['result']['value'],producer_v1_validity='Do not admit its noninteger quadrature certificates; original interval analyticity contract was violated. Algebraic identity and tail derivation remain valid.',root_adoption_required=True)
(P/'mellin-correction-validation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
