"""Boundary-aware weak gluing on the actual inherited A1 Dirichlet domain.

The native output binds forcing, trace quotient, variational lift and estimates
to the written Hilbert-space proof.  It emits neither a solution function nor
evaluated native flux.  The exact finite Schur model is a separate companion.
"""
from copy import deepcopy
from fractions import Fraction as Q

from theory329_metric import rational
from theory330_metric import dirichlet_forcing


def boundary_flux_gluing(radius='1/16', scale='1', patch_id=0, forcing=None):
    native = dirichlet_forcing(radius, scale, patch_id, forcing)
    a = Q(native['a'])
    M = Q(native['W_eigenvalue_upper_bound'])
    c = Q(native['W_eigenvalue_lower_bound'])
    C2 = Q(native['poincare_squared'])
    F2 = Q(native['forcing_L2_norm_squared_upper_bound'])
    supplied = native['supplied_forcing']
    constant = None
    if supplied['kind'] == 'polynomial':
        terms = supplied['terms']
        if not terms:
            constant = Q(0)
        elif len(terms) == 1 and terms[0]['exponents'] == [0, 0, 0, 0]:
            constant = Q(terms[0]['coefficient'])
    defect = {
        'functional': 'g(s)=q_minus^0(s)+q_plus^0(s)=-integral_Omega f*H(s)*D dxdy dpdq',
        'evaluated_native_flux_emitted': False,
        'nonzero_status': 'not decided for this forcing; exact functional retained',
        'uncorrected_patch_gluing_is_solution': None}
    if constant == 0:
        defect.update({'nonzero_status': 'zero by zero forcing and uniqueness',
                       'uncorrected_patch_gluing_is_solution': True})
    elif constant is not None:
        defect.update({
            'nonzero_status': 'proved nonzero for independently supplied nonzero constant forcing',
            'uncorrected_patch_gluing_is_solution': False,
            'native_positive_trace': 't_b=gamma[b(2*e/a)*b(2*r)], b(s)=exp(-1/(1-s)) for s<1, else0',
            'pairing_formula': '-constant*integral_Omega H(t_b)*D dxdy dpdq',
            'pairing_strict_sign': 'negative' if constant > 0 else 'positive',
            'nonzero_proof': 'the negative part of H(t_b) lies in ker(gamma); harmonic orthogonality forces it to vanish, and nonzero trace forces H(t_b) not to vanish'})
    return {
        'schema': 'Theory331A1BoundaryFluxGluing-v1',
        'baseline': '0a9383c1ad20cd315671ee4c04470e5b1becb870',
        'role': 'reused specialist, conditioned/nonblind; not a fresh benchmark or corpus reader',
        'carrier': native['carrier'],
        'radius': native['radius'], 'scale': native['scale'],
        'patch_id': native['patch_id'], 'a': str(a),
        'domain': native['domain'],
        'subdomains': {'minus': 'Omega_minus=Omega intersect {x<0}',
                       'plus': 'Omega_plus=Omega intersect {x>0}'},
        'interface': 'Gamma={x=0,y^2<a,p^2+q^2<1}',
        'interface_outward_normals': {'minus': '+dx', 'plus': '-dx'},
        'actual_interface_conormal': 'q_minus=d*u_x-y*q*(1+2*r)*u_p+y*p*(1+2*r)*u_q; q_plus is the negative of this expression for its own u',
        'interface_conormal_scope': 'formula for smooth fields; actual weak solutions use H(div) normal traces restricted through the admissible trace quotient',
        'exceptional_curve_not_removed': True,
        'outer_boundary': native['boundary'],
        'whole_domain_solution_space': native['solution_space'],
        'patch_zero_trace_solution_spaces': 'H0^1(Omega_minus) and H0^1(Omega_plus), including zero trace on Gamma',
        'V0': 'ker(gamma)=zero_extend(H0^1(Omega_minus)) direct-sum zero_extend(H0^1(Omega_plus))',
        'trace_space': 'T=H0^1(Omega)/ker(gamma), identified with gamma(H0^1(Omega)); no unrestricted H^(1/2)(Gamma) replacement',
        'trace_energy_norm_squared': '||t||_T^2=inf_{gamma(v)=t} E(v)=E(H(t))',
        'trace_gradient_norm_squared': '||t||_grad^2=inf_{gamma(v)=t} integral_Omega |grad(v)|^2 dx',
        'harmonic_lift': 'H(t) is the unique lift orthogonal to V0 for B; its restrictions are variationally harmonic with common trace t and zero outer trace',
        'patch_zero_trace_solve': 'u0=u_minus^0 glued to u_plus^0 in V0; B(u0,w)=L_f(w) for every w in V0',
        'DtN_operators': 'N_minus(t)(s)=B_minus(H_minus(t),H_minus(s)); likewise plus',
        'Schur_operator': 'S=N_minus+N_plus; <S*t,s>=B(H(t),H(s))',
        'Schur_equation': 'S*t=-g, where g=q_minus^0+q_plus^0',
        'corrected_solution': 'u=u0+H(t), t=-S^-1*g',
        'corrected_flux': 'q_minus=q_minus^0+N_minus*t; q_plus=q_plus^0+N_plus*t',
        'corrected_internal_residual': 'q_minus+q_plus=g+S*t=0 in T dual',
        'gluing_equivalence': 'patch weak solutions with zero outer trace give the whole-domain H0^1 weak solution iff their Gamma traces match and their outward conormal fluxes sum to zero',
        'weak_equation': native['weak_equation'],
        'positive_Laplacian': native['positive_Laplacian'],
        'density_lower_bound': native['density_lower_bound'],
        'density_upper_bound': native['density_upper_bound'],
        'W_eigenvalue_lower_bound': str(c), 'W_eigenvalue_upper_bound': str(M),
        'poincare_squared': str(C2),
        'trace_norm_comparison': 'c*||t||_grad^2 <= ||t||_T^2 <= M*||t||_grad^2',
        'Schur_trace_energy_operator_norm': '1',
        'Schur_inverse_trace_energy_operator_norm': '1',
        'Schur_gradient_trace_operator_norm_upper_bound': str(M),
        'Schur_inverse_gradient_trace_operator_norm_upper_bound': str(1/c),
        'individual_DtN_energy_coercivity_lower_bound': str(1/(1+M/c)),
        'individual_DtN_energy_coercivity_proof': 'reflect a half-domain competitor geometrically; use c*Id<=W<=M*Id, not an assumed metric reflection isometry',
        'supplied_forcing': deepcopy(supplied),
        'forcing_constructed_as_Laplacian_of_potential': False,
        'forcing_geometric_integral': deepcopy(native['forcing_geometric_integral']),
        'forcing_L2_norm_squared': deepcopy(native['forcing_L2_norm_squared']),
        'forcing_L2_norm_squared_upper_bound': str(F2),
        'uncorrected_internal_defect': defect,
        'interface_defect_dual_energy_norm_squared_upper_bound': str(C2*F2),
        'interface_trace_energy_norm_squared_upper_bound': str(C2*F2),
        'harmonic_lift_gradient_squared_upper_bound': str(C2*F2/c),
        'patch_zero_trace_energy_upper_bound': str(C2*F2),
        'whole_solution_energy_upper_bound': str(C2*F2),
        'whole_solution_L2_norm_squared_upper_bound': str(C2*C2*F2),
        'whole_solution_L2_inverse_operator_norm_upper_bound': str(C2),
        'orthogonal_energy_identity': 'E(u)=E(u0)+E(H(t))',
        'forcing_stability': 'E(u_f-u_h)<=CP^2*||f-h||_g^2; ||u_f-u_h||_g<=CP^2*||f-h||_g',
        'outer_total_flux': {'formula': '<q_outer,1>=-integral_Omega f*dV_g',
                             'negative_of_geometric_integral': deepcopy(native['forcing_geometric_integral'])},
        'outer_harmonic_moment_flux_identity': native['harmonic_moment_flux_identity'],
        'zero_extension_distribution': '-div(1_Omega*W*grad(u))=1_Omega*D*f+q_outer supported on the outer boundary; the internal Gamma term cancels',
        'outer_flux_evaluated_as_function': False,
        'unique_weak_solution_defined': True,
        'solution_function_emitted': False, 'numerical_PDE_solver_claimed': False,
        'graph_connectivity_alone_certifies_coercivity': False,
        'unrestricted_Half_Sobolev_trace_space_claimed': False,
        'zero_extension_is_global_green_solution': False,
        'global_gap_Ricci_flatness_or_Kahler_claimed': False,
        'analytic_authority': 'written receiver-local Hilbert-space and weak-trace proof, pending main adjudication; not kernel-checked analysis',
        'theorem_scope': 'every real L2(Omega,dV_g) forcing; the service binds the inherited bounded polynomial/bump encodings',
        'local_operator_certificate': deepcopy(native['local_operator_certificate']),
        'automatic_promotions': 0}


