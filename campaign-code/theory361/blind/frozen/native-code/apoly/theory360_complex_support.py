"""Complex entangled support-log data on the actual finite deck Gamma carrier.

Literal sparse matrices and Fourier blocks preserve all finite ancillary
addresses. Analytic original-clock positivity and entropy-domain conclusions
are written proofs; no diffuse extension or optimal constant is inferred.
"""
from fractions import Fraction
from itertools import product
from sage.all import CyclotomicField
from theory360_mellin import CLOCK, rational

INPUT = 'ActualComplexDeckSupportInput360'
OUTPUT = 'ActualComplexDeckSupportConstruction360'
GROUP = tuple(product(range(3), repeat=4))
FIELD = CyclotomicField(12)
ZETA = FIELD.gen()
I = ZETA**3
OMEGA = ZETA**4
SQRT3 = ZETA + ZETA**-1


def encode(value):
    coefficients = list(FIELD(value))
    return [str(x) for x in coefficients] + ['0']*(4-len(coefficients))


def vertex_index(vertex):
    return sum(x*3**(3-j) for j, x in enumerate(vertex))


def moved_index(index, shift):
    return vertex_index(tuple((a+b) % 3 for a, b in zip(GROUP[index], shift)))


def fixture(n=2):
    return dict(input_sort=INPUT, automatic_promotions=0, n=n,
                group='C3^4', displacement=[1, 0, 0, 0],
                amplitudes=['1', '1', '1'], clock=CLOCK, time='1/2',
                trace='Tr/(81*n)', coefficients='Q(i) inside Q(zeta12)',
                epsilon='0', source_card_cast=False)


def multiply(a, b):
    rows = {}
    for (r, c), value in b.items(): rows.setdefault(r, []).append((c, value))
    result = {}
    for (r, k), left in a.items():
        for c, right in rows.get(k, []):
            result[r, c] = result.get((r, c), FIELD(0)) + left*right
    return {key: value for key, value in result.items() if value}


def packet_matrix(entries):
    return [{'row': r, 'column': c, 'value': encode(value)}
            for (r, c), value in sorted(entries.items())]


