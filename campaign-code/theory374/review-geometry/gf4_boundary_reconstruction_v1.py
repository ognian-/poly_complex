"""Independent exact number-field substitution for selected final GF4 obstructions."""
from pathlib import Path
import gzip,json,hashlib
from sage.all import QQ, ZZ, NumberField, PolynomialRing, GF, matrix, vector
OUT=Path(__file__).resolve().parent;GEO=OUT.parent/'geometry';ROOT=OUT.parents[2]
tree=json.loads(gzip.decompress((GEO/'GF4-complete-new-orders-v1.json.gz').read_bytes()))
original=json.loads((ROOT/'theory329-scroll-receiver.json').read_text())['integral_cubic']
seed=json.loads((ROOT/'campaign-code/theory369/review/geometry/corrected-Grassmann-successor-seeds-v1.json').read_text())['all_full_chart_lifts'][2]
P=PolynomialRing(QQ,'a');a=P.gen();U=NumberField(a*a+a+1,'w');w=U.gen()
K=GF(4,'w');wk=K.gen();J=matrix(K,seed['firstorder_jacobian']);assert J.rank()==8
PR=PolynomialRing(QQ,[f'x{i}' for i in range(6)]);f=PR(original)
checks=[]
for row_index,row in enumerate(tree['rows']):
    last=row['levels'][-1];prev=row['levels'][-2];N=last['exponent'];states=prev['all_series']
    assert len(states)==last['input_states'] and last['compatible_states']==0
    assert len(last['failed_parents'])==len(states)
    RP=PolynomialRing(U,'p');p=RP.gen();e,u,v=row['e'],row['u'],row['v']
    E=NumberField(p**e-2*v*p-2*u,'pi');pi=E.gen()
    ABC=PolynomialRing(E,['A','B','C']);A,B,C=ABC.gens()
    for parent_index in sorted({0,len(states)//2,len(states)-1}):
        R=states[parent_index]
        values=[[sum(((U(c[0])+U(c[1])*w)*pi**k for k,c in enumerate(series)),E(0)) for series in axis] for axis in R]
        forms=[sum(ABC(values[j][i])*[A,B,C][j] for j in range(3)) for i in range(6)]
        restricted=f(*forms)
        monomials=sorted({tuple(sorted((i,j,k))) for i in range(3) for j in range(3) for k in range(3)})
        rhs=[]
        for mono in monomials:
            ex=[mono.count(i) for i in range(3)]
            residual=restricted[tuple(ex)]
            normalized=residual/pi**(N-1)
            assert all(c.denominator()%2 for q in normalized.list() for c in q.list())
            c0=normalized.list()[0]
            cc=c0.list()+[QQ(0)]*2
            digit=sum(K(int(c.numerator()%2))*wk**j for j,c in enumerate(cc[:2]))
            rhs.append(-digit)
        stored=last['failed_parents'][parent_index]
        assert stored['parent_index']==parent_index
        assert vector(K,rhs)==vector(K,[K(x) for x in stored['obstruction_digit']])
        assert J.augment(matrix(K,10,1,rhs)).rank()==9
        checks.append({'row':row_index,'e':e,'u':u,'v':v,'parent':parent_index,'N':N,'full10coefficient_obstruction_reconstructed':True})
result={'schema':'Theory374GF4FreshSelectedBoundaryReconstruction-v1','status':'PASS',
        'method':'Exact direct literal-cubic substitution in relative number field Q(w)[pi], followed by pi-adic coefficient reduction; no submitted carry-evaluator called.',
        'selected_final_parents':checks,'selected_parent_count':len(checks),'rows_covered':10,
        'independent_replay_scope':'Three selected final parents per ring; complete tree exhaustiveness separately inspected from the affine-kernel enumeration code and lossless graph.',
        'global_plane_classification_claimed':False,'automatic_promotions':0}
(OUT/'gf4-selected-boundary-reconstruction-v1.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':'PASS','selected_final_parents':len(checks),'rings':10}))
