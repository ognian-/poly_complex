"""Retain an actual homotopy and all supplied integral lattice flags over Z_p."""
import argparse
import importlib.util
import json
from pathlib import Path
import sys
from sage.all import ZZ, QQ, matrix, vector

ROOT = Path(__file__).resolve().parents[4]
DEPENDENCY = ROOT / 'campaign-code/theory380/root/retained-lift/padic_linear_v1.py'
spec = importlib.util.spec_from_file_location('t380_padic_linear', DEPENDENCY)
solver = importlib.util.module_from_spec(spec)
spec.loader.exec_module(solver)
SCHEMA = 'RetainedLatticeFlagHomotopyInput-v1'


def need(ok, message):
    if not ok:
        raise ValueError(message)


def integer(x, label, low=None, high=None):
    need(type(x) is int and x.bit_length() <= 32, label + ': bounded integer required')
    need((low is None or x >= low) and (high is None or x <= high), label + ': outside bounds')
    return x


def array(x, length, label):
    need(type(x) is list and len(x) == length, label + ': exact array length required')
    return x


def mat(x, rows, cols, label):
    array(x, rows, label)
    for row in x:
        array(row, cols, label)
    return matrix(ZZ, rows, cols, [integer(a, label) for row in x for a in row])


def integral(A, p):
    return all(QQ(a).denominator() % p for a in A.list())


def lower_membership(B, v, p, n):
    # v belongs to B Z_p^r + p^n Z_p^r, the image of the ACTUAL lattice mod p^n.
    if B.nrows() == 0:
        return True
    M = B.augment(p**n * matrix.identity(ZZ, B.nrows()))
    D, U, V = M.smith_form()
    need(U*M*V == D, 'lower lattice Smith reconstruction failed')
    w = U*v
    return all(QQ(w[i]/D[i,i]).denominator() % p for i in range(B.nrows()))


