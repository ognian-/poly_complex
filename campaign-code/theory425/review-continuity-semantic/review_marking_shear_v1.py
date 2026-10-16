"""Independent rational reconstruction of the root's changed C49 guard probe.

Uses L_sat=L+Z h (index2), rather than copying the author's saturation conjugacy
calculation. K^2=0 proves the inverse for all integer parameters at once.
"""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent

def mm(a,b):return [[sum(x*y for x,y in zip(row,col))for col in zip(*b)]for row in a]
def tr(a):return list(map(list,zip(*a)))
def add(a,b):return [[x+y for x,y in zip(r,s)]for r,s in zip(a,b)]
def pin(path):
    raw=(ROOT/path).read_bytes();return dict(path=path,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())

def main():
    coord='campaign-code/theory425/root/ns-old-loop-coordinates-output-v1.json'
    sat='campaign-code/theory425/root/ns-old-loop-saturation-output-v1.json'
    receipt='campaign-code/theory425/root/marking-ambiguity-probe-v1.json'
    a=json.loads((ROOT/coord).read_text());b=json.loads((ROOT/sat).read_text());r=json.loads((ROOT/receipt).read_text())
    c=a['coordinates'];g=a['gram'];d=[[1,-1,0,0,0,0]];ell=[[2],[2],[2],[0],[0],[0]]
    k=mm(ell,d);ident=[[int(i==j)for j in range(6)]for i in range(6)];m=add(ident,k)
    zero=[[0]*6 for _ in range(6)];p=[[6,0]]*3+[[0,6]]*3
    assert mm(k,k)==zero
    assert mm(k,g)==zero and mm(g,tr(k))==zero
    assert mm(k,p)==[[0,0]for _ in range(6)]
    h=[[Q(1,2)]*6];hc=mm(h,c);dc=mm(d,c)
    assert all(v.denominator==1 for v in hc[0]) and any(dc[0])
    assert mm(h,k)==[[3*x for x in d[0]]]
    assert mm(m,c)==r['changed_n1_integral98']
    assert mm(m,g)==g and mm(g,tr(m))==g and mm(m,p)==p
    # Hence M_n=I+nK and M_-n are inverse; L is preserved, and h->h+3n d
    # preserves the independently reviewed index2 extension L+Zh in both ways.
    output=dict(schema='Theory425IndependentC49ShearReview-v1',status='PASS',inputs=[pin(coord),pin(sat),pin(receipt)],
        exact_checks=['K^2=0','KG=GK^t=0','KP=0','hK=3d','hC integral','dC nonzero','changed n=1 output matches literal6x98 data'],
        proof='K^2=0 gives (I+nK)(I-nK)=I for every integer n. KG=GK^t=0 and KP=0 give pairing and elliptic pushforward invariance. Both maps preserve L; h maps to h+3nd, so they preserve the index2 saturation L+Z h. Since dC is nonzero, all n give distinct maps. Restricted radical vectors have sumA=sumB=0, hence rK=0.',
        conclusion='Pairing, elliptic pushforward and saturation do not uniquely determine the original marking comparison on this actual donor.',
        nonclaims=['No ambient98-lattice extension.','No Hodge, holomorphic, algebraic, metric or original receiver map.'],source_execution_credit=0,automatic_promotions=0)
    (OUT/'independent-marking-shear-review-v1.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(dict(status='PASS',all_integer_parameters=True)))

if __name__=='__main__':main()
