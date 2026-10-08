"""Native spectral intersection lattices, finite gluing, and integer ports.

The Sage producer reconstructs the actual K7 receiver and saturated lattice
bases. The small literal-port service uses only Python exact fractions and
the pinned reconstructive packet. No authority promotion occurs here.
"""
import json
from fractions import Fraction

from theory257_adjudication import ROOT, file_sha
from theory304_lattice import pack_matrix, unpack_matrix


BASELINE = '7aa3d78819329e24b72335951cd525ee5888488d'
CARRIER_SHA = '3d96cf5ab319e9c80b2405ec4c5351ee852f21a98389e1b36e28ef0d69038011'


def packed(M):
    return pack_matrix([list(map(int, row)) for row in M.rows()])


def serial(M):
    return [[str(value) for value in row] for row in M.rows()]


def native_receiver():
    from sage.all import ZZ, matrix, vector, block_diagonal_matrix
    path = ROOT / 'theory173-k7-incidence-carrier.json'
    if file_sha(path) != CARRIER_SHA:
        raise ValueError('native K7 carrier digest changed')
    source = json.loads(path.read_text())['boundary_matrices']['4']
    A = matrix(ZZ, source['rows'], source['columns'])
    for i, j, value in source['entries']:
        A[i, j] = value
    assert A.dimensions() == (120, 20)
    v = vector(ZZ, [1] + [0] * 19 + [-1])
    K = block_diagonal_matrix(A.transpose() * A, matrix(ZZ, [[2]])) + v.column() * v.row()
    G = matrix.identity(ZZ, 21)
    E = matrix(ZZ, [[int(i < 20), int(i == 20)] for i in range(21)])
    return K, G, E


def saturated_kernel(C):
    from sage.all import ZZ, matrix, lcm
    multiplier = lcm(value.denominator() for value in C.list()) if C.list() else 1
    return matrix(ZZ, multiplier * C).right_kernel().basis_matrix().transpose()


def primitive_left_inverse(B):
    """An integer left inverse certifies the column lattice is saturated."""
    from sage.all import ZZ, matrix
    r = B.ncols()
    if r == 0:
        return matrix(ZZ, 0, B.nrows())
    D, U, V = B.smith_form()
    assert all(D[j, j] == 1 for j in range(r))
    inverse = V * U[:r, :]
    assert inverse * B == matrix.identity(ZZ, r)
    return inverse


def observed_space(K, G, E):
    from sage.all import QQ, matrix
    operator, block = matrix(QQ, G).inverse() * K, matrix(QQ, G).inverse() * E
    krylov = matrix(QQ, K.nrows(), 0)
    for _ in range(K.nrows()):
        krylov = krylov.augment(block)
        block = operator * block
    return krylov.column_space().basis_matrix().transpose()


