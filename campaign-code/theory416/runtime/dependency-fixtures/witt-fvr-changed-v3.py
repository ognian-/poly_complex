"""Finite, t-free q1 initial de Rham-Witt receivers at p=3, lengths1..4.

Source-dependent theorem boundary: polynomial decomposition, initial quotient,
and the normalized low-weight ideal argument are in derivations-v1.md.
The implementation derives bounded ideal relations and every operator matrix;
it does not purport to implement the full de Rham-Witt complex.
"""
from fractions import Fraction
from math import gcd
from collections import deque
P=3
LEVELS=range(1,5)
SOURCE_RING='F3[t,e]/(e^10)'
TARGET_RING='F3[t,d]/(d^27)'
SEEDS=[(1,1),(2,1),(2,2),(3,1),(3,2),(3,4),(3,5),(3,7),(3,8)]
MAX_COEFFICIENT=1000000
MAX_WORD=64

def basis(n,a):
    if n not in LEVELS or type(a)is not int or a<1:raise ValueError('invalid basis coordinates')
    weight=Fraction(a,3**(n-1));j,s=weight.numerator,0;den=weight.denominator
    while den>1:den//=3;s+=1
    assert s<n
    return dict(n=n,a=a,kind='B'if s==0 else'D',s=s,j=j,weight=str(weight),polynomial_order=3**(n-s))

def op_term(n,a,op,modulus=None):
    """One polynomial basic differential mapped using source4.2,4.3 andR."""
    b=basis(n,a);s,j=b['s'],b['j']
    if op in ('F','R')and n==1:raise ValueError(op+' requires level>=2')
    if op=='V'and n==4:raise ValueError('V requires level<=3')
    if op=='F':
        nn=n-1;aa=a;c=j if s==1 else 1
    elif op=='V':
        nn=n+1;aa=a
        if s==0 and j%3:
            destmod=modulus(nn,aa)if modulus else basis(nn,aa)['polynomial_order']
            c=3*pow(j,-1,destmod)
        else:c=3
    elif op=='R':
        nn=n-1
        if s==n-1:return nn,None,0
        assert a%3==0;aa=a//3;c=1
    else:raise ValueError('operator must be F,V,R')
    return nn,aa,c

