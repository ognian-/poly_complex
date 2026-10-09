"""Exact finite filtered Q-module compilation, quotient descent, and HPL.

Matrices act on columns. Filtration grades and cochain degrees are distinct.
The receiver checks supplied finite data; no formal/analytic completion or
native proof-system filtration is inferred. See theory262-filtered.md.
"""
from __future__ import annotations
import argparse
from copy import deepcopy
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

BASELINE = "a2a15ffcd221b500a7f80146a6ccfe6a7800609e"
ROOT = Path(__file__).resolve().parents[1]
MAX_DIM = 96
MAX_GRADE = 64


class GuardError(ValueError):
    def __init__(self, message, witness=None):
        super().__init__(message)
        self.witness = witness


def require(test, message, witness=None):
    if not test:
        raise GuardError(message, witness)


def scalar(x):
    if type(x) is int or isinstance(x, F):
        return F(x)
    if isinstance(x,str):
        bits=x.split('/')
        if len(bits) in (1,2) and all(b and b.lstrip('+-').isdigit() for b in bits):
            try:
                return F(x)
            except (ValueError,ZeroDivisionError) as err:
                raise GuardError('malformed exact rational string') from err
    raise GuardError('exact rational entries required; floats and booleans rejected')


def matrix(x, rows=None, cols=None):
    require(isinstance(x,list) and all(isinstance(r,list) for r in x),'matrix must be a list of rows')
    n=len(x[0]) if x else (cols or 0)
    require(all(len(r)==n for r in x),'ragged matrix')
    require(rows is None or len(x)==rows,'matrix row dimension')
    require(cols is None or n==cols,'matrix column dimension')
    require(len(x)<=MAX_DIM and n<=MAX_DIM,'finite matrix dimension cap')
    return [[scalar(v) for v in r] for r in x]


def zero(m,n): return [[F(0) for _ in range(n)] for _ in range(m)]
def eye(n): return [[F(i==j) for j in range(n)] for i in range(n)]
def neg(a): return [[-x for x in r] for r in a]
def add(a,b):
    require(len(a)==len(b) and all(len(x)==len(y) for x,y in zip(a,b)),'addition dimensions')
    return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]
def sub(a,b): return add(a,neg(b))
def iszero(a): return not any(v for r in a for v in r)
def mul(a,b):
    m,k=len(a),len(b); n=len(b[0]) if b else 0
    require(all(len(r)==k for r in a),'multiplication dimensions')
    out=zero(m,n)
    for i,row in enumerate(a):
        for j,c in enumerate(row):
            if c:
                for l,d in enumerate(b[j]):
                    if d: out[i][l]+=c*d
    return out


def inverse(a):
    """Independent exact Gauss-Jordan comparator, not the SPC iteration."""
    n=len(a); require(all(len(r)==n for r in a),'square inverse')
    v=[list(r)+s for r,s in zip(a,eye(n))]
    for j in range(n):
        k=next((k for k in range(j,n) if v[k][j]),None)
        require(k is not None,'singular independent linear system')
        v[j],v[k]=v[k],v[j]
        q=v[j][j];v[j]=[x/q for x in v[j]]
        for k in range(n):
            if k!=j and v[k][j]:
                q=v[k][j];v[k]=[x-q*y for x,y in zip(v[k],v[j])]
    return [r[n:] for r in v]


def wire(x):
    if isinstance(x,F): return str(x)
    if isinstance(x,dict): return {k:wire(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)): return [wire(v) for v in x]
    return x


def digest(x):
    return hashlib.sha256(json.dumps(wire(x),sort_keys=True,separators=(',',':')).encode()).hexdigest()


def grades(x,n):
    require(isinstance(x,list) and len(x)==n and all(type(g) is int and 0<=g<=MAX_GRADE for g in x),'explicit nonnegative integer basis grades required')
    return x


