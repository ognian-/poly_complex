"""Exact, bounded character-lattice receiver. No geometric cycles are inferred.

Columns are vectors. B embeds the explicitly named ambient character lattice
in raw coordinates. R restricts its characters; K is a SUPPLIED integral
kernel basis, checked for rank, annihilation and primitivity. W contains raw
coordinates of realized or merely proposed weights (authority is separate).
"""
from fractions import Fraction as F
from itertools import combinations
from math import gcd, comb


class Limit(ValueError):
    pass


def matrix(a, rows=None, cols=None):
    if not isinstance(a, list) or any(not isinstance(r, list) for r in a):
        raise ValueError('matrix must be a list of rows')
    m, n = len(a), len(a[0]) if a else (cols or 0)
    if any(len(r) != n for r in a):
        raise ValueError('ragged matrix')
    if rows is not None and m != rows or cols is not None and n != cols:
        raise ValueError('matrix dimension mismatch')
    if any(type(x) is not int for r in a for x in r):
        raise ValueError('exact integer entries only')
    if m > 12 or n > 12 or any(abs(x) > 10**9 for r in a for x in r):
        raise Limit('matrix size or integer magnitude cap')
    return [list(r) for r in a]


def rref(a, columns=None):
    out = [[F(x) for x in row] for row in a]
    n = len(out[0]) if out else (columns or 0)
    row, pivots = 0, []
    for col in range(n):
        p = next((i for i in range(row, len(out)) if out[i][col]), None)
        if p is None:
            continue
        out[row], out[p] = out[p], out[row]
        d = out[row][col]
        out[row] = [x/d for x in out[row]]
        for i in range(len(out)):
            if i != row and out[i][col]:
                c = out[i][col]
                out[i] = [x-c*y for x,y in zip(out[i],out[row])]
        pivots.append(col)
        row += 1
        if row == len(out):
            break
    return out, pivots


def rank(a):
    return len(rref(a)[1])


def det(a):
    n = len(a)
    if n == 0:
        return 1
    b = [[F(x) for x in r] for r in a]
    value = F(1)
    for j in range(n):
        p = next((i for i in range(j,n) if b[i][j]),None)
        if p is None:
            return 0
        if p != j:
            b[j],b[p] = b[p],b[j]
            value = -value
        d = b[j][j]
        value *= d
        for i in range(j+1,n):
            c=b[i][j]/d
            b[i]=[x-c*y for x,y in zip(b[i],b[j])]
    if value.denominator != 1:
        raise ValueError('nonintegral determinant')
    return int(value)


def solve_columns(a, b):
    """Unique exact solution for a full-column-rank matrix, including rank zero."""
    n = len(a[0]) if a else 0
    if len(b) != len(a) or rank(a) != n:
        raise ValueError('solution needs a full-column-rank matrix')
    rr,p = rref([list(row)+[x] for row,x in zip(a,b)])
    if n in p:
        raise ValueError('weight not in the required rational subspace')
    return [rr[i][-1] for i in range(n)]


def integral(v, reason):
    if any(F(x).denominator != 1 for x in v):
        raise ValueError(reason)
    return [int(x) for x in v]


