from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import json,re,subprocess
D=Path(__file__).parent
def pin(p):
 b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def interval(s):
 s=s.strip('[]');parts=s.split('+/-');mid=F(parts[0].strip() or 0);radius=F(parts[1].strip())if len(parts)==2 else F(0);return list(map(str,[mid-radius,mid+radius]))
j=json.loads((D/'actual-original-pham-period-comparison-v1.json').read_text());rows=[]
for s in j['literal_four_by_sixteen_periods'][0]:
 m=re.fullmatch(r'(\[.*?\]) \+ (\[.*?\])\*I',s);assert m,s
 rows.append(dict(real=interval(m[1]),imag=interval(m[2])))
# q=12/cuberoot(9) satisfies q^3=192. Decimal only proposes; integer cubes certify.
from decimal import Decimal,localcontext
with localcontext() as c:
 c.prec=110;q=Decimal(192)**(Decimal(1)/3);n=int(q*Decimal(10)**100)
a=F(n,10**100);b=F(n+1,10**100);assert a**3<192<b**3
factor=[str(-b),str(-a)]
old=json.loads(Path('campaign-code/theory396/geometry/k3-vanishing-cycles-v1.json').read_text())
data=dict(schema='Theory404OriginalPhamPeriodRectangles-v1',automatic_promotions=0,period_rectangles=rows,correspondence_factor=factor,Pham_basis=[[int(v)for v in r]for r in old['actual_complement_basis_in_Pham_cycles']],provenance=pin(D/'actual-original-pham-period-comparison-v1.json'),rounding='Exact fractions parse outward printed ComplexBall bounds; the correspondence factor is bracketed by integer-cube inequalities.')
p=D/'period-rectangle-data-v1.json';p.write_text(json.dumps(data,indent=2)+'\n');s=D/'period_service_v1.py';s.write_text(s.read_text().replace('TO_BE_PINNED',sha256(p.read_bytes()).hexdigest()))
base=dict(schema='Theory404OriginalPhamPeriodRequest-v1',receiver='Theory396-ordered-integral-complement-K-positive-Pham',coefficients=[1]+[0]*15)
cases={'positive':base,'changed':dict(base,coefficients=[-2,1]+[0]*14),'hostile':dict(base,receiver='geometric-C-transpose-marking'),'zero':dict(base,coefficients=[0]*16),'bool':dict(base,coefficients=[True]+[0]*15),'float':dict(base,coefficients=[1.0]+[0]*15),'overflow':dict(base,coefficients=[1000001]+[0]*15)}
results=[]
for name,req in cases.items():
 ip=D/f'period-{name}-input-v1.json';ip.write_text(json.dumps(req)+'\n');p=subprocess.run(['python3','-B',str(s),'--input',str(ip)],capture_output=True,text=True);op=D/f'period-{name}-output-v1.json';op.write_text(p.stdout);out=json.loads(p.stdout);expected=0 if name in ['positive','changed','zero'] else 2;assert p.returncode==expected,(name,p.stderr);results.append(dict(case=name,input=pin(ip),output=pin(op),exit_code=p.returncode,status=out['status']))
(D/'period-service-validation-v1.json').write_text(json.dumps(dict(schema='Theory404OriginalPhamPeriodServiceValidation-v1',status='PASS',automatic_promotions=0,implementation=pin(s),data=pin(D/'period-rectangle-data-v1.json'),cases=results),indent=2)+'\n')
print('PASS seven actual originalperiodservice cases')
