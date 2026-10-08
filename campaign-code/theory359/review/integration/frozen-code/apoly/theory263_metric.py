"""Exact finite metric fold with its Lipschitz-graded tropical observers."""
from fractions import Fraction as Q
from theory258_constructors import require, GuardError

def matrix(d):
    require(type(d)is list and 1<=len(d)<=64 and all(type(r)is list and len(r)==len(d) for r in d),'finite square metric')
    require(all(type(x)in (int,str) for r in d for x in r),'exact rational distances')
    try:m=[[Q(x) for x in r] for r in d]
    except (ValueError,ZeroDivisionError):raise GuardError('invalid rational distance')
    n=len(m)
    require(all(m[i][i]==0 for i in range(n)),'metric diagonal')
    require(all(m[i][j]==m[j][i] and (i==j or m[i][j]>0) for i in range(n) for j in range(n)),'positive symmetric metric')
    require(all(m[i][j]<=m[i][k]+m[k][j] for i in range(n) for j in range(n) for k in range(n)),'triangle inequality')
    return m

def lip_grade(values,d):
    n=len(d);require(len(values)==n,'observer domain')
    return max([Q(0)]+[abs(Q(values[i])-Q(values[j]))/d[i][j] for i in range(n) for j in range(i)])

def fold(d,partition):
    m=matrix(d);n=len(m)
    require(type(partition)is list and len(partition)==n and all(type(x)is int and x>=0 for x in partition),'explicit quotient labels')
    require(max(partition)<n,'quotient label must be smaller than carrier size')
    k=max(partition)+1;require(set(partition)==set(range(k)),'surjective consecutive quotient labels')
    blocks=[[i for i in range(n) if partition[i]==a] for a in range(k)]
    w=[[min(m[i][j] for i in blocks[a] for j in blocks[b]) for b in range(k)] for a in range(k)]
    delta=[r[:] for r in w]
    for c in range(k):
        for a in range(k):
            for b in range(k):delta[a][b]=min(delta[a][b],delta[a][c]+delta[c][b])
    witnesses=[[delta[partition[i]][c] for i in range(n)] for c in range(k)]
    require(all(lip_grade(f,m)<=1 for f in witnesses),'quotient distance observers must pull back Lipschitz')
    recovered=[[max(abs(delta[a][c]-delta[b][c]) for c in range(k)) for b in range(k)] for a in range(k)]
    require(recovered==delta,'finite unit-ball distance reconstruction')
    residual=[[m[i][j]-delta[partition[i]][partition[j]] for j in range(n)] for i in range(n)]
    def wire(a):return [[str(x) for x in r] for r in a]
    return {'metric':wire(m),'partition':partition,'raw_between_fibres':wire(w),'quotient_metric':wire(delta),
      'triangle_repair':wire([[w[a][b]-delta[a][b] for b in range(k)] for a in range(k)]),
      'residual':wire(residual),'distance_observers':wire(witnesses),'unit_ball_reconstructs_quotient':True,
      'all_residuals_nonnegative':all(x>=0 for r in residual for x in r),
      'scope':'finite exact metric, maximal metric for a nonexpanding quotient; not a full congruence spectrum',
      'automatic_promotions':0}

def construct(p):
    require(type(p)is dict and set(p)=={'metric','partition'},'typed finite metric fold packet')
    return fold(p['metric'],p['partition'])

def fixture():
    x=[0,1,9,10]
    return {'metric':[[abs(a-b) for b in x] for a in x],'partition':[0,1,1,2]}

if __name__=='__main__':
    from theory257_adjudication import ROOT,file_sha,install,json_data
    r=construct(fixture())
    install('theory263-metric.json',json_data({'schema':'Theory263Metric-v1','native':r,
      'two_point_separator':{'same_unfiltered_function_semiring':'T^2','metrics':[1,2],
        'observer':[0,'3/2'],'Lipschitz_grades':['3/2','3/4']},
      'pins':{p:file_sha(ROOT/p) for p in ('apoly/theory263_metric.py','theory263-metric.md')},'automatic_promotions':0}))