def smith_profile(a, cap=100000):
    """Determinantal divisors; no black-box numerical rank or SNF authority."""
    m,n = len(a), len(a[0]) if a else 0
    r=rank(a)
    if sum(comb(m,k)*comb(n,k) for k in range(1,r+1)) > cap:
        raise Limit('determinantal-minor enumeration cap')
    divisors=[1]
    checked=0
    for k in range(1,r+1):
        g=0
        for rows in combinations(range(m),k):
            for cols in combinations(range(n),k):
                g=gcd(g,abs(det([[a[i][j] for j in cols] for i in rows])))
                checked+=1
        divisors.append(g)
    factors=[divisors[k]//divisors[k-1] for k in range(1,r+1)]
    if any(factors[i+1] % factors[i] for i in range(len(factors)-1)):
        raise AssertionError('determinantal divisibility failed')
    return {'rank':r,'determinantal_divisors':divisors,
            'smith_factors':factors,'minors_checked':checked}


def character_residual(payload):
    fields={'object_id','characteristic','ambient_basis','restriction',
            'kernel_basis','raw_weights'}
    if not isinstance(payload,dict) or set(payload)!=fields:
        raise ValueError('exact character-packet fields required: '+','.join(sorted(fields)))
    if not isinstance(payload['object_id'],str) or not payload['object_id']:
        raise ValueError('named character-lattice object required')
    if type(payload['characteristic']) is not int or payload['characteristic'] != 0:
        raise ValueError('this diagonalizable group interpretation requires characteristic zero')
    B=matrix(payload['ambient_basis'])
    n=len(B)
    if not 1<=n<=6 or any(len(row)!=n for row in B) or not det(B):
        raise ValueError('ambient basis must be nonsingular square rank 1..6')
    R=matrix(payload['restriction'],cols=n)
    K=matrix(payload['kernel_basis'],rows=n)
    r=len(K[0]); kp=smith_profile(K)
    if kp['rank']!=r or rank(R)!=n-r:
        raise ValueError('supplied kernel has wrong rank')
    if any(sum(R[i][t]*K[t][j] for t in range(n)) for i in range(len(R)) for j in range(r)):
        raise ValueError('supplied kernel is not annihilated by restriction')
    if any(d!=1 for d in kp['smith_factors']):
        raise ValueError('supplied kernel is not primitive in the named ambient lattice')
    W=matrix(payload['raw_weights'],rows=n)
    s=len(W[0]); coordinates=[]; relative=[]
    for j in range(s):
        v=integral(solve_columns(B,[W[i][j] for i in range(n)]),
                   'weight is not a character of the named ambient lattice')
        c=integral(solve_columns(K,v),'weight is not integral in the supplied saturated kernel')
        coordinates.append(v);relative.append(c)
    M=[[relative[j][i] for j in range(s)] for i in range(r)]
    sp=smith_profile(M)
    free=r-sp['rank']; torsion=[d for d in sp['smith_factors'] if d>1]
    return {'object_id':payload['object_id'],'ambient_rank':n,'kernel_rank':r,
      'ambient_basis_determinant':det(B),'kernel_primitivity_profile':kp,
      'weight_coordinates':[list(row) for row in zip(*coordinates)] if coordinates else [[] for _ in range(n)],
      'weight_kernel_coordinates':M, 'weight_smith_profile':sp,
      'quotient_free_rank':free,'quotient_torsion':torsion,
      'common_kernel_equals_target':free==0 and not torsion,
      'interpretation':'character group of stabilizer quotient by connected target',
      'geometric_cycle_production':False,'automatic_promotions':0}


def construct(kind,payload):
    try:
        if kind=='lattice-stabilizer':
            return {'status':'constructed','value':character_residual(payload)}
        if kind=='stabilizer-equality':
            # A bare user-authored dictionary is not a certificate: reconstruct
            # from its bound original packet instead of trusting output flags.
            result=character_residual(payload)
            return {'status':'constructed' if result['common_kernel_equals_target'] else 'obstructed',
                    'value':result}
        raise ValueError('unknown character-lattice constructor')
    except Limit as error:
        return {'status':'budget-stop','reason':str(error)}
    except (ValueError,TypeError,KeyError,IndexError) as error:
        return {'status':'rejected','reason':str(error)}


def cm_diagonal_packet(multiplier=1):
    """Weights of the primitive diagonal of E×E; multiplier changes WEIGHTS."""
    return {'object_id':'CM-E-square-norm-one-torus-diagonal', 'characteristic':0,
      'ambient_basis':[[1,0],[0,1]],'restriction':[[1,1]],
      'kernel_basis':[[1],[-1]],'raw_weights':[[multiplier,-multiplier],[-multiplier,multiplier]]}


def dihedral_packet(even=True):
    W=[[2,0],[0,2],[-1,-1],[-1,1]]
    if even:
        return {'object_id':'Li-dihedral-even-character-lattice','characteristic':0,
          'ambient_basis':[[1,0,0,0],[0,1,0,0],[0,0,1,0],[-1,-1,-1,2]],
          'restriction':[[1,1,2,0],[-1,-3,-2,4]],
          'kernel_basis':[[2,0],[0,2],[-1,-1],[0,1]],'raw_weights':W}
    return {'object_id':'Li-dihedral-raw-lattice-control','characteristic':0,
      'ambient_basis':[[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,1]],
      'restriction':[[1,1,2,0],[1,-1,0,2]],
      'kernel_basis':[[1,1],[1,-1],[-1,0],[0,-1]],'raw_weights':W}
