"""Stationary countable Roos transfer over Q[[t]], certified in Q[t,z].

z is the forward shift in the countable stage index, not a truncation.
The finite polynomial identities certify an all-stage formal-series client.
"""
from theory258_constructors import Matrix,Q,identity,zero,matrix,require,GuardError


class PolyMatrix:
    def __init__(self, rows, cols, coefficients=None):
        self.rows,self.cols=rows,cols
        self.c={k:v for k,v in (coefficients or {}).items() if v!=zero(rows,cols)}
        require(all(len(k)==2 and all(type(n)is int and n>=0 for n in k) and
                    (v.rows,v.cols)==(rows,cols) for k,v in self.c.items()),'polynomial shape')
    def __add__(self,b):
        require((self.rows,self.cols)==(b.rows,b.cols),'sum shape')
        return PolyMatrix(self.rows,self.cols,{k:self.c.get(k,zero(self.rows,self.cols))+b.c.get(k,zero(self.rows,self.cols)) for k in self.c.keys()|b.c.keys()})
    def __neg__(self):return PolyMatrix(self.rows,self.cols,{k:-v for k,v in self.c.items()})
    def __sub__(self,b):return self+-b
    def __mul__(self,b):
        require(self.cols==b.rows,'product shape')
        out={}
        for (t,z),a in self.c.items():
            for (u,w),v in b.c.items():
                k=(t+u,z+w);out[k]=out.get(k,zero(self.rows,b.cols))+a*v
        return PolyMatrix(self.rows,b.cols,out)
    def __eq__(self,b):return isinstance(b,PolyMatrix) and (self.rows,self.cols,self.c)==(b.rows,b.cols,b.c)
    def encoded(self):return {'shape':[self.rows,self.cols], 'coefficients':[{'t':t,'shift':z,'matrix':v.encoded()} for (t,z),v in sorted(self.c.items())]}


def constant(a):return PolyMatrix(a.rows,a.cols,{(0,0):a})
def zshift(a):return PolyMatrix(a.rows,a.cols,{(t,z+1):v for (t,z),v in a.c.items()})
def block(a,b,c,d):
    require(a.rows==b.rows and c.rows==d.rows and a.cols==c.cols and b.cols==d.cols,'block shapes')
    out={}
    for k in a.c.keys()|b.c.keys()|c.c.keys()|d.c.keys():
        aa=a.c.get(k,zero(a.rows,a.cols));bb=b.c.get(k,zero(b.rows,b.cols))
        cc=c.c.get(k,zero(c.rows,c.cols));dd=d.c.get(k,zero(d.rows,d.cols))
        out[k]=Matrix(a.rows+c.rows,a.cols+b.cols,tuple(x+y for x,y in zip(aa.data,bb.data))+tuple(x+y for x,y in zip(cc.data,dd.data)))
    return PolyMatrix(a.rows+c.rows,a.cols+b.cols,out)


def check_degree(a,source,target,degree):
    require(all(not a.data[i][j] or target[i]==source[j]+degree for i in range(a.rows) for j in range(a.cols)), 'cochain degree mismatch')


def construct(p):
    require(type(p)is dict and set(p)=={'coefficient','topology','degrees','harmonic_degrees','d','i','p','s','bond'},'complete stationary packet fields')
    require(p['coefficient']=='Q[[t]]' and p['topology']=='t-adic product','only declared complete formal-series product receiver')
    q,h=p['degrees'],p['harmonic_degrees'];n,k=len(q),len(h)
    require(1<=n<=16 and 1<=k<=16 and all(type(x)is int for x in q+h),'bounded integer graded basis')
    d,i,pr,s=(matrix(p[x],r,c) for x,r,c in [('d',n,n),('i',n,k),('p',k,n),('s',n,n)])
    for a,src,tgt,degree in [(d,q,q,1),(i,h,q,0),(pr,q,h,0),(s,q,q,-1)]:check_degree(a,src,tgt,degree)
    require(d*d==zero(n,n) and d*i==zero(n,k) and pr*d==zero(k,n),'stage chain equations')
    require(pr*i==identity(k) and identity(n)+-(i*pr)==d*s+s*d,'stage contraction')
    require(s*s==zero(n,n) and s*i==zero(n,k) and pr*s==zero(k,n),'normalized side conditions')
    require(type(p['bond'])is list and 1<=len(p['bond'])<=12,'finite polynomial bonding matrix required')
    f={}
    for j,raw in enumerate(p['bond']):
        a=matrix(raw,n,n);check_degree(a,q,q,0)
        require(d*a==a*d,'bond coefficient must be a chain map');f[(j,0)]=a
    F=zshift(PolyMatrix(n,n,f));d,i,pr,s=map(constant,(d,i,pr,s))
    N,H=constant(identity(n)),constant(identity(k));zz=PolyMatrix(n,n);zh=PolyMatrix(k,k)
    DC=block(d,zz,N-F,-d);DH=block(zh,zh,H-pr*F*i,zh)
    I=block(i,PolyMatrix(n,k),-s*F*i,i)
    P=block(pr,PolyMatrix(k,n),pr*F*s,pr)
    K=block(s,zz,-s*F*s,-s)
    expected=constant(identity(2*n))-I*P
    checks={'D_square':DC*DC==PolyMatrix(2*n,2*n),'I_chain':DC*I==I*DH,
      'P_chain':P*DC==DH*P,'PI':P*I==constant(identity(2*k)),
      'homotopy':DC*K+K*DC==expected,'KI':K*I==PolyMatrix(2*n,2*k),
      'PK':P*K==PolyMatrix(2*k,2*n),'K_square':K*K==PolyMatrix(2*n,2*n)}
    require(all(checks.values()),'polynomial Roos identity failed')
    bad=block(s,zz,zz,-s)
    return {'status':'constructed','checks':checks,'I':I.encoded(),'P':P.encoded(),'K':K.encoded(),
      'uncorrected_homotopy_defect':(DC*bad+bad*DC-expected).encoded(),
      'nonzero_correction':bool((s*F*s).c),'all_stage_identity':True,
      'complete_receiver':'product_n Q[[t]]^basis with uniform t-adic filtration',
      'truncation_compatible':True,'ordinary_limit_equivalence':False,
      'solid_realization_verified':False,'finite_prefix_inference':False,'automatic_promotions':0}


def fixture():
    n=5
    def m(entries):
        a=[[0]*n for _ in range(n)]
        for r,c,v in entries:a[r][c]=v
        return a
    d=m([(1,0,1),(4,2,1)]);s=m([(0,1,1),(2,4,1)])
    f=m([(0,0,2),(1,1,2),(2,2,3),(4,4,3),(3,3,5),(1,2,7),(1,3,11),(3,2,13)])
    return {'coefficient':'Q[[t]]','topology':'t-adic product','degrees':[0,1,1,1,2],
      'harmonic_degrees':[1],'d':d,'s':s,'i':[[0],[0],[0],[1],[0]],'p':[[0,0,0,1,0]],
      'bond':[m([(j,j,1) for j in range(5)]),f]}


if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('theory262-completed-roos.json',json_data(construct(fixture())))
