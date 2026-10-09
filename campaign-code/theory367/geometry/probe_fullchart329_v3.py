#!/usr/bin/env sage -python
from pathlib import Path
import hashlib,json,datetime,time
from sage.all import GF, PolynomialRing
OWN=Path(__file__).resolve().parent;ROOT=OWN.parents[2]
inp=ROOT/'theory329-scroll-receiver.json';data=json.loads(inp.read_text())
A=PolynomialRing(GF(101),names=tuple('a'+str(i)for i in range(9)))
parameters=A.gens();B=PolynomialRing(A,names=('u','v','w'));u,v,w=B.gens()
X=PolynomialRing(GF(101),names=tuple('x'+str(i)for i in range(6)))
F=X(data['integral_cubic'])
images=[u,v,w]+[sum((parameters[3*i+j]*[u,v,w][j]for j in range(3)),B.zero())for i in range(3)]
restriction=X.hom(images,B)(F)
monomials=[u**i*v**j*w**(3-i-j)for i in range(3,-1,-1)for j in range(3-i,-1,-1)]
coefficients=[restriction.monomial_coefficient(mon)for mon in monomials]
I=A.ideal(coefficients);started=time.monotonic();gb=I.groebner_basis();elapsed=time.monotonic()-started
unit= len(gb)==1 and gb[0]==1
rec=dict(schema='Theory367Literal329FullChartMod101-v3',created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='PASS',automatic_promotions=0,pivot_columns=[0,1,2],field='F101',variable_count=9,coefficients=[str(v)for v in coefficients],groebner_basis=[str(v)for v in gb],unit_ideal=bool(unit),elapsed_seconds=elapsed,all_planes_closed=False,input_sha256=hashlib.sha256(inp.read_bytes()).hexdigest())
if unit:
    mult=list(A.one().lift(I));assert sum((a*b for a,b in zip(mult,coefficients)),A.zero())==1
    rec['multipliers']=[str(v)for v in mult];rec['certificate_check']='sum q_i f_i=1 by exact polynomial multiplication overF101'
serialized=json.dumps(rec,indent=2)+'\n'
with (OWN/'fullchart329-mod101-receipt-v3.json').open('x')as out:out.write(serialized)
print(json.dumps(dict(status='PASS',unit_ideal=bool(unit),gb_size=len(gb),seconds=elapsed,bytes=len(serialized))))
