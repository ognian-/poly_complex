"""New actual addressed integral sign local system; it is NOT integral wrap2."""
from pathlib import Path
from itertools import product,combinations
import json
from sage.all import ZZ,GF,matrix

axes={d:list(combinations(range(4),d))for d in range(5)}
vertices=list(product(range(3),repeat=4))
cells={d:[(v,I)for v in vertices for I in axes[d]]for d in range(5)}
ix={d:{c:i for i,c in enumerate(cells[d])}for d in range(5)}
Ds=[];checks=[]
for d in range(4):
    terms={}
    for row,(v,J) in enumerate(cells[d+1]):
        for t,j in enumerate(J):
            I=tuple(x for x in J if x!=j);u=list(v);u[j]=(u[j]+1)%3;u=tuple(u);sign=(-1)**t
            terms[row,ix[d][v,I]]=terms.get((row,ix[d][v,I]),0)-sign
            weight=-1 if j==0 and v[0]==2 else 1
            terms[row,ix[d][u,I]]=terms.get((row,ix[d][u,I]),0)+sign*weight
    Ds.append(matrix(ZZ,len(cells[d+1]),len(cells[d]),terms,sparse=True))
for d in range(3):assert Ds[d+1]*Ds[d]==0;checks.append('actual-square-zero-'+str(d))
expected=[(80,1),(240,3),(240,3),(80,1)];smith=[]
for d,D in enumerate(Ds):
    S=D.dense_matrix().smith_form(transformation=False);diagonal=[abs(int(S[i,i]))for i in range(min(S.dimensions()))if S[i,i]]
    one,two=expected[d];assert diagonal==[1]*one+[2]*two
    smith.append(dict(degree=d,ones=one,twos=two,rank=len(diagonal)));checks.append('actual-integral-Smith-'+str(d))
field_rows=[]
for p,expectedr in ((2,[80,240,240,80]),(3,[81,243,243,81])):
    ranks=[D.change_ring(GF(p)).rank()for D in Ds];assert ranks==expectedr
    dimensions=[len(cells[d])-(ranks[d-1]if d else 0)-(ranks[d]if d<4 else 0)for d in range(5)]
    field_rows.append(dict(p=p,ranks=ranks,full_dimensions=dimensions,truncated_dimensions=dimensions[:3]+[len(cells[3])-ranks[2]]));checks.append('actual-derived-coefficient-'+str(p))
receipt=dict(schema='Theory367ActualIntegralSignControls-v1',status='PASS',checks=checks,cell_counts=[len(cells[d])for d in range(5)],smith=smith,full_integral_cohomology=['0','Z/2','(Z/2)^3','(Z/2)^3','Z/2'],truncated_integral_cohomology=['0','Z/2','(Z/2)^3','Z^81 plus (Z/2)^3'],field_comparisons=field_rows,changed_receiver='Genuine unit character rho(g)=(-1)^g0 overZ; unchanged integral wrap2 is nonunit and remains separate.',original_C4_added=0,automatic_promotions=0)
p=Path(__file__).with_name('integral-sign-exact-receipt-v1.json');assert not p.exists();p.write_text(json.dumps(receipt,indent=2)+'\n');print('PASS actual integral sign Smith and nonflat F2/F3 comparisons',flush=True)
