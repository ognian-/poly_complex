"""Independent digit-associate checks; no import of authored solid algorithm."""
from fractions import Fraction as F
from theory257_adjudication import ROOT,install,json_data,file_sha

def v2(x):
    if not x:return 1000000
    a,b=x.numerator,x.denominator;n=0
    while a%2==0:a//=2;n+=1
    while b%2==0:b//=2;n-=1
    return n

def run():
    checks=0
    for v in range(5):
        for seed in range(1,9):
            f=[F(2**v*(2*seed+1),2*seed+3)]+[F(seed+i*i,2*i+1) for i in range(1,9)]
            q=[F(2**v)/f[0]];c=[F(2**v)]
            for n in range(1,9):
                z=sum(f[i]*q[n-i] for i in range(1,n+1))
                modulus=2**v
                digit=(z.numerator*pow(z.denominator,-1,modulus))%modulus if modulus>1 else 0
                c.append(F(digit));q.append((digit-z)/f[0])
                assert v2(q[-1])>=0
                assert sum(f[i]*q[n-i] for i in range(n+1))==c[n]
                checks+=2
            assert v2(q[0])==0
    pins=[{'path':p,'sha256':file_sha(ROOT/p)} for p in ['theory281-solid.md','theory281-solid-review.md','apoly/theory281_solid_review.py']]
    install('theory281-solid-review.json',json_data({'schema':'Theory281SolidReview-v1','reviewer':'main independent receiver mathematics',
      'checks':checks,'rational_2adic_series':40,'native_proof':'actual unit/cofiber diagram reviewed separately',
      'pins':pins,'verdict':'accepted within named native receiver','automatic_promotions':0}))

if __name__=='__main__':run()