def _patch_matrix(matrix):
    if (type(matrix) is not list or len(matrix) != 2 or
            any(type(row) is not list or len(row) != 2 for row in matrix)):
        raise ValueError('literal two-by-two interior/interface matrix required')
    entries = [[rational(v) for v in row] for row in matrix]
    if any(abs(v) > 16 for row in entries for v in row):
        raise ValueError('bounded exact finite matrix entries required')
    a, b, c = entries[0][0], entries[0][1], entries[1][1]
    if entries[1][0] != b or a <= 0 or a*c-b*b <= 0:
        raise ValueError('symmetric positive definite patch form required; connectivity alone is insufficient')
    return a, b, c


def _patch_load(load):
    if type(load) is not list or len(load) != 2:
        raise ValueError('literal interior/interface load pair required')
    values = [rational(v) for v in load]
    if any(abs(v) > 16 for v in values):
        raise ValueError('bounded independent exact load entries required')
    return values


def finite_schur(matrix_minus, matrix_plus, load_minus, load_plus):
    """One interior variable per patch and one common interface variable."""
    am, bm, cm = _patch_matrix(matrix_minus)
    ap, bp, cp = _patch_matrix(matrix_plus)
    fm, lm = _patch_load(load_minus)
    fp, lp = _patch_load(load_plus)
    wm, wp = fm/am, fp/ap
    nm, np = cm-bm*bm/am, cp-bp*bp/ap
    S = nm+np
    gm, gp = bm*wm-lm, bp*wp-lp
    g = gm+gp
    t = -g/S
    um, up = wm-bm*t/am, wp-bp*t/ap
    qm, qp = gm+nm*t, gp+np*t
    K = [[am, Q(0), bm], [Q(0), ap, bp], [bm, bp, cm+cp]]
    u, F = [um, up, t], [fm, fp, lm+lp]
    residual = [sum(K[i][j]*u[j] for j in range(3))-F[i] for i in range(3)]
    E = sum(u[i]*K[i][j]*u[j] for i in range(3) for j in range(3))
    E0, EH = am*wm*wm+ap*wp*wp, S*t*t
    if any(residual) or qm+qp or E != E0+EH:
        raise ArithmeticError('exact Schur/gluing identity failed')
    return {
        'schema': 'Theory331FiniteSchurCompanion-v1',
        'scope': 'exact finite variational companion, not the native A1 PDE solution or evaluated DtN',
        'patch_zero_trace_interior_values': [str(wm), str(wp)],
        'patch_DtN': [str(nm), str(np)], 'Schur': str(S),
        'uncorrected_outward_fluxes': [str(gm), str(gp)],
        'uncorrected_internal_defect': str(g),
        'matching_interface_value': str(t),
        'corrected_interior_values': [str(um), str(up)],
        'corrected_outward_fluxes': [str(qm), str(qp)],
        'outward_flux_sum': str(qm+qp),
        'wrong_same_coorientation_difference': str(qm-qp),
        'assembled_matrix': [[str(v) for v in row] for row in K],
        'assembled_load': [str(v) for v in F],
        'assembled_equation_residual': [str(v) for v in residual],
        'energy': str(E), 'zero_trace_patch_energy': str(E0),
        'harmonic_correction_energy': str(EH),
        'energy_identity_residual': str(E-E0-EH),
        'native_solution_function_emitted': False,
        'native_flux_evaluated': False,
        'automatic_promotions': 0}