def gain(a, source, target):
    vals=[target[i]-source[j] for i,r in enumerate(a) for j,v in enumerate(r) if v]
    return min(vals) if vals else None


def at_least(a, source, target, amount, label):
    g=gain(a,source,target)
    require(g is None or g>=amount,label+' filtration gain failed',
            {'requested':amount,'actual':g})
    return g


def homogeneous(a,source,target,degree,label):
    require(all(not v or target[i]==source[j]+degree for i,r in enumerate(a) for j,v in enumerate(r)),label+' cochain degree failed')


def valuation(a,g,ceiling):
    return min((g[i] for i,r in enumerate(a) if any(r)),default=ceiling)


class History:
    """Lossless linear-expression DAG; parallel ordered operator words survive."""
    def __init__(self,operators): self.operators=operators;self.nodes=[]
    def literal(self,label,value):
        self.nodes.append({'op':'literal','label':label,'value':wire(value)})
        return len(self.nodes)-1
    def apply(self,name,node):
        self.nodes.append({'op':'apply','operator':name,'input':node});return len(self.nodes)-1
    def plus(self,left,right):
        self.nodes.append({'op':'add','inputs':[left,right]});return len(self.nodes)-1
    def solve_horizontal(self,node,m):
        result=node; power=node
        for _ in range(1,m):
            power=self.apply('D0',power);result=self.plus(result,power)
        return result
    def packet(self,output,iterations):
        return {'operators':wire(self.operators),'nodes':self.nodes,'output':output,
                'iteration_outputs':iterations,'ordering':'outermost operator first; no word or origin merging'}


def replay_history(history):
    operators={k:matrix(v) for k,v in history['operators'].items()}; values=[]
    for idx,node in enumerate(history['nodes']):
        if node['op']=='literal': value=matrix(node['value'])
        elif node['op']=='apply':
            require(type(node['input']) is int and 0<=node['input']<idx,'history is not a finite forward DAG')
            value=mul(operators[node['operator']],values[node['input']])
        elif node['op']=='add':
            a,b=node['inputs'];require(type(a) is int and type(b) is int and 0<=a<idx and 0<=b<idx,'history dependency order')
            value=add(values[a],values[b])
        else: raise GuardError('unknown history node')
        values.append(value)
    require(type(history['output']) is int and 0<=history['output']<len(values),'history output')
    return values[history['output']]


def expand_history(history,cap=10000):
    """Recover every distributive word, including zero/cancelling terms.

    The cap is an expansion budget, not a licence to discard paths silently.
    The DAG remains the full expansion certificate if this budget is exceeded.
    """
    require(type(cap) is int and 1<=cap<=100000,'word expansion cap')
    nodes=history['nodes'];output=history['output']
    require(type(output) is int and 0<=output<len(nodes),'history output')
    # Discover only the output's dependencies, without Python call-stack use.
    # A long valid horizontal/return history must meet the explicit expansion
    # budget, not an accidental interpreter recursion limit.
    needed=set();pending=[output]
    while pending:
        k=pending.pop()
        if k in needed:continue
        needed.add(k);node=nodes[k]
        if node['op']=='literal':deps=[]
        elif node['op']=='apply':deps=[node['input']]
        elif node['op']=='add':
            deps=node['inputs'];require(isinstance(deps,list) and len(deps)==2,'binary history addition')
        else:raise GuardError('unknown history node')
        require(all(type(j) is int and 0<=j<k for j in deps),'history is not a finite forward DAG')
        pending.extend(deps)
    cache={}
    for k in sorted(needed):
        node=nodes[k]
        if node['op']=='literal':out=[{'origin':node['label'],'word':[],'value':node['value']}]
        elif node['op']=='apply':
            out=[{**r,'word':[node['operator']]+r['word']} for r in cache[node['input']]]
        else:
            a,b=node['inputs']
            require(len(cache[a])+len(cache[b])<=cap,'ordered expansion budget exhausted; full DAG retained')
            out=cache[a]+cache[b]
        require(len(out)<=cap,'ordered expansion budget exhausted; full DAG retained')
        cache[k]=out
    return cache[output]


