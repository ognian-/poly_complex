from sage.all import *
from itertools import combinations
from multiprocessing import get_context
from pathlib import Path
import json, hashlib, time
ROOT=Path('/home/ogi-agent/github/poly_complex')
OUT=ROOT/'campaign-code/theory377/review-geometry'
source=ROOT/'theory329-scroll-receiver.json'
literal=json.loads(source.read_text())['integral_cubic']
AZ=PolynomialRing(ZZ, ['a'+str(i) for i in range(9)])
A7=PolynomialRing(GF(7),AZ.variable_names(),order='degrevlex')
TZ=PolynomialRing(AZ,['t0','t1','t2'],order='degrevlex')
PX=PolynomialRing(ZZ,['x'+str(i) for i in range(6)])
F=PX(literal)
charts=list(combinations(range(6),3))
# Write the cubic by its exponent dictionary, not the author's substitution code.
def equations(piv):
    t=TZ.gens(); a=AZ.gens(); free=[j for j in range(6) if j not in piv]
    coords=[]
    for j in range(6):
        coords.append(t[piv.index(j)] if j in piv else sum(TZ(a[3*r+free.index(j)])*t[r] for r in range(3)))
    f=TZ.zero()
    for ex,c in F.dict().items():
        term=TZ(c)
        for j in range(6): term*=coords[j]**ex[j]
        f+=term
    mons=sorted([e for e in f.dict()],key=lambda e:(-sum(e),tuple(reversed(e))))
    assert len(mons)==10 and all(sum(e)==3 for e in mons)
    return [AZ(f.monomial_coefficient(prod(t[i]**e[i] for i in range(3)))) for e in mons],mons

def one(piv):
    start=time.monotonic(); eq,mons=equations(piv)
    reduced=list(A7.ideal([A7(f) for f in eq]).groebner_basis(algorithm='libsingular:slimgb'))
    rec={'pivots':list(piv),'equation_exponents':[list(e) for e in mons], 'integral_equations':[str(f) for f in eq], 'groebner_basis':[str(f) for f in reduced]}
    if reduced==[A7.one()]: rec['kind']='unit'
    else:
        assert len(reduced)==9 and all(f.total_degree()==1 for f in reduced)
        mat=matrix(GF(7),[[f.monomial_coefficient(a) for a in A7.gens()] for f in reduced])
        assert mat.rank()==9
        point=mat.solve_right(vector(GF(7),[-f.constant_coefficient() for f in reduced]))
        assert all(A7(f)(*point)==0 for f in eq)
        free=[j for j in range(6) if j not in piv]
        M=matrix(GF(7),3,6)
        for i in range(3):
            M[i,piv[i]]=1
            for h,j in enumerate(free): M[i,j]=point[3*i+h]
        pl=vector(GF(7),[M.matrix_from_columns(c).det() for c in charts])
        pl/=next(x for x in pl if x)
        rec.update(kind='reduced-rational-singleton',point=list(map(int,point)),matrix=[list(map(int,row)) for row in M],plucker=list(map(int,pl)))
    rec['seconds']=float(time.monotonic()-start)
    (OUT/('independent-chart-'+''.join(map(str,piv))+'-v1.json')).write_text(json.dumps(rec,indent=2)+'\n')
    return rec

if __name__=='__main__':
    started=time.monotonic()
    with get_context('fork').Pool(4) as pool: results=pool.map(one,charts)
    units=[r['pivots'] for r in results if r['kind']=='unit']
    points=[r for r in results if r['kind']!='unit']
    assert len(points)==17 and units==[[0,1,3],[1,2,4],[3,4,5]]
    assert len({tuple(r['plucker']) for r in points})==1
    point=points[0]['point']; assert point==[1,0,4,4,1,1,0,4,3]
    eq,mons=equations((0,1,2)); vals=[f(*point) for f in eq]
    assert all(v%7==0 for v in vals)
    rhs=vector(GF(7),[-v//7 for v in vals])
    J=matrix(GF(7),[[f.derivative(a)(*point) for a in AZ.gens()] for f in eq])
    witness=vector(GF(7),[0,1,2,6,3,1,0,3,4,4])
    assert J.rank()==9 and J.augment(matrix(rhs).transpose()).rank()==10
    assert witness*J==0 and witness*rhs==2
    out={'schema':'Theory377IndependentCubicReview-v1','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'sage_version':version(),'all_charts':20,'unit_charts':units,'reduced_rational_singletons':17,'common_plucker':points[0]['plucker'],'chart012_point':point,'coefficient_exponents':[list(e) for e in mons],'equation_values':list(map(int,vals)),'jacobian':[list(map(int,r)) for r in J],'jacobian_rank':int(J.rank()),'augmented_rank':int(J.augment(matrix(rhs).transpose()).rank()),'rhs':list(map(int,rhs)),'witness':list(map(int,witness)),'witness_pairing':int(witness*rhs),'independently_authored':True,'computational_authority_only':True,'formal_proof':False,'automatic_promotions':0,'wall_seconds':float(time.monotonic()-started)}
    (OUT/'independent-cubic-v1.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='jacobian'}))
