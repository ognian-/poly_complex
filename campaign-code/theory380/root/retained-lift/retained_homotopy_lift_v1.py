"""Bounded retained nullhomotopy lifting over consecutive p-power rings."""
import argparse
import json
import sys
from pathlib import Path
from sage.all import ZZ, GF, matrix, vector

SCHEMA = "RetainedFilteredHomotopyLiftInput-v1"


def need(ok, message):
    if not ok:
        raise ValueError(message)


def integer(x, name, low=None, high=None):
    need(type(x) is int and x.bit_length() <= 256, name + ": bounded integer required")
    need((low is None or x >= low) and (high is None or x <= high), name + ": outside bounds")
    return x


def array(x, length, name):
    need(type(x) is list and len(x) == length, name + ": literal array/length required")
    return x


def mat(x, rows, cols, name, modulus):
    array(x, rows, name)
    for row in x:
        array(row, cols, name)
    return matrix(ZZ, rows, cols, [integer(a, name) % modulus for row in x for a in row])


def lists(A):
    return [[int(a) for a in row] for row in A.rows()]


def zero(A, modulus):
    return all(a % modulus == 0 for a in A.list())


def preserve(A, source_weights, target_weights, prime, exponent):
    # Marked submodule F = direct sum p^w R e; weights truncate at exponent.
    return all(int(A[i, j]) % (prime ** max(
        min(target_weights[i], exponent) - min(source_weights[j], exponent), 0)) == 0
        for i in range(A.nrows()) for j in range(A.ncols()))


def solve_field(A, b, prime):
    """RREF with retained row operations; return affine solution or dual witness."""
    K = GF(prime)
    B = matrix(K, A)
    rhs = vector(K, b)
    U = matrix.identity(K, B.nrows())
    row = 0
    pivots = []
    for col in range(B.ncols()):
        pivot = next((i for i in range(row, B.nrows()) if B[i, col]), None)
        if pivot is None:
            continue
        B.swap_rows(row, pivot)
        U.swap_rows(row, pivot)
        rhs[row], rhs[pivot] = rhs[pivot], rhs[row]
        inv = B[row, col] ** -1
        B.rescale_row(row, inv)
        U.rescale_row(row, inv)
        rhs[row] *= inv
        for i in range(B.nrows()):
            if i != row and B[i, col]:
                coefficient = -B[i, col]
                B.add_multiple_of_row(i, row, coefficient)
                U.add_multiple_of_row(i, row, coefficient)
                rhs[i] += coefficient * rhs[row]
        pivots.append(col)
        row += 1
        if row == B.nrows():
            break
    for i in range(row, B.nrows()):
        if rhs[i]:
            lam = U.row(i)
            need(lam * matrix(K, A) == 0 and lam * vector(K, b) != 0,
                 "dual certificate reconstruction failed")
            return None, None, dict(
                modulus=prime, linear_combination=[int(a) for a in lam],
                right_side_residue=int(lam * vector(K, b)))
    solution = vector(K, B.ncols())
    for i, col in enumerate(pivots):
        solution[col] = rhs[i]
    basis = []
    for col in range(B.ncols()):
        if col not in pivots:
            v = vector(K, B.ncols())
            v[col] = 1
            for i, pivot in enumerate(pivots):
                v[pivot] = -B[i, col]
            basis.append(v)
    need(matrix(K, A) * solution == vector(K, b), "solution reconstruction failed")
    need(all(matrix(K, A) * v == 0 for v in basis), "kernel reconstruction failed")
    return solution, basis, None


