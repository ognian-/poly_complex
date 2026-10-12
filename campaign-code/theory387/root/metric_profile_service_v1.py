"""Bounded exact rational metric configurations; no geometric promotion."""
from fractions import Fraction
from hashlib import sha256
from math import factorial
from pathlib import Path
import argparse
import json
import re
import signal
from sage.all import QQ, matrix

MAX_BYTES=4_000_000
MAX_BITS=4096

def need(ok,message):
    if not ok:raise ValueError(message)

def rational(value):
    need(type(value) in (int,str), 'literal integer or rational string; no float/bool')
    if type(value) is str:
        need(len(value)<=2600 and re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',value) is not None,
             'canonical integer or numerator/positive-denominator')
    q=Fraction(value)
    need(max(abs(q.numerator).bit_length(),q.denominator.bit_length())<=MAX_BITS,'rational4096bit bound')
    return QQ(q.numerator)/q.denominator

def array(value,rows=None,cols=None):
    need(type(value) is list and value and all(type(r) is list for r in value),'nonempty rectangular array')
    n=len(value);m=len(value[0])
    need(m>0 and all(len(r)==m for r in value),'rectangular array')
    need(rows is None or n==rows,'row count');need(cols is None or m==cols,'column count')
    return matrix(QQ,[[rational(x) for x in row] for row in value])

def psd_rank(G,strict=False):
    """Exact symmetric elimination; zero diagonal with nonzero row rejects."""
    need(G.is_square() and G==G.transpose(),'symmetric Gram matrix')
    M=matrix(QQ,G);rank=0;pivots=[]
    while M.nrows():
        n=M.nrows()
        need(all(M[i,i]>=0 for i in range(n)),'Gram not positive semidefinite: negative diagonal after congruence')
        for i in range(n):
            need(M[i,i]!=0 or all(M[i,j]==0 for j in range(n)),
                 'Gram not positive semidefinite: zero norm has nonzero pairing')
        pivot=next((i for i in range(n) if M[i,i]>0),None)
        if pivot is None:break
        rank+=1;pivots.append(str(M[pivot,pivot]))
        remaining=[i for i in range(n) if i!=pivot]
        a=M[pivot,pivot]
        M=matrix(QQ,[[M[i,j]-M[i,pivot]*M[pivot,j]/a for j in remaining] for i in remaining])
    need(not strict or rank==G.nrows(),'metric must be positive definite')
    return rank,pivots

def encode(M):return [[str(q) for q in row] for row in M.rows()]

def profile(z):
    need(type(z) is dict,'exact input object')
    schema=z.get('schema')
    if schema=='ExactMetricPointsInput-v1':
        need(set(z)=={'schema','points','metric','simplices'},'exact point-input fields')
        U=array(z['points']);n,d=U.dimensions()
        need(2<=n<=32 and 1<=d<=324,'2..32points;1..324coordinates')
        metric=z['metric'];need(type(metric) is dict,'explicit metric object')
        if metric.get('kind')=='identity':
            need(set(metric)=={'kind'},'exact identity metric fields');B=U*U.transpose()
        elif metric.get('kind')=='diagonal':
            need(set(metric)=={'kind','diagonal'} and type(metric['diagonal']) is list and len(metric['diagonal'])==d,'exact diagonal metric')
            diagonal=[rational(q) for q in metric['diagonal']]
            need(all(q>0 for q in diagonal),'strictly positive diagonal metric')
            B=U*matrix.diagonal(QQ,diagonal)*U.transpose()
        elif metric.get('kind')=='matrix':
            need(set(metric)=={'kind','matrix'} and d<=32,'full metric dimension<=32')
            M=array(metric['matrix'],d,d);psd_rank(M,strict=True);B=U*M*U.transpose()
        else:raise ValueError('identity, diagonal or matrix metric kind')
        D=matrix(QQ,[[B[i,i]+B[j,j]-2*B[i,j] for j in range(n)] for i in range(n)])
        authority='Exact configuration in the explicitly supplied rational inner-product space.'
    elif schema=='ExactSquaredDistancesInput-v1':
        need(set(z)=={'schema','squared_distances','simplices'},'exact squared-distance fields')
        D=array(z['squared_distances']);n,d=D.dimensions()
        need(2<=n<=32 and d==n,'square distance matrix of2..32points')
        need(D==D.transpose() and all(D[i,i]==0 for i in range(n)),'symmetric squared distances with zero diagonal')
        need(all(q>=0 for q in D.list()),'nonnegative squared distances')
        authority='Positive Gram certifies a real Euclidean configuration up to isometry; rational Cartesian coordinates are not constructed.'
    else:raise ValueError('ExactMetricPointsInput-v1 or ExactSquaredDistancesInput-v1 required')
    G=matrix(QQ,[[(D[0,i]+D[0,j]-D[i,j])/2 for j in range(1,n)] for i in range(1,n)])
    rank,pivots=psd_rank(G)
    ss=z['simplices'];need(type(ss) is list and 1<=len(ss)<=256,'1..256declared simplices')
    volumes=[]
    for indices in ss:
        need(type(indices) is list and 2<=len(indices)<=min(27,n),'2..27vertices per simplex')
        need(all(type(i) is int and 0<=i<n for i in indices) and len(set(indices))==len(indices),'distinct literal vertex indices')
        k=len(indices)-1;b=indices[0];rest=indices[1:]
        g=matrix(QQ,[[(D[b,i]+D[b,j]-D[i,j])/2 for j in rest] for i in rest])
        C=matrix(QQ,k+2)
        for i in range(k+1):
            C[0,i+1]=C[i+1,0]=1
            for j in range(k+1):C[i+1,j+1]=D[indices[i],indices[j]]
        gd=g.det();cd=C.det();vol=gd/factorial(k)**2
        need(gd>=0 and vol==(-1)**(k+1)*cd/(2**k*factorial(k)**2),'independent Gram/Cayley identity')
        volumes.append({'vertices':indices,'dimension':k,'gram_determinant':str(gd),
            'cayley_menger_determinant':str(cd),'squared_volume':str(vol),'degenerate':gd==0})
    return {'schema':'ExactMetricProfile-v1','status':'checked','automatic_promotions':0,
        'point_count':n,'affine_rank':rank,'squared_distances':encode(D),'based_gram':encode(G),
        'positive_congruence_pivots':pivots,'simplices':volumes,'authority':authority,
        'orientation':'Distances and squared volumes do not determine orientation.',
        'receiver_boundary':'No native cell realization, integral-lattice equivalence, curved-cell volume, probability law, generator intertwiner or cycle-class map inferred.',
        'native_composable':False}

def no_duplicates(pairs):
    out={}
    for key,value in pairs:
        need(key not in out,'duplicate JSON key');out[key]=value
    return out

def main():
    p=argparse.ArgumentParser();p.add_argument('--input',required=True);args=p.parse_args()
    signal.signal(signal.SIGALRM,lambda *a:(_ for _ in ()).throw(TimeoutError('180second execution bound')))
    signal.alarm(180)
    try:
        raw=Path(args.input).read_bytes();need(len(raw)<=MAX_BYTES,'4MB input bound')
        z=json.loads(raw,object_pairs_hook=no_duplicates,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonfinite JSON')))
        result=profile(z);result['input_sha256']=sha256(raw).hexdigest()
        print(json.dumps(result,sort_keys=True))
    except (ValueError,TypeError,KeyError,IndexError,OSError,ZeroDivisionError,TimeoutError,RecursionError) as error:
        print(json.dumps({'status':'guard-rejected','reason':str(error),'automatic_promotions':0}));raise SystemExit(2)

if __name__=='__main__':main()