class Module:
    def __init__(self,name,nilpotence,width):
        self.name=name;self.nilpotence=nilpotence;self.width=width
        assert width<=nilpotence
        self.poly={(n,a):basis(n,a)['polynomial_order']for n in LEVELS for a in range(1,width+1)}
        # Enumerate W_n((x^m)) components by their first nonzero Witt coordinate.
        self.degree0_ideal=[];relations={key:mod for key,mod in self.poly.items()}
        for (n,a),mod in self.poly.items():
            b=basis(n,a);s,j=b['s'],b['j'];v=0
            while v<n-s and 3**v*j<nilpotence:v+=1
            if v==n-s:continue
            coeff=3**v
            assert 3**v*j>=nilpotence
            derivative=coeff*(j if s==0 else 1)
            self.degree0_ideal.append(dict(level=n,index=a,basis=b,coefficient=coeff,first_nonzero_Witt_coordinate=s+v,monomial_exponent=3**v*j,derivative_coefficient=derivative%mod))
            relations[n,a]=gcd(relations[n,a],derivative)
        # Close actual degree-one relation subgroups under F,V,R in polynomial groups.
        changed=True;self.relation_closure_steps=[]
        while changed:
            changed=False
            for (n,a),stride in list(relations.items()):
                if stride==self.poly[n,a]:continue
                for op in ('F','V','R'):
                    if (op in('F','R')and n==1)or(op=='V'and n==4):continue
                    nn,aa,c=op_term(n,a,op)
                    if aa is None:continue
                    assert (nn,aa)in self.poly
                    new=gcd(relations[nn,aa],stride*c)
                    if new!=relations[nn,aa]:
                        self.relation_closure_steps.append(dict(source=[n,a],operator=op,target=[nn,aa],old=relations[nn,aa],new=new));relations[nn,aa]=new;changed=True
        self.orders=relations
        self.bound_checks=[]
        for n in LEVELS:
            for a in range(1,width+1):
                w=Fraction(a,3**(n-1));bound=Fraction(nilpotence,3**(n-1));assert w<=bound
                if w<bound:assert self.orders[n,a]==self.poly[n,a]
                self.bound_checks.append(dict(level=n,index=a,weight=str(w),ideal_minimum=str(bound),strict=w<bound,actual_order=self.orders[n,a]))
    def order(self,n,a):return self.orders[n,a]
    def normalize(self,n,v):
        if len(v)!=self.width:raise ValueError('wrong module vector width')
        return [x%self.order(n,i+1)for i,x in enumerate(v)]
    def apply(self,n,v,op):
        if op not in 'FVR' or len(op)!=1:raise ValueError('invalid operator')
        nn=n+1 if op=='V'else n-1
        if nn not in LEVELS:raise ValueError('operator crosses level boundary')
        ans=[0]*self.width
        for a,x in enumerate(self.normalize(n,v),1):
            n2,aa,c=op_term(n,a,op,self.order);assert n2==nn
            if aa is not None:ans[aa-1]+=c*x
        return nn,self.normalize(nn,ans)
    def matrix(self,n,op):
        nn=n+1 if op=='V'else n-1;out=[[0]*self.width for _ in range(self.width)]
        for a in range(1,self.width+1):
            nn2,aa,c=op_term(n,a,op,self.order);assert nn2==nn
            if aa is not None:
                out[aa-1][a-1]=c%self.order(nn,aa)
                assert self.order(n,a)*c%self.order(nn,aa)==0
        return dict(source_level=n,target_level=nn,source_orders=[self.order(n,a)for a in range(1,self.width+1)],target_orders=[self.order(nn,a)for a in range(1,self.width+1)],matrix=out)
    def describe(self,n,v):
        return [dict(basis=basis(n,a),coefficient=c,order=self.order(n,a))for a,c in enumerate(self.normalize(n,v),1)if c]

class Model:
    def __init__(self):
        self.source=Module(SOURCE_RING,10,9);self.target=Module(TARGET_RING,27,27)
    def map(self,n,v):
        ans=[0]*27
        for a,x in enumerate(self.source.normalize(n,v),1):
            b=basis(n,a);s,j=b['s'],b['j'];aa=3*a
            c=3*j if s==1 else 3
            ans[aa-1]+=c*x
        return self.target.normalize(n,ans)
    def map_matrix(self,n):
        mat=[[0]*9 for _ in range(27)]
        for a in range(1,10):
            v=[0]*9;v[a-1]=1;im=self.map(n,v)
            for j,c in enumerate(im):mat[j][a-1]=c
            assert all((self.source.order(n,a)*c)%self.target.order(n,j+1)==0 for j,c in enumerate(im))
        return dict(source_level=n,target_level=n,source_orders=[self.source.order(n,a)for a in range(1,10)],target_orders=[self.target.order(n,a)for a in range(1,28)],matrix=mat)
    def initial(self,coefficients,level):
        v=[0]*9
        for coeff,(s,j)in zip(coefficients,SEEDS):v[j*3**(3-s)-1]+=coeff
        n=4;v=self.source.normalize(n,v)
        while n>level:n,v=self.source.apply(n,v,'R')
        return v

