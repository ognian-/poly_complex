"""Independent Sage/cyclotomic ideal and full Gram reconstruction."""
from itertools import combinations
from sage.all import QQ, CyclotomicField, PolynomialRing, matrix
from theory328_compiler import planes, gram, comparison
from theory257_adjudication import install,json_data


def run():
    K=CyclotomicField(3);z=K.gen();R=PolynomialRing(K,'x',6);xs=R.gens()
    hypersurface=sum(x**3 for x in xs)
    matrices=[]
    for pairs,phases in planes():
        rows=[];sub={}
        for (i,j),a in zip(pairs,phases):
            row=[K(0)]*6;row[i]=1;row[j]=z**a;rows.append(row)
            sub[xs[i]]=-z**a*xs[j]
        assert hypersurface.subs(sub)==0
        mat=matrix(K,rows);assert mat.rank()==3;matrices.append(mat)
    counts={i:0 for i in range(4)}
    for i,j in combinations(range(405),2):
        d=6-matrices[i].stack(matrices[j]).rank();counts[d]+=1
        assert gram()[i][j]==[0,1,-1,3][d],(i,j,d)
    G=matrix(QQ,gram());basis,_,det,_=comparison()
    assert G.rank()==21
    B=G.matrix_from_rows_and_columns(basis,basis)
    # Sage Integer and stdlib Fraction equality is not a valid mixed-library
    # comparison (Integer(27)==Fraction(27) is False in this Sage release).
    assert B.det()==QQ(det) and B.is_positive_definite()
    alpha=QQ(2)*G.row(0)-G.row(1)-G.row(2)
    assert (QQ(2)*alpha[0]-alpha[1]-alpha[2])==24
    result={'schema':'Theory328IndependentCompiler-v1','field':'Sage cyclotomic exact',
            'actual_ideal_containment_checks':405,'distinct_pair_ranks':405*404//2,'intersection_counts':counts,
            'Gram_rank':21,'basis_determinant':str(det),'primitive_square':24,
            'independent_from_phase_transport_and_greedy_inverse':True,'automatic_promotions':0}
    result['distinct_pair_ranks']=405*404//2
    install('theory328-independent-compiler.json',json_data(result))
    print('PASS independent',result['distinct_pair_ranks'],det,flush=True)


if __name__=='__main__':run()