def lattice_split(K, G, E):
    """Exact saturated split and Smith gluing for a rational symmetric pencil.

    Discriminant anti-isometry is asserted only for integral unimodular G.
    The projector denominator/exponent theorem needs neither integrality nor
    unimodularity of G, only a rational complementary decomposition.
    """
    from sage.all import ZZ, QQ, matrix, lcm
    from theory307_integral import require_exact_rational_matrix, rational_ldl
    for label, M in (('energy', K), ('metric', G), ('loads', E)):
        require_exact_rational_matrix(M, label)
    n = K.nrows()
    if (not 1 <= n <= 24 or K.dimensions() != (n, n) or G.dimensions() != (n, n)
            or E.nrows() != n or not 1 <= E.ncols() <= 8 or K != K.transpose()):
        raise ValueError('1..24 states, symmetric energy, compatible positive metric and1..8 loads required')
    rational_ldl(G)
    K, G, E = map(lambda M: matrix(QQ, M), (K, G, E))
    W = observed_space(K, G, E)
    hidden = saturated_kernel(W.transpose() * G)
    observed = saturated_kernel(hidden.transpose() * G)
    r = observed.ncols()
    assert r == W.ncols() and observed.transpose() * G * hidden == 0
    left_observed, left_hidden = map(primitive_left_inverse, (observed, hidden))
    F = observed.augment(hidden)
    D, U, V = F.smith_form()
    assert U * F * V == D and abs(U.det()) == abs(V.det()) == 1
    assert all(D[j, j] > 0 for j in range(n))
    Finv = matrix(QQ, F).inverse()
    Gsplit, Ksplit, Esplit = F.transpose() * G * F, F.transpose() * K * F, F.transpose() * E
    Go, Gh = Gsplit[:r, :r], Gsplit[r:, r:]
    Ko, Kh = Ksplit[:r, :r], Ksplit[r:, r:]
    assert Gsplit[:r, r:] == Ksplit[:r, r:] == 0
    Pi = matrix(QQ, observed) * Go.inverse() * observed.transpose() * G
    assert Pi * Pi == Pi and Pi.transpose() * G == G * Pi
    assert Pi * G.inverse() * K == G.inverse() * K * Pi
    index = abs(F.det())
    exponent = D[n - 1, n - 1]
    denominator = lcm(value.denominator() for value in Pi.list())
    assert exponent == denominator
    assert Go.det() * Gh.det() == index ** 2 * G.det()
    nonunits = [j for j in range(n) if D[j, j] != 1]
    lifts = U.inverse().matrix_from_columns(nonunits)
    glue = Finv * lifts
    assert F * glue == lifts and all(value in ZZ for value in lifts.list())
    dvalues = [int(D[j, j]) for j in nonunits]
    for j, degree in enumerate(dvalues):
        assert degree * glue.column(j) == V.column(nonunits[j])
    bilinear_observed = glue[:r, :].transpose() * Go * glue[:r, :]
    bilinear_hidden = glue[r:, :].transpose() * Gh * glue[r:, :]
    assert bilinear_observed + bilinear_hidden == lifts.transpose() * G * lifts
    unimodular = G.det() in (1, -1) and all(value in ZZ for value in G.list())
    if unimodular:
        assert Go.det() == Gh.det() == index
        assert matrix(ZZ, Go).smith_form()[0].diagonal()[-len(dvalues):] == dvalues if dvalues else Go.det() == 1
        assert all(value in ZZ for value in (bilinear_observed + bilinear_hidden).list())
    return dict(K=K, G=G, E=E, observed=observed, hidden=hidden, F=F, Finv=Finv,
                observed_integer_left_inverse=left_observed, hidden_integer_left_inverse=left_hidden,
                smith_D=D, smith_U=U, smith_V=V, index=int(index), exponent=int(exponent),
                nonunit_indices=nonunits, invariant_factors=dvalues,
                projector=Pi, Gsplit=Gsplit, Ksplit=Ksplit, Esplit=Esplit,
                native_glue_lifts=matrix(ZZ, lifts), split_glue=glue,
                observed_bilinear=bilinear_observed, hidden_bilinear=bilinear_hidden,
                unimodular_ambient_metric=bool(unimodular),
                observed_rank=r, hidden_rank=n-r)


def rational_rank(rows):
    """Independent small Fraction Gaussian elimination used by port service."""
    rows = [list(map(Fraction, row)) for row in rows]
    rank = 0
    columns = len(rows[0]) if rows else 0
    for j in range(columns):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][j]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        leading = rows[rank][j]
        rows[rank] = [value / leading for value in rows[rank]]
        for i in range(rank + 1, len(rows)):
            if rows[i][j]:
                coefficient = rows[i][j]
                rows[i] = [a - coefficient * b for a, b in zip(rows[i], rows[rank])]
        rank += 1
        if rank == len(rows):
            break
    return rank


def matrix_vector(rows, vector):
    return [sum((Fraction(a) * b for a, b in zip(row, vector)), Fraction(0)) for row in rows]


