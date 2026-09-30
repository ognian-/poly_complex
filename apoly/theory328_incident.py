"""Exact minimum segments for fixed nonzero multivector two-endpoint chains."""
from fractions import Fraction as F
from itertools import combinations
from theory328_compiler import rational


def rank(rows):
    a=[list(map(F,row)) for row in rows]
    if not a:return 0
    r=0
    for j in range(len(a[0])):
        pivot=next((i for i in range(r,len(a)) if a[i][j]),None)
        if pivot is None:continue
        a[r],a[pivot]=a[pivot],a[r]
        d=a[r][j];a[r]=[v/d for v in a[r]]
        for i in range(len(a)):
            if i!=r and a[i][j]:
                d=a[i][j];a[i]=[v-d*w for v,w in zip(a[i],a[r])]
        r+=1
        if r==len(a):break
    return r


def independent_rows(rows):
    result=[]
    for row in rows:
        if rank(result+[row])>len(result):result.append(list(map(F,row)))
    return result


def wedge(u,beta):
    out={}
    for j,v in enumerate(u):
        for indices,c in beta.items():
            if j in indices:continue
            key=tuple(sorted((j,)+indices));sign=(-1)**sum(i<j for i in indices)
            out[key]=out.get(key,F(0))+sign*F(v)*c
    return {k:v for k,v in out.items() if v}


def contraction(beta,index,scale):
    out={}
    for indices,c in beta.items():
        if index in indices:
            j=indices.index(index);key=indices[:j]+indices[j+1:]
            out[key]=out.get(key,F(0))+(-1)**j*c*scale
    return {k:v for k,v in out.items() if v}


def row_coefficients(row,basis):
    # Independent basis rows: solve its transpose with an augmented column.
    a=[[b[j] for b in basis]+[F(row[j])] for j in range(len(row))]
    r=0
    for col in range(len(basis)):
        pivot=next(i for i in range(r,len(a)) if a[i][col])
        a[r],a[pivot]=a[pivot],a[r];d=a[r][col];a[r]=[x/d for x in a[r]]
        for i in range(len(a)):
            if i!=r:
                d=a[i][col];a[i]=[x-d*y for x,y in zip(a[i],a[r])]
        r+=1
    assert all(not any(row[:-1]) and not row[-1] for row in a[r:])
    return [a[i][-1] for i in range(len(basis))]


def fixture():
    return {'receiver':'FixedBetaMinimumIncidentCompiler','coefficient':'Q',
            'ambient_dimension':5,'wedge_degree':3,
            'real_basis':['1','sqrt2','sqrt3'],
            'basis_authority':'these three real numbers are Q-linearly independent',
            'offset_rows':[['1','0','0','0','0'],['0','1','0','0','0'],['0','0','1','0','0']],
            'beta':[[[0,1,2],'1']], 'boundary':'[x]beta-[0]beta',
            'edge_directions':'nonzero rational directions; typed real lengths'}


def receive_packet(p):
    expected=fixture()
    if type(p) is not dict or set(p)!=set(expected):raise ValueError('exact fixed-beta packet')
    for k in ('receiver','coefficient','real_basis','basis_authority','boundary','edge_directions'):
        if p[k]!=expected[k]:raise ValueError('named independent real basis and native directed-edge receiver')
    m,degree=p['ambient_dimension'],p['wedge_degree']
    if type(m) is not int or not 1<=m<=8 or type(degree) is not int or not 1<=degree<=m:
        raise ValueError('bounded actual ambient and exterior degrees')
    if type(p['offset_rows']) is not list or len(p['offset_rows'])!=3 or any(len(row)!=m for row in p['offset_rows']):
        raise ValueError('three exact basis coordinate rows')
    rows=[list(map(rational,row)) for row in p['offset_rows']];beta={}
    for key,c in p['beta']:
        if len(key)!=degree or key!=sorted(set(key)) or any(type(i) is not int or not 0<=i<m for i in key):
            raise ValueError('ordered nonrepeated multivector indices')
        k=tuple(key);beta[k]=beta.get(k,F(0))+rational(c)
    beta={k:v for k,v in beta.items() if v}
    if not beta:raise ValueError('nonzero beta is essential for the connected-endpoint lower bound')
    if any(wedge(row,beta) for row in rows):raise ValueError('first moment u wedge beta not zero')
    basis=independent_rows(rows);r=len(basis)
    coordinates=[row_coefficients(row,basis) for row in rows] if r else [[],[],[]]
    segments=[]
    for i,u in enumerate(basis):
        pivot=next(j for j,v in enumerate(u) if v)
        eta=contraction(beta,pivot,1/u[pivot])
        assert wedge(u,eta)==beta
        segments.append({'direction':list(map(str,u)),
                         'length_in_real_basis':[str(row[i]) for row in coordinates],
                         'eta':[[list(k),str(v)] for k,v in sorted(eta.items())]})
    return {'schema':'Theory328MinimumIncident-v1','offset_tensor_rank':r,
            'minimum_segment_count':r,'segments':segments,
            'complete_moments_zero':'all powers factor u wedge beta=0 for each basis row',
            'lower_bound':'nonzero beta joins endpoints in a native component; any path of k rational-direction edges has offset tensor rank at most k',
            'Steiner_vertices':'successive partial sums of supplied typed real segment lengths',
            'multienpoint_global_optimum_proved':False,'automatic_promotions':0}


def certificate():return {'schema':'Theory328IncidentEvidence-v1','case':receive_packet(fixture()),'automatic_promotions':0}
