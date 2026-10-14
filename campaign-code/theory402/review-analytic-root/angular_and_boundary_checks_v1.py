"""Independent numerical angular cross-check and exact pointwise hostiles."""
from pathlib import Path
from fractions import Fraction as F
import json
import mpmath as mp

D=Path(__file__).parent
ROOT=D.resolve().parents[2]
mp.mp.dps=90
def trace(A):return sum(A[i,i] for i in range(A.rows))
def logarithm(A):
    e,V=mp.eigsy(A)
    return V*mp.diag([mp.log(x) for x in e])*V.T
sig=mp.diag([mp.mpf(1)/18,mp.mpf(1)/9,mp.mpf(1)/6])
A=mp.matrix(sig)
pairs=[(0,1),(0,2),(1,2)]
for (i,j),num in zip(pairs,[209024142080186,243762201222295,304703436195960]):
    A[i,j]=A[j,i]=mp.mpf(num)/10**16
logs=logarithm(sig)
def quotient(M):
    logsM=logarithm(M)-logs
    diag=mp.diag([M[i,i]for i in range(3)])
    return trace((M-diag)*logsM)/trace(M*logsM)
rows=[]
for i,j in pairs:
    deriv=[]
    for digits in [18,24]:
        h=mp.mpf(10)**(-digits)
        def at(s):
            R=mp.eye(3);R[i,i]=R[j,j]=mp.cos(s);R[i,j]=-mp.sin(s);R[j,i]=mp.sin(s)
            return quotient(R*A*R.T)
        deriv.append((at(h)-at(-h))/(2*h))
    assert deriv[0]>0 and abs(deriv[0]-deriv[1])<mp.mpf('1e-32')
    rows.append(dict(pair=[i,j],central_difference=[mp.nstr(v,65)for v in deriv],
        authority='High-precision numerical independent check; rigorous authority is the reviewed algebraic interval and derivative proof'))

# The old finite examples avoid the endpoint. This new rational input exposes
# the pointwise distinction without disputing the source-law null-set result.
t1,t3=F(1,3),F(4,9)
u=10*t1**3-15*t1**4+6*t1**5
prefix_event=int(9*u)<4 and int(9*t3)>=4
pointwise_event=u<=F(4,9) and t3>F(4,9)
assert prefix_event and not pointwise_event

src=(ROOT/'campaign-code/theory402/root/source_machine_comparator_v1.py').read_text()
ns={'__file__':str(D/'angular_and_boundary_checks_v1.py')}
exec(compile(src[:src.index('rows=[]')],'read-only-original-machine-definitions','exec'),ns)
equal=ns['run'](36,36,accept='lt')
assert equal['decision']=='reject' and not equal['halted']
checks=[]
for a,b in [(31,44),(57,13),(37,37),(0,51),(42,0)]:
    row=ns['run'](a,b)
    assert row['decision']==('lt' if a<b else 'eq' if a==b else 'gt')
    checks.append(row)

out=dict(schema='Theory402IndependentAngularAndBoundaryReview-v1',
    automatic_promotions=0,angular_numeric_cross_checks=rows,
    boundary_hostile=dict(source_coordinates=[str(t1),str(t3)],forward_uniform=str(u),
      old_prefix_event=prefix_event,recorded_pointwise_event=pointwise_event,
      conclusion='Existing prefix observer agrees only almost surely with the recorded <= / > event; exact endpoint observer requires the stated polynomial comparisons.'),
    strict_machine_equality_hostile=equal,fresh_comparator_cases=checks,
    finite_machine_guard='The base comparator is correct. A strict-halting variant does not decide <= at equality; terminal transition rows must match the declared predicate.')
p=D/'angular-and-boundary-output-v1.json';assert not p.exists()
p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS3 independent angular checks,5 new finite comparators; two pointwise boundary qualifications frozen')