def fixture(mode='boundary-flux-gluing'):
    if mode == 'boundary-flux-gluing':
        return {
            'mode': mode, 'receiver': 'actual-A1-Omega-interface-weak',
            'coefficient': 'real-L2-with-exact-rational-forcing-encoding',
            'metric': 'inherited-A1-Euclidean-plus-Fubini-Study',
            'radius': '1/16', 'scale': '1', 'patch_id': 0,
            'outer_boundary_condition': 'H0^1-zero-trace',
            'interface': 'x=0',
            'orientation': {'minus_outward_normal': '+dx', 'plus_outward_normal': '-dx'},
            'trace_space': 'quotient-of-H0^1-Omega-by-zero-interface-trace',
            'mean_condition': 'none',
            'forcing': {'kind': 'polynomial', 'terms': [
                {'exponents': [0, 0, 0, 0], 'coefficient': '1'}]}}
    if mode == 'finite-schur-companion':
        return {
            'mode': mode, 'receiver': 'exact-finite-two-patch-Schur-companion',
            'coefficient': 'canonical-rational-strings',
            'orientation': 'outward-fluxes-add',
            'matrix_minus': [['2', '-1'], ['-1', '2']],
            'matrix_plus': [['3', '-1'], ['-1', '2']],
            'load_minus': ['1', '0'], 'load_plus': ['2', '0']}
    raise ValueError('unsupported native interface/finite companion mode')


