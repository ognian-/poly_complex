"""Exact ordered initialized-history moment decoder with marked time."""
import sys,json,math
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'campaign-code/theory367/higher-history'))
import initialized_reachability_v1 as H
C=H.C
def matrix(n):return [[Q((j+1)**(k+1)-j**(k+1),k+1)for j in range(n)]for k in range(n)]
def inverse(A):
    n=len(A);B=[row[:]+[Q(i==j)for j in range(n)]for i,row in enumerate(A)]
    det=Q(1)
    for i in range(n):
        k=next(k for k in range(i,n)if B[k][i]);
        if k!=i:B[i],B[k]=B[k],B[i];det=-det
        p=B[i][i];det*=p;B[i]=[x/p for x in B[i]]
        for j in range(n):
            if j!=i:
                p=B[j][i];B[j]=[x-p*y for x,y in zip(B[j],B[i])]
    return [row[n:]for row in B],det
def moments(word):return [sum(a*v for a,v in zip(row,word))for row in matrix(len(word))]
def decode(values):
    n=len(values)
    if not n:return []
    B,_=inverse(matrix(n));word=[sum(a*v for a,v in zip(row,values))for row in B]
    if any(x not in [1,2]for x in word):raise ValueError('moment history outside literal instruction alphabet')
    return ['i'+str(int(x)-1)for x in word]
def main():
    determinants=[]
    for n in range(1,17):
        _,det=inverse(matrix(n));wanted=math.prod(j-i for j in range(n)for i in range(j))
        assert det==wanted
        determinants.append(dict(N=n,determinant=str(det),Vandermonde_product=wanted))
    checks=0
    for n in range(10):
        for word in product([1,2],repeat=n):
            assert decode(moments(word))==['i'+str(x-1)for x in word];checks+=1
    replay=[]
    for word,lt,rt in [([0,0,0,1],1,0),([0,1,0],0,1),([1,0],1,1)]:
        trace=C.run(word,max_steps=200,left_work=lt,right_work=rt)
        _,tape=C.initial(word,lt,rt);initial=C.encode('Rq',tape,0,-3,len(word)+3)
        cert=H.certify(tuple(map(Q,trace['final_point'])),initial)
        codes=[int(x[1:])+1 for x in cert['ordered_history']];values=moments(codes)
        assert decode(values)==cert['ordered_history']
        replay.append(dict(initialized_reachability=cert,marked_clock_duration=len(codes),moment_values=list(map(str,values)),signature_clockword_values=[str(v/Q(math.factorial(k)))for k,v in enumerate(values)],recovered_order=decode(values)))
    # Four step words collide at the first two clock-word moments.
    a=[1,2,2,1];b=[2,1,1,2]
    assert moments(a)[:2]==moments(b)[:2] and moments(a)!=moments(b)
    result=dict(schema='Theory368MarkedClockHistoryMoments-v1',automatic_promotions=0,matrix_formula='M[k,j]=((j+1)^(k+1)-j^(k+1))/(k+1)',determinant_formula='prod_(0<=i<j<N)(j-i); each row polynomial has leading coefficient1',signature_relation='S^(0^k a)=M_k/k!, for tau(t)=t and dy_a=code_j dt on[j,j+1]',bounded_exact_decoding=dict(max_N=16,all_binary_word_checks=checks,determinants=determinants),actual_initialized_replays=replay,all_level_time_enriched_BV_injectivity='For equal horizon T, equal based x(0), and clock tau=t, all clock-word signatures determine every integral t^k dx_a. Polynomials are dense in C([0,T]), so these finite signed Borel measures are equal. Therefore the complete coordinate paths are equal. This is an independent moment proof, not automatic use of the tree-like quotient theorem.',hostiles={'unmarked_backtrack':'Scalar increments+1,-1 have total signature exp(e)exp(-e)=1, but ordered two-step history remains.','first_two_clock_moments_collision':{'first':a,'second':b,'equal_first_two':list(map(str,moments(a)[:2]))},'translation':'Signatures encode increments, so initial position must be retained separately.'},whole_affine_box_guard='Decode path histories pointwise with retained input point/tag and actual route; one signature sample is not an original cubical chain map.',unbounded_history_fixed_truncation_claimed=False,prescribed_force_or_numeric_PDE_observer_claimed=False,broad_original_parents_closed=False)
    (OUT/'clock-moments-receipt-v1.json').open('x').write(json.dumps(result,indent=2)+'\n');print('clock moment exact decoder',checks,'words; N1..16 determinant and3 actual initialized replays PASS')
if __name__=='__main__':main()