def check(payload):
    need(type(payload) is dict, "object required")
    keys = {"schema", "prime", "lower_exponent", "source_dimensions", "target_dimensions",
            "source_differentials", "target_differentials", "map", "lower_homotopy",
            "source_filtration_weights", "target_filtration_weights",
            "source_operator", "target_operator"}
    need(set(payload) == keys and payload["schema"] == SCHEMA, "exact schema and fields required")
    p = integer(payload["prime"], "prime", 2, 65521)
    need(ZZ(p).is_prime(proof=True), "prime required")
    n = integer(payload["lower_exponent"], "lower exponent", 1, 11)
    N, m0, m = n + 1, p ** n, p ** (n + 1)
    ds, dt = payload["source_dimensions"], payload["target_dimensions"]
    need(type(ds) is list and type(dt) is list and 1 <= len(ds) == len(dt) <= 5,
         "matching degree arrays required")
    ds = [integer(v, "source rank", 0, 6) for v in ds]
    dt = [integer(v, "target rank", 0, 6) for v in dt]
    L = len(ds)
    need(sum(ds) > 0 and sum(dt) > 0, "nonempty total complexes required")
    S = [mat(x, ds[i+1], ds[i], "source differential", m)
         for i, x in enumerate(array(payload["source_differentials"], L-1, "source differentials"))]
    T = [mat(x, dt[i+1], dt[i], "target differential", m)
         for i, x in enumerate(array(payload["target_differentials"], L-1, "target differentials"))]
    F = [mat(x, dt[i], ds[i], "map", m)
         for i, x in enumerate(array(payload["map"], L, "map degrees"))]
    H0 = [None] + [mat(x, dt[i-1], ds[i], "lower homotopy", m0)
        for i, x in enumerate(array(payload["lower_homotopy"], L-1, "lower homotopy degrees"), 1)]
    for i in range(L-2):
        need(zero(S[i+1]*S[i], m) and zero(T[i+1]*T[i], m), "nonzero differential square")
    for i in range(L-1):
        need(zero(T[i]*F[i] - F[i+1]*S[i], m), "not a cochain map")
    filtered = payload["source_filtration_weights"] is not None
    need(filtered == (payload["target_filtration_weights"] is not None), "paired filtrations required")
    if filtered:
        sw = [[integer(w, "source weight", 0, N) for w in array(row, ds[i], "source weight row")]
              for i, row in enumerate(array(payload["source_filtration_weights"], L, "source weights"))]
        tw = [[integer(w, "target weight", 0, N) for w in array(row, dt[i], "target weight row")]
              for i, row in enumerate(array(payload["target_filtration_weights"], L, "target weights"))]
    else:
        sw, tw = [[0]*v for v in ds], [[0]*v for v in dt]
    for i in range(L-1):
        need(preserve(S[i], sw[i], sw[i+1], p, N), "source differential loses filtration")
        need(preserve(T[i], tw[i], tw[i+1], p, N), "target differential loses filtration")
    for i in range(L):
        need(preserve(F[i], sw[i], tw[i], p, N), "map loses filtration")
    for i in range(1, L):
        need(preserve(H0[i], sw[i], tw[i-1], p, n), "lower homotopy loses filtration")
    equivariant = payload["source_operator"] is not None
    need(equivariant == (payload["target_operator"] is not None), "paired operators required")
    P = Q = None
    if equivariant:
        P = [mat(x, ds[i], ds[i], "source operator", m)
             for i, x in enumerate(array(payload["source_operator"], L, "source operator degrees"))]
        Q = [mat(x, dt[i], dt[i], "target operator", m)
             for i, x in enumerate(array(payload["target_operator"], L, "target operator degrees"))]
        for i in range(L-1):
            need(zero(S[i]*P[i]-P[i+1]*S[i], m), "source operator not cochain")
            need(zero(T[i]*Q[i]-Q[i+1]*T[i], m), "target operator not cochain")
        for i in range(L):
            need(zero(F[i]*P[i]-Q[i]*F[i], m), "map not operator equivariant")
            need(preserve(P[i], sw[i], sw[i], p, N), "source operator loses filtration")
            need(preserve(Q[i], tw[i], tw[i], p, N), "target operator loses filtration")
    variables = [(i,a,b) for i in range(1,L) for a in range(dt[i-1]) for b in range(ds[i])]
    need(len(variables) <= 64, "unknown budget exceeded")

    def build_h(x):
        H = [None] + [matrix(ZZ, dt[i-1], ds[i]) for i in range(1,L)]
        for k,(i,a,b) in enumerate(variables):
            H[i][a,b] = ZZ(x[k])
        return H

    def equations(H):
        values = []
        for i in range(L):
            M = matrix(ZZ, dt[i], ds[i])
            if i: M += T[i-1]*H[i]
            if i < L-1: M += H[i+1]*S[i]
            values.extend(M.list())
        if equivariant:
            for i in range(1,L):
                values.extend((H[i]*P[i]-Q[i-1]*H[i]).list())
        return vector(ZZ, values)

    b = vector(ZZ, [a for M in F for a in M.list()] +
               ([0]*len(variables) if equivariant else []))
    need(len(b) <= 256, "equation budget exceeded")
    A = matrix(ZZ, len(b), len(variables))
    for j in range(len(variables)):
        e = vector(ZZ, len(variables)); e[j] = 1
        A.set_column(j, equations(build_h(e)))
    x0 = vector(ZZ, [H0[i][a,b] for i,a,b in variables])
    defect = b - A*x0
    need(all(a % m0 == 0 for a in defect), "supplied lower homotopy does not solve equations")
    rows = [list(row) for row in A.rows()]
    rhs = [int(a // m0) % p for a in defect]
    filter_rows = 0
    fixed_filter_obstructions = []
    for j,(i,a,bj) in enumerate(variables):
        required = max(tw[i-1][a]-sw[i][bj], 0)
        if required <= n and int(x0[j]) % (p**required):
            # Reduction can collapse two marked submodules to zero. In that
            # case a lawful lower witness can already violate the stronger
            # upper divisibility; p^n corrections cannot change this residue.
            rows.append([0]*len(variables)); rhs.append(1); filter_rows += 1
            fixed_filter_obstructions.append(dict(variable=j,required_valuation=required,
                fixed_lower_coefficient=int(x0[j]),residue=int(x0[j])%(p**required)))
        elif required == N:
            # H0 is canonical modulo p^n and the lower filtration already forces it to zero.
            need(x0[j] == 0, "lower filtration reduction mismatch")
            row = [0]*len(variables); row[j] = 1
            rows.append(row); rhs.append(0); filter_rows += 1
    Abar = matrix(ZZ, len(rows), len(variables), [int(a)%p for row in rows for a in row])
    bbar = vector(ZZ, rhs)
    y, kernel, obstruction = solve_field(Abar, bbar, p)
    out = dict(schema="RetainedFilteredHomotopyLiftResult-v1", status="checked",
        coefficient=dict(prime=p,lower_exponent=n,upper_exponent=N),
        upper_complexes_and_map_checked=True, supplied_lower_homotopy_checked=True,
        filtration_retained=filtered, supplied_linear_operator_equivariance=equivariant,
        geometric_Frobenius_inferred=False, infinite_tower_inferred=False,
        automatic_promotions=0,native_ports=0,
        lift_exists=obstruction is None,
        obstruction_system=dict(matrix=lists(Abar),right_side=[int(a) for a in bbar],
                                filtration_equations=filter_rows,
                                fixed_filtration_obstructions=fixed_filter_obstructions))
    if obstruction is not None:
        out["obstruction"] = obstruction
        return out
    x = vector(ZZ, [(int(x0[j])+m0*int(y[j]))%m for j in range(len(variables))])
    H = build_h(x)
    need(all(a % m == 0 for a in equations(H)-b), "lift equations reconstruction failed")
    need(all((x[j]-x0[j])%m0 == 0 for j in range(len(variables))), "lower witness not retained")
    need(all(preserve(H[i],sw[i],tw[i-1],p,N) for i in range(1,L)), "lift loses filtration")
    out.update(homotopy=[lists(h) for h in H[1:]],lift_equations_verified=True,
        lower_witness_retained=True,affine_fibre_dimension=len(kernel),
        number_of_retained_lifts=p**len(kernel),
        correction=[int(a) for a in y],
        correction_kernel_basis=[[int(a) for a in v] for v in kernel])
    return out


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input",required=True)
    args=parser.parse_args()
    try:
        path=Path(args.input);need(path.stat().st_size<=1_000_000,"input byte budget exceeded")
        out=check(json.loads(path.read_text()));code=0
    except (ValueError,TypeError,KeyError,OverflowError) as error:
        out=dict(status="guard-rejected",reason=str(error),automatic_promotions=0);code=2
    print(json.dumps(out,sort_keys=True,indent=2));return code


if __name__=="__main__":
    sys.exit(main())