def mono_classification(mapdata):
    """Exact kernel/image/cokernel for the saved partial monomial homomorphism."""
    ds,dt,M=mapdata['source_orders'],mapdata['target_orders'],mapdata['matrix'];used=set();rows=[]
    for j,m in enumerate(ds):
        supp=[(i,row[j])for i,row in enumerate(M)if row[j]]
        assert len(supp)<=1
        if not supp:
            rows.append(dict(source_index=j+1,source_order=m,target_index=None,image_order=1,kernel_order=m,kernel_generator_coefficient=1));continue
        i,c=supp[0];assert i not in used;used.add(i);q=dt[i];assert m*c%q==0
        im=q//gcd(c,q);assert m%im==0
        rows.append(dict(source_index=j+1,source_order=m,target_index=i+1,target_order=q,coefficient=c,image_order=im,kernel_order=m//im,kernel_generator_coefficient=im))
    image=[gcd(q,*[row[j]for j in range(len(ds))])for q,row in zip(dt,M)]
    return dict(components=rows,kernel_cyclic_orders=sorted(r['kernel_order']for r in rows if r['kernel_order']>1),image_cyclic_orders=sorted(r['image_order']for r in rows if r['image_order']>1),cokernel_cyclic_orders=sorted(x for x in image if x>1),image_generator_strides=image)

def closure(module,seeds):
    """Smallest additive FVR-stable subgroup generated by supplied monomials."""
    strides={(n,a):module.order(n,a)for n in LEVELS for a in range(1,module.width+1)};queue=deque();receipts=[]
    def insert(n,a,c,origin):
        new=gcd(strides[n,a],c)
        if new!=strides[n,a]:
            receipts.append(dict(level=n,index=a,old=strides[n,a],new=new,coefficient=c,origin=origin));strides[n,a]=new;queue.append((n,a))
    for n,a,c,label in seeds:insert(n,a,c,label)
    while queue:
        n,a=queue.popleft();c=strides[n,a]
        for op in 'FVR':
            if (op in'FR'and n==1)or(op=='V'and n==4):continue
            nn,aa,k=op_term(n,a,op,module.order)
            if aa is not None:insert(nn,aa,c*k,dict(level=n,index=a,operator=op))
    return strides,receipts

def evaluate(req):
    expected={'schema','source_ring','target_ring','start_level','coefficients','word'}
    if not isinstance(req,dict)or set(req)!=expected:raise ValueError('request must have exactly the six declared fields')
    if req['schema']!='Theory416WittFVRRequest-v1':raise ValueError('wrong request schema')
    if req['source_ring']!=SOURCE_RING or req['target_ring']!=TARGET_RING:raise ValueError('only the declared actual ring map is supported')
    level=req['start_level']
    if type(level)is not int or level not in LEVELS:raise ValueError('start_level must be an integer in1..4')
    cs=req['coefficients']
    if not isinstance(cs,list)or len(cs)!=9 or any(type(x)is not int or abs(x)>MAX_COEFFICIENT for x in cs):raise ValueError('coefficients must be nine integers of absolute value<=1000000')
    word=req['word']
    if not isinstance(word,str)or len(word)>MAX_WORD or any(c not in'FVR'for c in word):raise ValueError('word must contain at most64 lettersF,V,R')
    checkn=level
    for op in word:
        checkn+=1 if op=='V'else-1
        if checkn not in LEVELS:raise ValueError('operator word crosses the length1..4 boundary')
    model=Model();n=level;sv=model.initial(cs,n);tv=model.map(n,sv);trace=[]
    for op in word:
        nn,sv=model.source.apply(n,sv,op);nn2,tv=model.target.apply(n,tv,op);assert nn==nn2 and model.map(nn,sv)==tv
        trace.append(dict(operator=op,source_level=n,target_level=nn,source=model.source.describe(nn,sv),target=model.target.describe(nn,tv),map_commutes=True));n=nn
    return dict(schema='Theory416WittFVRResponse-v1',status='PASS',source_ring=SOURCE_RING,target_ring=TARGET_RING,start_level=level,final_level=n,seed_order=[dict(s=s,j=j)for s,j in SEEDS],initialization='Restrict the nine length4 forms to start_level before applying the word, read left to right.',word=word,source=model.source.describe(n,sv),target=model.target.describe(n,tv),trace=trace,final_map_structure=mono_classification(model.map_matrix(n)),authority='Exact finite q1 module computation under the pinned polynomial/initial-quotient theorem and low-weight proof; no dt/full/derived/solid computation.',automatic_promotions=0)

# changed fixture