def check(data):
    fields = {'schema', 'prime', 'retained_exponent', 'source_dimensions',
              'target_dimensions', 'source_differentials', 'target_differentials',
              'map', 'lower_homotopy', 'source_flags', 'target_flags',
              'source_operator', 'target_operator'}
    need(type(data) is dict and set(data) == fields and data['schema'] == SCHEMA,
         'exact schema and fields required')
    p = integer(data['prime'], 'prime', 2, 251)
    need(ZZ(p).is_prime(proof=True), 'prime required')
    n = integer(data['retained_exponent'], 'retained exponent', 1, 8)
    c, d = data['source_dimensions'], data['target_dimensions']
    need(type(c) is list and type(d) is list and 2 <= len(c) == len(d) <= 3,
         'matching degree arrays of length2..3 required')
    c = [integer(a, 'source rank', 0, 3) for a in c]
    d = [integer(a, 'target rank', 0, 3) for a in d]
    L = len(c)
    need(sum(c) and sum(d), 'nonempty complexes required')
    S = [mat(v, c[i+1], c[i], 'source differential') for i,v in enumerate(
        array(data['source_differentials'], L-1, 'source differential degrees'))]
    T = [mat(v, d[i+1], d[i], 'target differential') for i,v in enumerate(
        array(data['target_differentials'], L-1, 'target differential degrees'))]
    F = [mat(v, d[i], c[i], 'map') for i,v in enumerate(array(data['map'], L, 'map degrees'))]
    H0 = [None] + [mat(v, d[i-1], c[i], 'lower homotopy').apply_map(lambda a:a % p**n)
        for i,v in enumerate(array(data['lower_homotopy'], L-1, 'homotopy degrees'),1)]
    for i in range(L-2):
        need(S[i+1]*S[i] == 0 and T[i+1]*T[i] == 0, 'nonzero differential square over integers')
    for i in range(L-1):
        need(T[i]*F[i] == F[i+1]*S[i], 'not an integer cochain map')
    cs, ds = data['source_flags'], data['target_flags']
    need(type(cs) is list and type(ds) is list and 1 <= len(cs) == len(ds) <= 2,
         'paired arrays of1..2 marked flag stages required')
    C, D = [], []
    for j in range(len(cs)):
        C.append([mat(v,c[i],c[i],'source lattice basis') for i,v in enumerate(array(cs[j],L,'source flag degrees'))])
        D.append([mat(v,d[i],d[i],'target lattice basis') for i,v in enumerate(array(ds[j],L,'target flag degrees'))])
        need(all(B.det() != 0 for B in C[j]+D[j]), 'full-rank lattice bases required')
        if j:
            need(all(integral(C[j-1][i].inverse()*C[j][i],p) and
                     integral(D[j-1][i].inverse()*D[j][i],p) for i in range(L)),
                 'flags not descending over Z_p')
        for i in range(L-1):
            need(integral(C[j][i+1].inverse()*S[i]*C[j][i],p), 'source differential loses a flag stage')
            need(integral(D[j][i+1].inverse()*T[i]*D[j][i],p), 'target differential loses a flag stage')
        for i in range(L):
            need(integral(D[j][i].inverse()*F[i]*C[j][i],p), 'map loses a flag stage')
        for i in range(1,L):
            need(all(lower_membership(D[j][i-1],v,p,n) for v in (H0[i]*C[j][i]).columns()),
                 'lower homotopy loses an actual reduced flag stage')
    equivariant = data['source_operator'] is not None
    need(equivariant == (data['target_operator'] is not None), 'paired operators required')
    P = Q = None
    if equivariant:
        P = [mat(v,c[i],c[i],'source operator') for i,v in enumerate(array(data['source_operator'],L,'source operators'))]
        Q = [mat(v,d[i],d[i],'target operator') for i,v in enumerate(array(data['target_operator'],L,'target operators'))]
        for i in range(L-1):
            need(S[i]*P[i] == P[i+1]*S[i] and T[i]*Q[i] == Q[i+1]*T[i], 'operator not an integer cochain map')
        for i in range(L):
            need(F[i]*P[i] == Q[i]*F[i], 'map not operator equivariant')
            for j in range(len(C)):
                need(integral(C[j][i].inverse()*P[i]*C[j][i],p) and
                     integral(D[j][i].inverse()*Q[i]*D[j][i],p), 'operator loses a flag stage')
    positions = [(i,a,b) for i in range(1,L) for a in range(d[i-1]) for b in range(c[i])]
    m = len(positions)
    need(m > 0, 'at least one homotopy coefficient required')
    slack = [(j,i,a,b) for j in range(len(C)) for i,a,b in positions]
    unknowns = m + len(slack)
    need(unknowns <= 64, 'unknown budget exceeded')

    def residual(H,Y):
        result = []
        for i in range(L):
            A = matrix(QQ,d[i],c[i]) - F[i]
            if i: A += T[i-1]*H[i]
            if i+1 < L: A += H[i+1]*S[i]
            result.extend(A.list())
        if equivariant:
            for i in range(1,L): result.extend((H[i]*P[i]-Q[i-1]*H[i]).list())
        for j in range(len(C)):
            for i in range(1,L):
                result.extend((H[i]*C[j][i]-D[j][i-1]*Y[j][i]).list())
        return vector(QQ,result)

    # Lower chain/equivariance is checked separately from lattice slack variables.
    for i in range(L):
        A = -F[i]
        if i: A += T[i-1]*H0[i]
        if i+1 < L: A += H0[i+1]*S[i]
        need(all(a % p**n == 0 for a in A.list()), 'supplied residue is not a lower nullhomotopy')
    if equivariant:
        need(all(a % p**n == 0 for i in range(1,L) for a in (H0[i]*P[i]-Q[i-1]*H0[i]).list()),
             'lower homotopy not operator equivariant')
    Y0 = [[None]+[matrix(QQ,d[i-1],c[i]) for i in range(1,L)] for j in range(len(C))]
    base = residual(H0,Y0)
    cols = []
    for i,a,b in positions:
        H = [None]+[matrix(QQ,h) for h in H0[1:]]
        H[i][a,b] += p**n
        cols.append(residual(H,Y0)-base)
    for j,i,a,b in slack:
        Y = [[None]+[matrix(QQ,v) for v in row[1:]] for row in Y0]
        Y[j][i][a,b] = 1
        cols.append(residual(H0,Y)-base)
    A = matrix(ZZ,cols).transpose()
    need(A.nrows() <= 128, 'equation budget exceeded')
    payload = dict(schema=solver.SCHEMA,prime=p,matrix=[[int(a) for a in row] for row in A.rows()],
                   right_side=[int(-a) for a in base],minimum_valuations=[0]*unknowns,
                   retained_exponent=0,retained_solution=None)
    certificate = solver.check(payload)
    out = dict(schema='RetainedLatticeFlagHomotopyResult-v1',status='checked',prime=p,
               retained_exponent=n,flag_stages=len(C),solution_exists=certificate['solution_exists'],
               linear_certificate=certificate,linear_system=payload,automatic_promotions=0,
               native_ports=0,geometric_Frobenius_inferred=False,semilinear_operators_supported=False,
               arbitrary_Nygaard_filtration_inferred=False,solid_exchange_inferred=False)
    if certificate['solution_exists']:
        x = [QQ(a['numerator'])/a['denominator'] for a in certificate['solution']]
        H = [None]+[matrix(QQ,h) for h in H0[1:]]
        Y = [[None]+[matrix(QQ,v) for v in row[1:]] for row in Y0]
        for value,(i,a,b) in zip(x[:m],positions): H[i][a,b] += p**n*value
        for value,(j,i,a,b) in zip(x[m:],slack): Y[j][i][a,b] = value
        need(residual(H,Y) == 0, 'full homotopy/flag reconstruction failed')
        need(all(integral(h,p) for h in H[1:]), 'homotopy not p-integral')
        need(all(integral(D[j][i-1].inverse()*H[i]*C[j][i],p)
                 for j in range(len(C)) for i in range(1,L)), 'flag reconstruction not integral')
        encode = lambda B:[[solver.rational(a) for a in row] for row in B.rows()]
        out['homotopy'] = [encode(h) for h in H[1:]]
        out['flag_coordinate_maps'] = [[encode(Y[j][i]) for i in range(1,L)] for j in range(len(C))]
        out['homotopy_kernel_basis'] = [[int(p**n*a) for a in v[:m]] for v in certificate['kernel_basis']]
        out['affine_Zp_rank'] = certificate['affine_Zp_rank']
        out['all_power_compatible_reductions_proved'] = True
    return out


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input',required=True)
    args = parser.parse_args()
    try:
        path = Path(args.input)
        need(path.stat().st_size <= 1_000_000, 'input byte budget exceeded')
        result = check(json.loads(path.read_text()))
        code = 0
    except (ValueError,TypeError,KeyError,OverflowError) as error:
        result = dict(status='guard-rejected',reason=str(error),automatic_promotions=0)
        code = 2
    print(json.dumps(result,sort_keys=True,indent=2))
    return code


if __name__ == '__main__':
    sys.exit(main())