def evaluate_ports(packet, ports):
    """Pure exact execution against the packet; callers validate literals."""
    receiver = packet['reconstructive_receiver']
    F = unpack_matrix(receiver['split_integer_basis'])
    Finv = receiver['inverse_split_basis']
    U = unpack_matrix(receiver['smith_left'])
    D = packet['native_gluing']['smith_diagonal']
    hidden_operator = receiver['hidden_operator']
    receipts, hidden_columns = [], []
    for port in ports:
        coordinates = matrix_vector(Finv, port)
        observed, hidden = coordinates[:11], coordinates[11:]
        smith = matrix_vector(U, port)
        labels = [int(smith[j]) % D[j] for j in range(21) if D[j] != 1]
        dual = [sum(F[i][j] * port[i] for i in range(21)) for j in range(21)]
        projected = matrix_vector(receiver['projector'], port)
        hidden_native = [Fraction(value) - projected[j] for j, value in enumerate(port)]
        columns, current = [], hidden
        for _ in range(10):
            columns.append(current)
            current = matrix_vector(hidden_operator, current)
        local_rank = rational_rank(list(map(list, zip(*columns))))
        hidden_columns.extend(columns)
        receipts.append(dict(port=port, observed_state_coordinates=list(map(str, observed)),
                             hidden_state_coordinates=list(map(str, hidden)),
                             split_dual_load=dual, gluing_labels=labels,
                             observed_native_projection=list(map(str, projected)),
                             hidden_native_projection=list(map(str, hidden_native)),
                             hidden_dimensions_opened=local_rank,
                             integral_separate_decomposition=not any(labels)))
    new_hidden = rational_rank(list(map(list, zip(*hidden_columns))))
    return dict(ports=receipts, hidden_dimensions_opened_jointly=new_hidden,
                total_observed_dimension=11 + new_hidden,
                hidden_dimensions_remaining=10 - new_hidden,
                original_state_dimension=21, full_hidden_sidecar_retained=True,
                unit_native_metric_required=True, automatic_promotions=0)


def frozen_receiver():
    # The external service owns the packet byte pin, avoiding a circular
    # digest between this packet's producer and the packet itself. It reads
    # and checks fresh bytes and every dependency on EACH invocation.
    from theory310_metric_service import load_checked_receiver
    return load_checked_receiver()


def integer_port_certificate(value):
    """Closed-schema bounded service: up to four new native integer loads."""
    if (type(value) is not dict or set(value) != {'coefficient', 'receiver', 'ports'}
            or value['coefficient'] != 'Z' or value['receiver'] != 'native-K7-spectral-gluing'
            or type(value['ports']) is not list or not 1 <= len(value['ports']) <= 4
            or any(type(port) is not list or len(port) != 21
                   or any(type(entry) is not int or abs(entry) > 8 for entry in port)
                   for port in value['ports'])):
        raise ValueError('Z, native-K7-spectral-gluing, and1..4 literal21-word ports in−8..8 required')
    packet = frozen_receiver()
    from theory310_metric_service import PACKET_SHA256
    return dict(schema='Theory310NativeIntegerPortGluing-v1',
                coefficient='Z', receiver=value['receiver'],
                receiver_sha256=PACKET_SHA256,
                **evaluate_ports(packet, value['ports']))