def receive_packet(packet):
    if type(packet) is not dict or type(packet.get('mode')) is not str:
        raise ValueError('literal named boundary-aware metric packet required')
    mode = packet['mode']
    expected = fixture(mode)
    variable = {
        'boundary-flux-gluing': {'radius', 'scale', 'patch_id', 'forcing'},
        'finite-schur-companion': {'matrix_minus', 'matrix_plus', 'load_minus', 'load_plus'}}[mode]
    if set(packet) != set(expected) or any(
            type(packet[k]) is not type(expected[k]) or packet[k] != expected[k]
            for k in set(expected)-variable):
        raise ValueError('changed domain, metric, trace, orientation, coefficient, boundary or mean guard')
    if mode == 'boundary-flux-gluing':
        if type(packet['forcing']) is not dict:
            raise ValueError('a literal independently supplied forcing dictionary is required')
        result = boundary_flux_gluing(packet['radius'], packet['scale'], packet['patch_id'], packet['forcing'])
    else:
        result = finite_schur(packet['matrix_minus'], packet['matrix_plus'], packet['load_minus'], packet['load_plus'])
    return {'input': deepcopy(packet), 'result': deepcopy(result), 'automatic_promotions': 0}


def certificate():
    bump = fixture()
    bump['forcing'] = {'kind': 'harmonic-moment-bump', 'amplitude': '1'}
    return {
        'schema': 'Theory331MetricEvidence-v1',
        'role': 'reused specialist, nonblind',
        'native_constant_forcing': receive_packet(fixture()),
        'inherited_moment_hostile_with_outer_flux_retained': receive_packet(bump),
        'finite_schur_companion': receive_packet(fixture('finite-schur-companion')),
        'automatic_promotions': 0}
