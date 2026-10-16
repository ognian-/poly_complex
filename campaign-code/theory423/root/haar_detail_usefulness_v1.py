"""Exact rational interval audit of actual geometric Haar detail energy."""
from fractions import Fraction as F
from pathlib import Path
import re,json,hashlib
P=Path('campaign-code/theory423/root')
src=Path('campaign-code/theory423/analytic/period-haar-output-v1.json')
def interval(s):
 c,r=s.split('+/-');c=c.strip();x=F(c)if c else F(0);rad=F(r.strip());return x-rad,x+rad
def difference(a,b):return ((a[0]-b[1])/2,(a[1]-b[0])/2)
def square(a):
 lo,hi=a
 return (F(0)if lo<=0<=hi else min(lo*lo,hi*hi),max(lo*lo,hi*hi))
d=json.loads(src.read_text());means=[]
for s in d['cell_means']:
 coords=re.findall(r'\[([^\]]+)\]',s);assert len(coords)==2
 means.append([interval(v)for v in coords])
assert len(means)==8
energy=[F(0),F(0)];rows=[]
for j in range(4):
 detail=[difference(means[2*j][k],means[2*j+1][k])for k in [0,1]]
 squares=[square(v)for v in detail]
 norm=[sum(v[k]for v in squares)for k in [0,1]]
 for k in [0,1]:energy[k]+=norm[k]/4
 rows.append(dict(parent=j,detail_rectangle=[[str(v)for v in z]for z in detail],norm_squared_enclosure=list(map(str,norm))))
assert energy[0]>F(5597,1000000) and energy[1]<F(5769,1000000)
assert all(F(r['norm_squared_enclosure'][0])>0 for r in rows)
out=dict(schema='Theory423ActualGeometricHaarDetailBenefit-v1',status='PASS-EXACT-RATIONAL-ENCLOSURE',input=dict(path=str(src),bytes=src.stat().st_size,sha256=hashlib.sha256(src.read_bytes()).hexdigest()),measure='dtheta/(2*pi) on the actual annular E0 path; binary digit map pushes Bernoulli cylinder measure to these arcs',identity='||f-E2 f||_2^2 - ||f-E3 f||_2^2 = ||(E3-E2)f||_2^2 = (1/4) sum_j |(a_2j-a_(2j+1))/2|^2',exact_energy_enclosure=list(map(str,energy)),simple_strict_lower='5597/1000000',simple_strict_upper='5769/1000000',rows=rows,hostiles=['Discarding detail makes the reconstruction E2 instead of E3, with strictly larger L2 error.','This is no improvement of the exact total period from detail: integration sees only the constant component.','No Cantor metric or Gamma-Haar generator is identified with geometric dynamics.'],automatic_promotions=0,native_composable=False,full_marking_claim=False)
p=P/'haar-detail-usefulness-output-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status='PASS',strict_energy_interval=[out['simple_strict_lower'],out['simple_strict_upper']])))