def build():
    from sage.all import ZZ, QQ, matrix, vector
    data = lattice_split(*native_receiver())
    r, F, Finv = data['observed_rank'], data['F'], data['Finv']
    Go, Gh = data['Gsplit'][:r, :r], data['Gsplit'][r:, r:]
    Ko, Kh = data['Ksplit'][:r, :r], data['Ksplit'][r:, r:]
    source_paths = ['theory173-k7-incidence-carrier.json', 'theory307-metric.json',
                    'theory308-metric.json', 'theory309-metric.md', 'theory309-metric.json',
                    'apoly/theory309_metric.py', 'atlas-deltas/theory309/atlas/manifest.json',
                    'atlas-deltas/theory309/grammar-manifest.json']
    out = dict(
        schema='Theory310NativeSpectralLatticeGluing-v1', baseline=BASELINE,
        sources=[dict(path=path, sha256=file_sha(ROOT / path)) for path in source_paths],
        producer=dict(path='apoly/theory310_metric.py', sha256=file_sha(ROOT / 'apoly/theory310_metric.py')),
        native_gluing=dict(observed_rank=r, hidden_rank=21-r, index=data['index'],
                           exponent=data['exponent'], invariant_factors=data['invariant_factors'],
                           smith_diagonal=list(map(int, data['smith_D'].diagonal())),
                           projector_denominator=data['exponent'],
                           observed_gram_determinant=str(Go.det()), hidden_gram_determinant=str(Gh.det()),
                           observed_discriminant_smith=list(map(int, matrix(ZZ, Go).smith_form()[0].diagonal())),
                           hidden_discriminant_smith=list(map(int, matrix(ZZ, Gh).smith_form()[0].diagonal())),
                           ambient_metric_unimodular=True,
                           discriminant_bilinear_anti_isometry=True,
                           even_lattice_quadratic_discriminant_claimed=False),
        reconstructive_receiver=dict(
            energy=packed(data['K']), metric=packed(data['G']), external_loads=packed(data['E']),
            observed_integer_basis=packed(data['observed']), hidden_integer_basis=packed(data['hidden']),
            observed_integer_left_inverse=packed(data['observed_integer_left_inverse']),
            hidden_integer_left_inverse=packed(data['hidden_integer_left_inverse']),
            split_integer_basis=packed(F), inverse_split_basis=serial(Finv),
            smith_left=packed(data['smith_U']), smith_right=packed(data['smith_V']),
            observed_metric=packed(Go), hidden_metric=packed(Gh),
            observed_energy=packed(Ko), hidden_energy=packed(Kh), split_dual_loads=packed(data['Esplit']),
            observed_operator=serial(Go.inverse() * Ko), hidden_operator=serial(Gh.inverse() * Kh),
            projector=serial(data['projector']), native_glue_lifts=packed(data['native_glue_lifts']),
            fractional_split_glue=serial(data['split_glue']),
            observed_glue_bilinear=serial(data['observed_bilinear']),
            hidden_glue_bilinear=serial(data['hidden_bilinear']),
            observed_glue_bilinear_mod_Z=serial(data['observed_bilinear'].apply_map(lambda x: x-x.floor())),
            hidden_glue_bilinear_mod_Z=serial(data['hidden_bilinear'].apply_map(lambda x: x-x.floor()))),
        metric_reconstruction=dict(full_energy_recovered=True, full_metric_recovered=True,
                                   dual_external_loads_recovered=True, full_spectral_factors_retained=True),
        theorem_guards=dict(projector_denominator_is_quotient_exponent_not_order=True,
                            discriminant_anti_isometry_requires_integral_unimodular_ambient_metric=True,
                            integral_orthogonal_split_exists=False, native_regular_CW_inferred=False,
                            chain_homotopy_equivalence_inferred=False, ordinary_state_dimension_reduced=False),
        authority='receiver-local exact lattice reconstruction and mathematical proof; advisory',
        automatic_promotions=0)
    hidden_operator = Gh.inverse() * Kh
    char = hidden_operator.charpoly('z')
    minpoly = hidden_operator.minimal_polynomial()
    eigenspace = (hidden_operator-12*matrix.identity(QQ, 10)).right_kernel().basis_matrix().transpose()
    assert eigenspace.ncols() == 4 and minpoly.degree() == 7
    out['future_ports'] = dict(hidden_characteristic_polynomial=str(char),
                               hidden_characteristic_factorization=str(char.factor()),
                               hidden_minimal_polynomial=str(minpoly),
                               hidden_minimal_polynomial_degree=int(minpoly.degree()),
                               eigenvalue_12_eigenspace_basis=serial(eigenspace),
                               eigenvalue_12_multiplicity=4,
                               each_new_scalar_port_opens_at_most=7,
                               minimum_new_scalar_ports_to_open_all_hidden=4)
    for name, indices in [('already_observed_coordinate_ports', [0, 17, 20]), ('one_new', [1]),
                           ('two_new', [1, 2]), ('three_new', [1, 2, 7]), ('four_new', [1, 2, 7, 12])]:
        ports = [[int(j == i) for j in range(21)] for i in indices]
        out['future_ports'][name] = evaluate_ports(out, ports)
    assert [out['future_ports'][name]['hidden_dimensions_opened_jointly']
            for name in ('one_new', 'two_new', 'three_new', 'four_new')] == [7, 8, 9, 10]
    difference = [int(j == 12) - int(j == 2) for j in range(21)]
    invisible_glue = evaluate_ports(out, [difference])
    assert invisible_glue['ports'][0]['gluing_labels'] == [0] * 6
    assert invisible_glue['ports'][0]['observed_native_projection'] == ['0'] * 21
    assert invisible_glue['hidden_dimensions_opened_jointly'] == 3
    out['future_ports']['zero_gluing_label_nonzero_hidden_port'] = invisible_glue
    out['future_ports']['gluing_label_alone_does_not_determine_hidden_visibility'] = True
    return out


if __name__ == '__main__':
    print(json.dumps(build(), sort_keys=True, indent=2))