def construct(packet):
    if type(packet) is not dict or set(packet) != set(fixture()) or packet['input_sort'] != INPUT:
        raise ValueError('literal complex deck support fields required')
    if type(packet['automatic_promotions']) is not int or packet['automatic_promotions'] != 0 or packet['source_card_cast'] is not False:
        raise ValueError('strict literal authority guard')
    if packet['group'] != 'C3^4' or packet['clock'] != CLOCK or packet['trace'] != 'Tr/(81*n)':
        raise ValueError('actual group, original clock and normalized trace required')
    if packet['coefficients'] != 'Q(i) inside Q(zeta12)' or packet['epsilon'] != '0':
        raise ValueError('actual complex rank-deficient coefficient/support receiver required')
    n = packet['n']
    if type(n) is not int or n < 2 or n.bit_length() > 256:
        raise ValueError('literal finite ancillary integer>=2 in256bit budget')
    g = packet['displacement']
    if type(g) is not list or len(g) != 4 or any(type(x) is not int or not 0 <= x < 3 for x in g) or not any(g):
        raise ValueError('actual nonzero deck displacement required')
    raw = packet['amplitudes']
    if type(raw) is not list or len(raw) != 3:
        raise ValueError('three positive rational literal amplitudes required')
    alpha, beta, gamma = map(rational, raw)
    time = rational(packet['time'])
    if min(alpha, beta, gamma) <= 0 or time < 0 or time > 16:
        raise ValueError('positive amplitudes and clocktime0..16 required')
    norm = alpha*alpha + beta*beta + gamma*gamma
    dimension = 81*n
    factor = FIELD(Fraction(dimension, 1)/norm)
    vector = {0: FIELD(alpha), n*vertex_index(g): I*FIELD(beta), 1: FIELD(gamma)}
    rho = {(r, c): factor*a*b.conjugate() for r, a in vector.items() for c, b in vector.items()}
    sigma = {}
    for shift in GROUP:
        for (r, c), value in rho.items():
            rv, ra = divmod(r, n); cv, ca = divmod(c, n)
            key = (n*moved_index(rv, shift)+ra, n*moved_index(cv, shift)+ca)
            sigma[key] = sigma.get(key, FIELD(0)) + value/81
    sigma = {key: value for key, value in sigma.items() if value}
    normalized_trace = sum(value for (r, c), value in rho.items() if r == c)/dimension
    assert normalized_trace == 1
    assert sum(value for (r, c), value in sigma.items() if r == c)/dimension == 1
    assert multiply(rho, rho) == {key: dimension*value for key, value in rho.items()}
    commutator_left, commutator_right = multiply(rho, sigma), multiply(sigma, rho)
    commutator = {key: commutator_left.get(key, FIELD(0))-commutator_right.get(key, FIELD(0))
                  for key in set(commutator_left) | set(commutator_right)}
    commutator = {key: value for key, value in commutator.items() if value}
    assert commutator
    rational_lower = n*((alpha-beta)**2 + gamma**2)/norm
    assert rational_lower > 0
    frames, blocks, eigenvalues = [], [], {}
    for character in GROUP:
        residue = sum(k*x for k, x in zip(character, g)) % 3
        w = [FIELD(alpha)+I*FIELD(beta)*OMEGA**(-residue), FIELD(gamma)]
        length = sum(x*x.conjugate() for x in w)
        block = [[FIELD(Fraction(n, 1)/norm)*a*b.conjugate() for b in w] for a in w]
        projector = [[a*b.conjugate()/length for b in w] for a in w]
        for a in range(2):
            for b in range(2):
                assert sum(projector[a][k]*projector[k][b] for k in range(2)) == projector[a][b]
                assert projector[a][b] == projector[b][a].conjugate()
        eigenvalue = FIELD(Fraction(n, 1)/norm)*length
        assert block[0][0]+block[1][1] == eigenvalue
        assert block[0][0]*block[1][1]-block[0][1]*block[1][0] == 0
        encode_key = tuple(encode(eigenvalue))
        eigenvalues[encode_key] = eigenvalues.get(encode_key, 0)+1
        frames.append({'character': list(character), 'phase_residue': residue,
                       'unnormalized_fourier_vector': [encode(x) for x in w]})
        blocks.append({'character': list(character), 'eigenvalue': encode(eigenvalue),
                       'expected_density_2x2': [[encode(x) for x in row] for row in block],
                       'support_projector_2x2': [[encode(x) for x in row] for row in projector]})
    assert len(eigenvalues) == 3 and sorted(eigenvalues.values()) == [27, 27, 27]
    assert sum(FIELD(list(map(Fraction, value)))*count for value, count in eigenvalues.items()) == dimension
    # Every actual Fourier coherence is represented by its pair of literal
    # characters and one of the five original clock multipliers. No dense
    #81n matrix or identity is allocated.
    templates = []
    frame_types = [[FIELD(alpha)+I*FIELD(beta)*OMEGA**(-r), FIELD(gamma)] for r in range(3)]
    for r in range(3):
        for s in range(3):
            templates.append({'phase_pair': [r, s], 'coefficient_2x2':
                              [[encode(FIELD(Fraction(n, 1)/norm)*a*b.conjugate()) for b in frame_types[s]] for a in frame_types[r]]})
    coherence_counts = [0]*5
    for left in GROUP:
        for right in GROUP:
            weight = sum(a != b for a, b in zip(left, right))
            coherence_counts[weight] += 1
    assert coherence_counts == [81*x for x in (1, 8, 24, 32, 16)]
    spectral_terms = []
    for value, count in sorted(eigenvalues.items()):
        eigenvalue = FIELD(list(map(Fraction, value)))
        spectral_terms.append({'sigma_eigenvalue': list(value), 'multiplicity': count,
                               'rho_log_sigma_weight': encode(eigenvalue/(3*n))})
    return dict(accepted=True, input_sort=INPUT, output_sort=OUTPUT, automatic_promotions=0,
                n=n, dimension=dimension, displacement=g, amplitudes=raw,
                clock_time=str(time), coefficient_field='Q(zeta12), fixed canonical embedding',
                density=packet_matrix(rho), expected_density=packet_matrix(sigma),
                normalized_trace='1', pure_density_eigenvalue=str(dimension), pure_density_rank=1,
                expected_density_rank=81, common_ambient_kernel_dimension=dimension-81,
                expected_density_positive_spectrum=spectral_terms,
                expected_density_rational_gap=str(rational_lower),
                commutator_with_expectation=packet_matrix(commutator), noncommuting=True,
                entangled_schmidt_rank=2,
                support_containment='rho<=81*E(rho), by actual81positive conjugates includingidentity',
                support_log_density='log(81*n)*rho/(81*n) on support; zero extension is support convention',
                relative_entropy='log(81*n)-sum rho_log_sigma_weight*log(sigma_eigenvalue)',
                fourier_frames=frames, expected_fourier_blocks=blocks,
                gamma_coherence_templates=templates,
                original_gamma_coherence_rule='for charactersk,l use phase residues and multiplier exp(-time*Psi(3*Hamming(k,l)))',
                multiplier_lambdas=[0, 3, 6, 9, 12], coherence_pair_counts=coherence_counts,
                gamma_density_rank=81 if time > 0 else 1,
                positive_time_support='equals support E(rho); original positive heat-mixture orbit spans81',
                initial_right_entropy_production='+infinity',
                positive_time_entropy_production='finite on the common finite support; value not computed',
                finite_initial_support_log_generator_pairing=False,
                global_best_complete_constant_claimed=False, dense_identity_allocated=False,
                authority='exact complex finite matrices/eigenvalues/projectors; written original-clock positivity and entropy-domain proofs separate',
                guards=['literal finiteC3^4 deck carrier and retainedn*vertex+ancilla addresses',
                        'rank deficiency retained; logarithms on exact support',
                        'actual original five-block Gamma clock, not scalarrefresh',
                        'this actual entangled3entry family, not arbitrary complexdensity or diffuse receiver'],
                residuals=['general complex Gram/support-log producer', 'global optimal complete entropy constant',
                           'actual infinite/diffuse domain and trace adapter'], native_benchmark_output=False)


receive_packet = construct
