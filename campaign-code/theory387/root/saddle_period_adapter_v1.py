"""Source17252 sparse saddle mechanism on the actual Work2 period map."""
from fractions import Fraction
from pathlib import Path
import gzip
import json
import sys
from sage.all import QQ, matrix, vector

ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'apoly'))
import theory348_integral as C

def encode(M):return [[str(x) for x in row] for row in M.rows()]

def main():
    p=json.loads(gzip.decompress((ROOT/'campaign-code/theory386/integral-history/work2-metric-v1.json.gz').read_bytes()))['points'][0]
    U=matrix(QQ,[list(map(QQ,e['scaled_minimizer'])) for e in p['entire_sector_metric_minima']])
    original_weights=vector(QQ,[1+QQ(i%3)/5 for i in range(324)])
    j=(U.row(1)+2*U.row(13)-3*U.row(0)).pairwise_product(original_weights)
    cycles=[C.boundary(4,{v:1},C.COMPLETED) for v in range(81)]
    cycles += [C.coordinate_inclusion(3,{I:1}) for I in C.AXIS_SETS[3]]
    A=matrix(QQ,[[c.get(i,0) for i in range(324)] for c in cycles])
    ix=list(A.transpose().pivots());T=A.matrix_from_rows(ix)
    gauge=vector(QQ,[1]*81+[0]*4)
    assert A.rank()==84 and A.transpose()*gauge==0
    outputs=[]
    for denominator in [5,7]:
        weights=vector(QQ,[1+QQ(i%3)/denominator for i in range(324)])
        G=matrix.diagonal(QQ,[1/w**2 for w in weights]);Gi=matrix.diagonal(QQ,[w**2 for w in weights])
        S=T*Gi*T.transpose();lam=S.solve_right(T*j)
        y=vector(QQ,[0]*85)
        for k,index in enumerate(ix):y[index]=lam[k]
        covector=A.transpose()*y
        harmonic=Gi*covector
        x=j-harmonic
        assert G*x+A.transpose()*y==G*j and A*x==0
        assert A.transpose()*(y+17*gauge)==covector
        assert (x*G*harmonic)==0
        assert j*G*j==x*G*x+harmonic*G*harmonic
        wrong=A*(j-covector)
        assert wrong!=0
        outputs.append({'weight_denominator':denominator,'multiplier':list(map(str,y)),
            'period_covector':list(map(str,covector)),'metric_harmonic_vector':list(map(str,harmonic)),
            'period_zero_vector':list(map(str,x)),
            'covector_as_vector_hostile_nonzero_period_rows':[[i,str(q)] for i,q in enumerate(wrong) if q],
            'total_energy':str(j*G*j),'harmonic_energy':str(harmonic*G*harmonic),'vertical_energy':str(x*G*x),
            'source_saddle_residuals_zero':True,'multiplier_gauge_retained':True,
            'ordinary_vector_projector_requires_metric_inverse':True})
    out={'schema':'Theory387Work2SourceSaddleAdapter-v1','automatic_promotions':0,
        'source_mechanism':'sep26:2609.17252:v1:m2','source_anchor':'eq:saddlepointA / eq:saddlepointB and eq:psigma',
        'receiver':'Original324 cochain coordinates with all85 marked periods and the one redundant star relation',
        'input_combination':'r_1+2r_13-3r_0 from the fixed Theory386 d5 fibre',
        'period_matrix_rank':84,'multiplier_nullity':1,'cases':outputs,
        'new_metric_guard':'d7 is an explicitly changed metric on the same cochain vector, not a newly optimized minimax fibre.',
        'authority':'Exact source algebra reconstructed on actual receiver; no numerical solver convergence or electromagnetic theorem transferred.',
        'native_composable':False}
    Path(__file__).with_name('saddle-period-adapter-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,sort_keys=True).encode(),mtime=0))
    print(json.dumps({'cases':len(outputs),'all_saddle_and_gauge_checks':True,
        'wrong_variance_rejected_rows':[len(o['covector_as_vector_hostile_nonzero_period_rows']) for o in outputs]}),flush=True)

if __name__=='__main__':main()