LINEAR_FIELDS={'object_id','coefficient','grades','horizontal','return','rhs','seed','nilpotence_bound','gain','target_grade'}


def compile_linear(packet):
    require(isinstance(packet,dict) and set(packet)==LINEAR_FIELDS,'exact filtered linear packet fields required')
    require(packet['coefficient']=='Q' and isinstance(packet['object_id'],str) and bool(packet['object_id']),'named exact Q-module required')
    n=len(packet['grades']);require(1<=n<=MAX_DIM,'finite nonempty module dimension cap')
    g=grades(packet['grades'],n)
    d=matrix(packet['horizontal'],n,n);r=matrix(packet['return'],n,n)
    b=matrix(packet['rhs'],n); cols=len(b[0]);require(cols>=1,'at least one right-hand side')
    seed=matrix(packet['seed'],n,cols)
    m=packet['nilpotence_bound'];delta=packet['gain'];target=packet['target_grade']
    require(type(m) is int and 1<=m<=n+1,'nilpotence bound')
    require(type(delta) is int and 1<=delta<=MAX_GRADE,'uniform positive integer return gain required')
    require(type(target) is int and 0<=target<=MAX_GRADE,'target grade cap')
    at_least(d,g,g,0,'horizontal');return_gain=at_least(r,g,g,delta,'return')
    s=zero(n,n);power=eye(n)
    for _ in range(m): s=add(s,power);power=mul(d,power)
    require(iszero(power),'horizontal block is not nilpotent; local solver missing')
    require(mul(sub(eye(n),d),s)==eye(n)==mul(s,sub(eye(n),d)),'horizontal inverse identity')
    linear=mul(s,r);at_least(linear,g,g,delta,'solved return')
    initial=sub(mul(s,add(b,mul(r,seed))),seed)
    r0=valuation(initial,g,max(g)+1)
    depth=max(0,(target-r0+delta-1)//delta)
    keep=[i for i in range(n) if g[i]<target]
    da=[[d[i][j] for j in keep] for i in keep]
    ra=[[r[i][j] for j in keep] for i in keep]
    sa=[[s[i][j] for j in keep] for i in keep]
    ba=[b[i] for i in keep];x=[seed[i] for i in keep]
    history=History({'D0':da,'R':ra});bn=history.literal('rhs',ba);xn=history.literal('seed',x)
    iter_nodes=[xn]; iterates=[wire(x)]
    for _ in range(depth):
        xn=history.solve_horizontal(history.plus(bn,history.apply('R',xn)),m)
        x=mul(sa,add(ba,mul(ra,x))) if keep else []
        iter_nodes.append(xn);iterates.append(wire(x))
    receipt=history.packet(xn,iter_nodes)
    require(replay_history(receipt)==x,'history reconstruction failed')
    representative=zero(n,cols)
    for i,row in zip(keep,x): representative[i]=list(row)
    residual=sub(sub(sub(representative,b),mul(d,representative)),mul(r,representative))
    require(all(not any(residual[i]) for i in keep),'finite quotient residual nonzero')
    # Independent ordinary rational solve on the effective quotient.
    direct=mul(inverse(sub(sub(eye(len(keep)),da),ra)),ba) if keep else []
    require(direct==x,'independent quotient linear solve disagrees')
    return wire({'schema':'FilteredSPC262-linear-v1','object_id':packet['object_id'],
        'input':deepcopy(packet),'input_digest':digest(packet),'horizontal_inverse':s,
        'actual_return_gain':return_gain,'starting_increment_grade':r0,'depth_bound':depth,
        'effective_quotient':{'retained_basis_indices':keep,'dimension':len(keep),'coefficient':'Q','target_grade':target},
        'quotient_value':x,'representative':representative,'original_equation_residual':residual,
        'residual_in_target_filtration':True,'iteration_values':iterates,'history':receipt,
        'history_digest':digest(receipt),'independent_linear_solve_equal':True,
        'unique_in_target_quotient':True,'formal_completion_claim':False,'analytic_convergence_claim':False,
        'automatic_promotions':0,'authority':'exact supplied finite Q-module certificate; general proof separate'})


def verify_linear(packet,certificate):
    require(compile_linear(packet)==certificate,'stale, forged or differently bound filtered certificate')
    return True


def quotient_transport(packet):
    fields={'source','quotient_object_id','quotient_grades','projection','section'}
    require(isinstance(packet,dict) and set(packet)==fields,'exact filtered quotient transport fields required')
    source=packet['source']; source_result=compile_linear(source)
    n=len(source['grades']);g=source['grades'];m=len(packet['quotient_grades'])
    require(1<=m<=n,'nonempty quotient dimension')
    yg=grades(packet['quotient_grades'],m)
    q=matrix(packet['projection'],m,n);j=matrix(packet['section'],n,m)
    require(mul(q,j)==eye(m),'quotient projection must have supplied right inverse')
    at_least(q,g,yg,0,'quotient projection');at_least(j,yg,g,0,'quotient section')
    kernel_projection=sub(eye(n),mul(j,q)); induced={}
    for key in ('horizontal','return'):
        a=matrix(source[key],n,n);bar=mul(mul(q,a),j)
        defect=sub(mul(q,a),mul(bar,q))
        if not iszero(defect):
            col=next(k for k in range(n) if any(defect[i][k] for i in range(m)))
            vector=[[kernel_projection[i][col]] for i in range(n)]
            raise GuardError(key+' does not preserve quotient kernel',wire({
                'kernel_vector':vector,'projection_of_vector':mul(q,vector),
                'projection_after_operator':mul(q,mul(a,vector)),'operator':key}))
        induced[key]=bar
    target={**source,'object_id':packet['quotient_object_id'],'grades':yg,
            **induced,'rhs':mul(q,matrix(source['rhs'])),'seed':mul(q,matrix(source['seed']))}
    # Nilpotence is inherited, but its user-facing numeric bound may exceed
    # the smaller dimension. Use the dimension bound for a nilpotent matrix.
    target['nilpotence_bound']=m
    target=wire(target); target_result=compile_linear(target)
    transported=mul(q,matrix(source_result['representative']))
    difference=sub(transported,matrix(target_result['representative']))
    require(all(not any(row) or yg[i]>=source['target_grade'] for i,row in enumerate(difference)),'quotient compilation naturality failed')
    return wire({'schema':'FilteredSPC262-quotient-v1','input':packet,'input_digest':digest(packet),
        'source_certificate':source_result,'quotient_certificate':target_result,
        'induced_operators':induced,'kernel_projection':kernel_projection,
        'kernel_stability_verified':True,'strict_filtered_surjection_verified':True,
        'transport_difference':difference,'transport_difference_in_target_filtration':True,
        'history_policy':'both ordered expression DAGs retained; quotient equality does not merge source words',
        'automatic_promotions':0})


HPL_FIELDS={'object_id','coefficient','grades','degrees','H_grades','H_degrees','d','delta','i','p','h','gain'}


def transfer_hpl(packet):
    require(isinstance(packet,dict) and set(packet)==HPL_FIELDS,'exact finite HPL fields required')
    require(packet['coefficient']=='Q' and isinstance(packet['object_id'],str) and packet['object_id'],'named Q cochain receiver required')
    n=len(packet['grades']);m=len(packet['H_grades'])
    require(1<=n<=MAX_DIM and 1<=m<=MAX_DIM,'HPL dimensions')
    g=grades(packet['grades'],n);hg=grades(packet['H_grades'],m)
    cg=packet['degrees'];hd=packet['H_degrees']
    require(isinstance(cg,list) and len(cg)==n and isinstance(hd,list) and len(hd)==m and all(type(x) is int for x in cg+hd),'cochain degrees required')
    d=matrix(packet['d'],n,n);delta=matrix(packet['delta'],n,n)
    i=matrix(packet['i'],n,m);p=matrix(packet['p'],m,n);h=matrix(packet['h'],n,n)
    for a,src,tgt,k,name in ((d,cg,cg,1,'d'),(delta,cg,cg,1,'delta'),(h,cg,cg,-1,'h'),(i,hd,cg,0,'i'),(p,cg,hd,0,'p')):
        homogeneous(a,src,tgt,k,name)
    for a,src,tgt,name in ((d,g,g,'d'),(delta,g,g,'delta'),(h,g,g,'h'),(i,hg,g,'i'),(p,g,hg,'p')):
        at_least(a,src,tgt,0,name)
    require(iszero(mul(d,d)),'base differential square is nonzero')
    require(iszero(mul(d,i)) and iszero(mul(p,d)),'base H has zero differential; i,p must be cochain maps')
    require(mul(p,i)==eye(m),'base pi identity')
    require(add(mul(d,h),mul(h,d))==sub(eye(n),mul(i,p)),'base contraction identity')
    require(iszero(mul(h,h)) and iszero(mul(h,i)) and iszero(mul(p,h)),'normalized contraction side conditions')
    D=add(d,delta);square=mul(D,D)
    require(iszero(square),'perturbed differential square is nonzero',wire({'D_squared':square}))
    amount=packet['gain'];require(type(amount) is int and amount>=1,'positive HPL return gain')
    at_least(mul(h,delta),g,g,amount,'h delta');at_least(mul(delta,h),g,g,amount,'delta h')
    A=max(g)+1;require(A<=MAX_GRADE,'HPL precision cap')
    base={'object_id':packet['object_id'],'coefficient':'Q','grades':g,'horizontal':zero(n,n),
          'rhs':eye(n),'seed':zero(n,n),'nilpotence_bound':1,'gain':amount,'target_grade':A}
    left=compile_linear(wire({**base,'return':neg(mul(h,delta))}))
    right=compile_linear(wire({**base,'return':neg(mul(delta,h))}))
    Uinv=matrix(left['representative']);Vinv=matrix(right['representative'])
    I=mul(Uinv,i);P=mul(p,Vinv);H=mul(Uinv,h);q=mul(mul(p,delta),I)
    checks={'square_zero':iszero(mul(q,q)),
            'inclusion_chain':mul(D,I)==mul(I,q),'projection_chain':mul(P,D)==mul(q,P),
            'retraction':mul(P,I)==eye(m),'homotopy':add(mul(D,H),mul(H,D))==sub(eye(n),mul(I,P)),
            'H_I_zero':iszero(mul(H,I)),'P_H_zero':iszero(mul(P,H)),'H_squared_zero':iszero(mul(H,H)),
            'two_resolvent_homotopies_equal':H==mul(h,Vinv)}
    require(all(checks.values()),'corrected HPL identities failed',checks)
    return wire({'schema':'FilteredSPC262-HPL-v1','object_id':packet['object_id'],
        'input_digest':digest(packet),'D':D,'d_H':q,'I':I,'P':P,'H':H,'checks':checks,
        'left_return_certificate':left,'right_return_certificate':right,
        'automatic_promotions':0,'formal_completion_claim':False,
        'authority':'exact finite supplied normalized Q-contraction and perturbation; no automatic native realization'})


def polynomial_lift(coefficients,A):
    """Coefficientwise Q[t]/t^A matrix, grade-major ordering."""
    m=len(coefficients[0]);n=len(coefficients[0][0]);out=zero(A*m,A*n)
    for power,mat in enumerate(coefficients):
        for t in range(A-power):
            for i,row in enumerate(mat):
                for j,v in enumerate(row): out[(t+power)*m+i][t*n+j]=F(v)
    return out


def three_term_input(A):
    require(type(A) is int and 1<=A<=8,'three-term precision bound 1..8')
    n=8; hs=[0,2,3,6];coh=[0,0,1,1,1,1,2,2];hcoh=[0,1,1,2]
    d=zero(n,n);d[4][1]=d[7][5]=F(1)
    h=zero(n,n);h[1][4]=h[5][7]=F(1)
    i=zero(n,4)
    for j,k in enumerate(hs):i[k][j]=F(1)
    p=[list(row) for row in zip(*i)]
    reduced=zero(4,4);reduced[1][0]=reduced[2][0]=reduced[3][1]=F(1);reduced[3][2]=F(-1)
    N=zero(n,n)
    for row,col,val in ((1,0,1),(0,1,1),(4,2,1),(2,4,1),(5,3,1),(3,5,1),(3,2,1),(7,6,1),(6,7,2)):
        N[row][col]=F(val)
    dl=polynomial_lift([d],A);hl=polynomial_lift([h],A)
    il=polynomial_lift([i],A);pl=polynomial_lift([p],A)
    U=polynomial_lift([eye(n),N],A);Uinv=inverse(U)
    qref=polynomial_lift([zero(4,4),reduced],A)
    E=polynomial_lift([d,add(d,mul(mul(i,reduced),p))],A)
    D=mul(mul(U,E),Uinv);delta=sub(D,dl)
    hE=polynomial_lift([[[(-1)**k*v for v in row] for row in h] for k in range(A)],A)
    ref={'I':mul(U,il),'P':mul(pl,Uinv),'H':mul(mul(U,hE),Uinv),'d_H':qref,'U':U,'E':E}
    packet={'object_id':f'three-term-Q[t]/t^{A}','coefficient':'Q','grades':[k for k in range(A) for _ in range(n)],
            'degrees':coh*A,'H_grades':[k for k in range(A) for _ in range(4)],'H_degrees':hcoh*A,
            'd':dl,'delta':delta,'i':il,'p':pl,'h':hl,'gain':1}
    return wire(packet),ref


def three_term_pilot(A):
    packet,ref=three_term_input(A);result=transfer_hpl(packet)
    D=matrix(result['D']);I=matrix(result['I']);q=matrix(result['d_H'])
    R=ref;J=mul(R['P'],I);Jinv=inverse(J)
    require(mul(J,q)==mul(R['d_H'],J),'independent reduced gauge chain comparison')
    require(q==mul(mul(Jinv,R['d_H']),J),'independent conjugated differential comparison')
    require(mul(D,R['I'])==mul(R['I'],R['d_H']),'reference inclusion')
    require(mul(R['P'],D)==mul(R['d_H'],R['P']),'reference projection')
    require(add(mul(D,R['H']),mul(R['H'],D))==sub(eye(len(D)),mul(R['I'],R['P'])),'reference contraction')
    homotopy=mul(R['H'],I)
    require(sub(I,mul(R['I'],J))==add(mul(D,homotopy),mul(homotopy,q)),'comparison homotopy')
    delta=matrix(packet['delta']);d=matrix(packet['d']);sq=mul(delta,delta)
    mixed=add(mul(d,delta),mul(delta,d))
    require(add(sq,mixed)==zero(len(d),len(d)),'actual three-term square cancellation')
    if A>=3:require(not iszero(sq),'three-term pilot accidentally reduced to vacuous square compatibility')
    return wire({'schema':'FilteredSPC262-three-term-v1','precision':A,'transfer':result,
        'independent_reference':R,'comparison_gauge':J,'comparison_homotopy':homotopy,
        'independent_comparison_equal':True,'delta_squared':sq,'d_delta_plus_delta_d':mixed,
        'nontrivial_square_cancellation':not iszero(sq),'automatic_promotions':0})


def roos_pilot():
    # A genuine three-term stage complex: a->b, c->d, and retained u.
    n=5;coh=[0,1,1,2,0];d=zero(n,n);d[1][0]=d[3][2]=F(1)
    s=zero(n,n);s[0][1]=s[2][3]=F(1)
    f=zero(n,n);f[1][2]=F(1)  # c maps to b; s f s maps d to a.
    i=zero(n,1);i[4][0]=F(1);p=[list(row) for row in zip(*i)]
    def block(a,b,c,e):return [r+t for r,t in zip(a,b)]+[r+t for r,t in zip(c,e)]
    z=zero(n,n);D0=block(d,z,z,neg(d));delta=block(z,z,sub(eye(n),f),z)
    I0=block(i,zero(n,1),zero(n,1),i);P0=block(p,zero(1,n),zero(1,n),p)
    H0=block(s,z,z,neg(s))
    packet=wire({'object_id':'two-column-Roos-on-three-term-stage','coefficient':'Q',
        'grades':[0]*n+[1]*n,'degrees':coh+[k+1 for k in coh],'H_grades':[0,1],'H_degrees':[0,1],
        'd':D0,'delta':delta,'i':I0,'p':P0,'h':H0,'gain':1})
    result=transfer_hpl(packet);expected=block(s,z,neg(mul(mul(s,f),s)),neg(s))
    require(matrix(result['H'])==expected and not iszero(mul(mul(s,f),s)),'Roos degree-minus-two correction')
    D=matrix(result['D']);omitted=sub(add(mul(D,H0),mul(H0,D)),sub(eye(2*n),mul(matrix(result['I']),matrix(result['P']))))
    require(not iszero(omitted),'omitted Roos correction should fail')
    return wire({'schema':'FilteredSPC262-Roos-bridge-v1','transfer':result,'expected_homotopy':expected,
        'omitted_correction_defect':omitted,'bridge_equal':True,'nonzero_degree_minus_two_correction':True,
        'countable_tower_claim':'only the separate componentwise theorem; this receiver is finite','automatic_promotions':0})


def construct(kind,payload):
    try:
        if kind=='filtered-spc':value=compile_linear(payload)
        elif kind=='filtered-quotient':value=quotient_transport(payload)
        elif kind=='filtered-hpl':value=transfer_hpl(payload)
        elif kind=='filtered-three-term':
            require(isinstance(payload,dict) and set(payload)=={'precision'},'exact precision field required')
            value=three_term_pilot(payload['precision'])
        elif kind=='filtered-roos':
            require(payload=={},'Roos pilot has fixed supplied data');value=roos_pilot()
        else:raise GuardError('unknown filtered constructor')
        return {'status':'constructed','value':value}
    except (GuardError,KeyError,TypeError,IndexError,ZeroDivisionError) as err:
        return {'status':'rejected','reason':str(err),'witness':wire(getattr(err,'witness',None)),
                'automatic_promotions':0}


def sample_linear():
    return {'object_id':'horizontal-return-six-basis','coefficient':'Q','grades':[0,0,1,1,2,2],
        'horizontal':[[0,0,0,0,0,0],[1,0,0,0,0,0],[0,0,0,0,0,0],[0,0,1,0,0,0],[0,0,0,0,0,0],[0,0,0,0,1,0]],
        'return':[[0,0,0,0,0,0],[0,0,0,0,0,0],[0,1,0,0,0,0],[0,0,0,0,0,0],[0,0,0,1,0,0],[0,0,0,0,0,0]],
        'rhs':[[1],[0],[0],[0],[0],[0]],'seed':[[0] for _ in range(6)],
        'nilpotence_bound':2,'gain':1,'target_grade':3}


def sample_quotient():
    source=sample_linear();n=6
    def block(a):return [row+[0]*n for row in a]+[[0]*n+row for row in a]
    source={**source,'object_id':'two-labelled-copies','grades':source['grades']*2,
        'horizontal':block(source['horizontal']),'return':block(source['return']),
        'rhs':source['rhs']+[[2*row[0]] for row in source['rhs']], 'seed':zero(12,1)}
    return wire({'source':source,'quotient_object_id':'sum-of-labelled-copies',
        'quotient_grades':[0,0,1,1,2,2],'projection':[row+row for row in eye(n)],
        'section':eye(n)+zero(n,n)})


def evidence():
    linear=compile_linear(sample_linear());roos=roos_pilot()
    quotient=quotient_transport(sample_quotient())
    three=[three_term_pilot(A) for A in (1,2,3,5)]
    bad_horizontal=sample_linear();bad_horizontal['horizontal'][0][0]=1
    bad_return=sample_linear();bad_return['return'][0][0]=1
    bad_kernel=sample_quotient();bad_kernel['source']['horizontal'][1][0]=2
    bad_square,_=three_term_input(3)
    bad_square['delta']=[[v if bad_square['grades'][i]-bad_square['grades'][j]<=1 else '0'
                         for j,v in enumerate(row)] for i,row in enumerate(bad_square['delta'])]
    hostiles={name:construct(kind,packet) for name,kind,packet in (
        ('unsolved-horizontal','filtered-spc',bad_horizontal),
        ('zero-return-gain','filtered-spc',bad_return),
        ('unstable-quotient-kernel','filtered-quotient',bad_kernel),
        ('omitted-three-term-compatibility','filtered-hpl',bad_square))}
    require(all(r['status']=='rejected' for r in hostiles.values()),'hostile accepted')
    refs=['AGENTS.md','theory249-filtered-spc.md','theory249-filtered-spc-agent.md',
          'theory252-filtered-hensel.md','theory253-filtered-spc.md','theory261-general-roos-transfer.md',
          'env-lean/EnvLean/FilteredSPC249.lean','env-lean/EnvLean/FilteredSPC252.lean','env-lean/EnvLean/FilteredSPC253.lean']
    prior='theory262-filtered.json'
    return {'schema':'Theory262-filtered-evidence-v2','baseline_commit':BASELINE,
        'revision':{'prior_receipt':prior,'prior_receipt_sha256':hashlib.sha256((ROOT/prior).read_bytes()).hexdigest(),
                    'change':'iterative ordered-history expansion replaces recursive traversal; explicit word budget now governs deep DAGs',
                    'reason':'concrete recursion-limit failure on an admitted20-basis,target64 history',
                    'strategy_changed':False,'mathematical_theorem_changed':False,
                    'chronology':'ancillary robustness repair after strategy freeze and before search execution'},
        'source_pins':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in refs},
        'code_pins':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in ('apoly/theory262_filtered.py','tests/test_theory262_filtered.py')},
        'argument_pin':hashlib.sha256((ROOT/'theory262-filtered.md').read_bytes()).hexdigest(),
        'linear':linear,'quotient_transport':quotient,'three_term':three,'Roos':roos,
        'hostile_controls':hostiles,'ordered_linear_expansion_terms':len(expand_history(linear['history'])),
        'automatic_promotions':0,
        'authority':'finite exact computational receipt; universal finite algebra theorem in companion note; no Lean claim'}


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--write',action='store_true');args=parser.parse_args()
    result=evidence()
    if args.write:
        from theory257_adjudication import install,json_data
        install('theory262-filtered-v2.json',json_data(result))
    print(json.dumps({'linear_depth':result['linear']['depth_bound'],
        'three_term_precisions':[r['precision'] for r in result['three_term']],
        'nontrivial_square_cancellations':[r['precision'] for r in result['three_term'] if r['nontrivial_square_cancellation']],
        'Roos_degree_minus_two':result['Roos']['nonzero_degree_minus_two_correction'],
        'automatic_promotions':0},indent=2))
