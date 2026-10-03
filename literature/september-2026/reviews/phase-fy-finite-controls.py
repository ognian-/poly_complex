"""Finite guard fixtures; no analytic theorem certification."""
from fractions import Fraction as F
import json
def mul(a,b):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def sub(a,b):
    return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]
def main():
    out=[]
    u=[[0,1],[1,0]];t=[[1,0],[0,0]];f=[[1],[0]]
    assert mul(u,mul(t,mul(u,f)))!=mul(u,mul(t,f))
    out.append({"control":"Haar conjugation keeps inverse action on test vector","incorrect_drop_changes_result":True})
    cliques=[{0,1},{0,2}]
    assert cliques[0]&cliques[1]=={0} and set.intersection(cliques[1])=={0,2}
    out.append({"control":"singleton replacement intersection includes replacement route","intersection":[0,2],"old_minus_removed":[0]})
    b=[F(1),F(2),F(3),F(2),F(1)]
    increments=[b[i]-b[i-1] for i in range(1,len(b))]
    assert increments[:2]==[1,1] and all(x<0 for x in increments[2:])
    out.append({"control":"Abel weights can rise first","increments":[str(x) for x in increments],"blanket_decreasing":False})
    assert 16**3*40**2<=2**24 and 16**4*40**2>2**24
    out.append({"control":"similarity factor arithmetic","intended":16**3*40**2,"extra_factor":16**4*40**2,"budget":2**24,"stronger_2_20_not_implied":16**3*40**2>2**20})
    k=F(1,10);gamma=F(99,100)
    c=4-(6+36/gamma)*k
    assert k<F(1,5) and c<0
    out.append({"control":"fourth-moment absorption","K2":str(k),"gamma":str(gamma),"coefficient":str(c),"stated_guard_not_sufficient":True,"best_displayed_threshold":str(F(2,21))})
    # On a Bernoulli path W0=0,W1=+-1, future test W1 defeats martingale testing.
    assert sum(v*v for v in [-1,1])//2==1
    out.append({"control":"martingale past-history guard","future_test_expectation":1,"past_constant_expectation":0})
    # Multiplication by sqrt(2) and sqrt(3) on the four-vector compositum basis.
    a=[[0,2,0,0],[1,0,0,0],[0,0,0,2],[0,0,1,0]]
    d=[[0,0,3,0],[0,0,0,3],[1,0,0,0],[0,1,0,0]]
    assert mul(a,a)==[[2 if i==j else 0 for j in range(4)] for i in range(4)]
    assert mul(d,d)==[[3 if i==j else 0 for j in range(4)] for i in range(4)]
    assert mul(a,d)==mul(d,a)
    v=[[1],[0],[0],[0]]
    assert [mul(m,v) for m in [a,d,mul(a,d)]]==[[[0],[1],[0],[0]],[[0],[0],[1],[0]],[[0],[0],[0],[1]]]
    out.append({"control":"joint field degree differs from individual degree","individual_degrees":[2,2],"joint_basis_degree":4})
    # Exact cancellation needs the actual coefficient, not a generic upper bound.
    assert 2-2==0 and 2-3!=0
    out.append({"control":"time-squared backward weight","weight_exponent":2,"leading_coefficient":2,"generic_3_leaves_residual":-1})
    out.append({"control":"rotation cannot be erased from a labelled grid","unrotated_first_angle":0,"halfturn_rotated_first_angle":"pi","labelled_values":[1,-1],"conclusion":"No uniform quadrature claim made"})
    print(json.dumps({"schema":"SeptemberFiniteGuardControls-v1","phase":"PhaseFY","controls":out,"authority":"exact finite fixtures only","automatic_promotions":0,"native_checker_calls":0},indent=2))
if __name__=="__main__":main()

