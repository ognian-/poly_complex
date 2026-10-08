"""Exact fixed-algebra-relative entropy constructions for the native M_81 clock.

Matrices and admitted densities are exact Q(zeta_3) constructions. Matrix logs
and the actual Gamma clock remain symbolic. The analytic proof is separate;
this producer never promotes an atlas claim or evaluates a Gamma function.
"""
from argparse import ArgumentParser
from collections import Counter
from copy import deepcopy
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path

import theory354_clock as clock

ROOT = Path(__file__).resolve().parents[1]
BASELINE = "52bd98d4025c07a32714eeb6282bd5df09f7ed95"
SCHEMA = "Theory355FixedAlgebraEntropyInput-v1"
INPUT_SORT = "Theory355FixedAlgebraEntropyInput"
OUTPUT_SORT = "Theory355FixedAlgebraEntropyConstruction"
MODES = ("conditional-expectation", "relative-entropy", "entropy-dissipation",
         "entropy-decay", "nonprimitive-hostile")
DEPENDENCIES = {
    "apoly/theory354_clock.py": "5e6292b3afe04c91b00d8c44dcb5fe5065e082a38be4e39baaec0ad7b9169d4f",
    "theory354-clock.md": "5e03815ca8ab8d9a70d2added6d91d259c204b7251eb6fad93b7f72c745e3ebe",
    "theory354-main-integration.md": "31c35fccc1a0d487addb1eb5cc6b087353048032c7a2780a38f61a4226b14b23",
    "theory353-levy.md": "ca1d63419735586b42241c9f161c0f6275d636cad3ae29a1f37c9973a99d61e7",
    "apoly/theory353_levy.py": "124d652ba495f4bd5cb3ce7bb226311aad7af595da2bc17e50601762a87c3e60",
    "theory355-blind-halo.json": "d1d9581ab16d5c1c813e49143b15c7fa522bf07b9274f2ba858bee638ace22d0",
}
INGRESS = dict(canonical_rational_string_length=64, numerator_bound=10**6,
               denominator_bound=10**6, factor_columns_interval="[1,81]",
               factor_nonzero_entries_bound=256, matrix_addresses=81,
               u_interval="[0,64]", derived_matrix_entries_bound=6561,
               derived_arithmetic_capped=False)
Q, ZERO, ONE = clock.Q3, clock.ZERO, clock.ONE
V, INDEX = clock.VERTICES, clock.INDEX
RATE_LOWER = F(19, 288)*F(7, 24)**4
DECAY_LOWER = 81*RATE_LOWER
MIN_RATE_PSI = (F(4, 81), F(-2, 27), F(4, 81), F(-1, 81))
DOEBLIN_PSI = tuple(81*c for c in MIN_RATE_PSI)


def verify_dependencies():
    for path, digest in DEPENDENCIES.items():
        if sha256((ROOT/path).read_bytes()).hexdigest() != digest:
            raise ValueError("changed finite entropy dependency: "+path)
    # The native law/proof is a necessary new-proof input; this checks digests,
    # not old incidence/top-cycle computations.
    clock.verify_dependencies()


def rational(value, name, nonnegative=False):
    if type(value) is not str or len(value) > 64:
        raise ValueError("bounded canonical rational string: "+name)
    try:
        result = F(value)
    except (ValueError, ZeroDivisionError):
        raise ValueError("canonical rational string: "+name) from None
    if (str(result) != value or abs(result.numerator) > 10**6 or
            result.denominator > 10**6 or (nonnegative and result < 0)):
        raise ValueError("bounded canonical rational string: "+name)
    return result


def decode_q(value):
    if type(value) is not list or len(value) != 2:
        raise ValueError("Q(zeta3) coefficient [canonical a,canonical b]")
    return Q(rational(value[0], "coefficient-a"), rational(value[1], "coefficient-b"))


def identity():
    return {(i, i): ONE for i in range(81)}


def entries(x):
    return [[i, j, clock.encode(c)] for (i, j), c in sorted(x.items())]


def xadjoint(x):
    clock.sparse_matrix_guard(x)
    return {(j, i): clock.asq(c).conjugate() for (i, j), c in x.items()}


def xmultiply(x, y):
    clock.sparse_matrix_guard(x); clock.sparse_matrix_guard(y)
    by_row = {}
    for (i, j), c in y.items():
        by_row.setdefault(i, []).append((j, clock.asq(c)))
    result = {}
    for (i, k), a in x.items():
        for j, b in by_row.get(k, []):
            result[i, j] = result.get((i, j), ZERO)+clock.asq(a)*b
    return {ij: c for ij, c in result.items() if c}


def displacement(i, j):
    return tuple((a-b) % 3 for a, b in zip(V[i], V[j]))


def expectation(x):
    """Literal 1/81 simultaneous translation average, grouped by actual orbits."""
    clock.sparse_matrix_guard(x)
    orbit = {}
    for (i, j), c in x.items():
        d = displacement(i, j)
        orbit[d] = orbit.get(d, ZERO)+clock.asq(c)/81
    result = {}
    for d, c in orbit.items():
        if c:
            for j, i in enumerate(clock.permutation(d)):
                result[i, j] = c
    return result


def factor_fixture():
    # This is a genuinely noncommutative faithful density, not a diagonal
    # probability vector: b=e0+zeta*e1, H=I+b b*, rho=81H/83.
    return dict(kind="gram-plus-identity", columns=1,
                entries=[[0, 0, ["1", "0"]], [1, 0, ["0", "1"]]], epsilon="1")


def fixed_factor_fixture():
    # B=I+(1/2)U_(0,0,0,1), a sparse actual translation polynomial.
    p = clock.permutation((0, 0, 0, 1))
    es = [[i, i, ["1", "0"]] for i in range(81)]
    es += [[p[i], i, ["1/2", "0"]] for i in range(81)]
    return dict(kind="gram-plus-identity", columns=81, entries=es, epsilon="0")


def factor_rank(columns):
    """Exact sparse column elimination; no spectral tolerance or float rank."""
    pivots = {}
    for column in columns:
        column = dict(column)
        while column:
            pivot = min(column)
            if pivot not in pivots:
                value = column[pivot]
                pivots[pivot] = {i: c/value for i, c in column.items()}
                break
            value = column[pivot]
            for i, c in pivots[pivot].items():
                new = column.get(i, ZERO)-value*c
                if new:
                    column[i] = new
                else:
                    column.pop(i, None)
    return len(pivots)


def density(factor):
    if (type(factor) is not dict or
            set(factor) != {"kind", "columns", "entries", "epsilon"} or
            type(factor["kind"]) is not str or factor["kind"] != "gram-plus-identity"):
        raise ValueError("exact native Gram-plus-identity factor packet")
    k = factor["columns"]
    if type(k) is not int or not 1 <= k <= 81:
        raise ValueError("literal factor column count1..81")
    es = factor["entries"]
    if type(es) is not list or len(es) > 256:
        raise ValueError("at most256 nonzero exact factor entries")
    epsilon = rational(factor["epsilon"], "epsilon", nonnegative=True)
    columns, seen = [dict() for _ in range(k)], set()
    for record in es:
        if (type(record) is not list or len(record) != 3 or
                type(record[0]) is not int or not 0 <= record[0] < 81 or
                type(record[1]) is not int or not 0 <= record[1] < k):
            raise ValueError("literal factor row0..80 and column address")
        i, j, value = record
        coefficient = decode_q(value)
        if not coefficient or (i, j) in seen:
            raise ValueError("nonzero unique factor entries")
        seen.add((i, j)); columns[j][i] = coefficient
    gram, norm = {}, F(0)
    for column in columns:
        for i, a in column.items():
            norm += (a*a.conjugate()).a
            for j, b in column.items():
                gram[i, j] = gram.get((i, j), ZERO)+a*b.conjugate()
    gram = {ij: c for ij, c in gram.items() if c}
    normalizer = epsilon+norm/81
    if normalizer <= 0:
        raise ValueError("nonzero positive-semidefinite Gram density")
    rho = clock.xscale(1/normalizer, clock.xadd(gram, identity(), Q(epsilon)))
    sigma = expectation(rho)
    if (clock.normalized_trace(rho) != ONE or clock.normalized_trace(sigma) != ONE or
            xadjoint(rho) != rho or xadjoint(sigma) != sigma):
        raise ArithmeticError("exact normalized Hermitian Gram density")
    rank = 81 if epsilon > 0 else factor_rank(columns)
    fourier = []
    # E rho is diagonal on the actual unitary characters chi(v)/9. Its exact
    # eigenvalues are rational norms of the admitted Q(zeta3) factor columns.
    for chi in V:
        eigen = epsilon
        for column in columns:
            amplitude = sum((clock.character(chi, V[i]).conjugate()*c
                             for i, c in column.items()), ZERO)
            square = amplitude*amplitude.conjugate()
            if square.b or square.a < 0:
                raise ArithmeticError("exact positive character-factor norm")
            eigen += square.a/81
        eigen /= normalizer
        fourier.append(dict(character=chi, eigenvalue=eigen))
    if sum(e["eigenvalue"] for e in fourier) != 81:
        raise ArithmeticError("actual normalized Fourier expectation trace")
    sigma_rank = sum(e["eigenvalue"] > 0 for e in fourier)
    rho_functional = dict(kind="symbolic-matrix-functional-calculus",
                         expression="tau(rho*log(rho)); 0*log(0)=0")
    if k == 1 and norm > 0:
        high, low = (epsilon+norm)/normalizer, epsilon/normalizer
        projector = clock.xscale(1/norm, gram)
        rho_functional = dict(kind="exact-rank-one-perturbation",
            positive_projector=entries(projector), high_eigenvalue=high,
            high_multiplicity=1, low_eigenvalue=low, low_multiplicity=80,
            expression="(high*log(high)+80*low*log(low))/81; 0*log(0)=0",
            matrix_log="log(low)*I+(log(high)-log(low))*P" if low > 0 else
                       "log(high)*P on support(P); no finite full-matrix log")
    return dict(rho=rho, sigma=sigma, factor_columns=columns,
                epsilon=epsilon, normalization=normalizer, gram_trace_norm=norm,
                rho_rank=rank, sigma_rank=sigma_rank, fourier=fourier,
                rho_functional=rho_functional,
                faithful_on_sigma_support=(rank == sigma_rank))


def symbolic_entropy(data):
    multiplicities = Counter(e["eigenvalue"] for e in data["fourier"])
    exact_value = "F(rho)-F(sigma)"
    if data["rho"] == data["sigma"]:
        exact_value = "0"
    elif data["rho_rank"] == 1 and data["sigma"] == identity():
        exact_value = "log(81)"
    return dict(definition="D_tau(rho||sigma)=tau(rho*(log(rho)-log(sigma)))",
        sigma="E(rho)", conditional_identity="D_tau(rho||E(rho))=F(rho)-F(E(rho))",
        F="F(A)=tau(A*log(A)), with0*log0=0",
        value=exact_value,
        rho_functional=data["rho_functional"],
        sigma_functional=dict(kind="exact-rational-character-spectrum",
            terms=[dict(eigenvalue=e, multiplicity=m) for e, m in sorted(multiplicities.items())],
            expression="sum_(lambda>0) multiplicity*lambda*log(lambda)/81"),
        finite_for_every_admitted_density=True,
        support_guard="E(rho)>=rho/81; supp(rho)<=supp(E(rho))",
        nonnegative=True, equality_guard="D=0 iff rho=E(rho)",
        upper_bound="log(81)", upper_bound_sharp=True,
        upper_bound_proof="E(rho)>=rho/81 and resolvent-proved matrix-log order monotonicity",
        normalization="tau(rho)=tau(sigma)=1; tau=Tr81/81")


def density_receipt(data):
    return dict(actual_rho=entries(data["rho"]), actual_E_rho=entries(data["sigma"]),
        positivity_certificate="rho=(B B*+epsilon I)/tau(B B*+epsilon I)",
        normalization=data["normalization"], epsilon=data["epsilon"],
        rho_rank=data["rho_rank"], E_rho_rank=data["sigma_rank"],
        faithful_on_E_support=data["faithful_on_sigma_support"],
        trace_rho=clock.normalized_trace(data["rho"]), trace_E_rho=clock.normalized_trace(data["sigma"]),
        actual_character_eigenvalues=data["fourier"],
        matrix_coefficient_encoding="[a,b]=a+b*zeta3; zeta3^2+zeta3+1=0")


def rate_receipt():
    return dict(off_identity_rates=[dict(vertex=v, Hamming_weight=clock.weight(v),
                  Psi_coefficients=tuple(-clock.projector_kernel(s, v) for s in range(1, 5)),
                  positive_integral="integral_0^infinity h_t(v)*k(t)dt") for v in V[1:]],
        identity_is_not_a_jump_rate=True,
        identity_rate_integral_diverges=True,
        generator_identity_coefficient="-sum_(v!=0)q(v)",
        strict_shell_order="q1>q2>q3>q4>0; A(t)>B(t)>0 for t>0",
        exact_minimum_shell=4, minimum_attained_at_vertices=16,
        min_rate_Psi_coefficients=MIN_RATE_PSI,
        min_rate_rational_lower=RATE_LOWER,
        Doeblin_rate_Psi_coefficients=DOEBLIN_PSI,
        Doeblin_rate_expression="c=81*q4=4*Psi(3)-6*Psi(6)+4*Psi(9)-Psi(12)",
        Doeblin_rate_rational_lower=DECAY_LOWER,
        rational_bound_certificate=dict(t_interval=["1", "2"], x_interval=["0", "1/2"],
            exp_minus_3t_upper="1/8", heat_all_vertices_lower=F(7, 24)**4,
            density_integral_lower="(1/4)*integral_0^(1/2)(1-x-(8/3)*x^2)dx",
            density_all_t_in_interval_lower=F(19, 288)),
        numerical_Gamma_evaluation=False)


def faithful_witness_production(data):
    """Actual translated rank-one log witness; exact rational times log(3)."""
    if data["rho_functional"]["kind"] != "exact-rank-one-perturbation":
        return None
    if data["epsilon"] <= 0:
        return None
    column = data["factor_columns"][0]
    norm = data["gram_trace_norm"]
    proj = {(i, j): a*b.conjugate()/norm for i, a in column.items() for j, b in column.items()}
    coeffs, terms = [F(0)]*4, []
    ratio = data["rho_functional"]["high_eigenvalue"]/data["rho_functional"]["low_eigenvalue"]
    for v in V[1:]:
        moved = clock.conjugate(v, data["rho"])
        # Trace(G rho)=0 cancels the scalar log(low)*I term.
        difference = clock.xadd(data["rho"], moved, -ONE)
        coefficient = clock.normalized_trace(xmultiply(difference, proj))
        if coefficient.b or coefficient.a < 0:
            raise ArithmeticError("exact rank-one entropy-production coefficient")
        terms.append(dict(vertex=v, relative_entropy_log_ratio_coefficient=coefficient.a))
        for s in range(1, 5):
            coeffs[s-1] -= clock.projector_kernel(s, v)*coefficient.a
    return dict(log_ratio=ratio, production_Psi_coefficients=coeffs,
                expression="log(high/low)*sum_s Psi(3s)*coefficient_s", terms=terms)


def dissipation(data, u):
    # At positive u the analytic positive law makes T_u rho strictly positive
    # on supp(E rho), even if the input has zero eigenvalues.
    admissible = u > 0 or data["faithful_on_sigma_support"]
    return dict(positive_generator="L=sum_(v!=0)q(v)*(I-Ad(U_v))",
        evolution_generator="G=-L=sum_(v!=0)q(v)*(Ad(U_v)-I)",
        invariant_reference="E(T_u(rho))=E(rho)=sigma",
        log_formula_admitted_at_supplied_time=admissible,
        log_domain="support(E(rho)); T_u(rho) faithful there for u>0",
        initial_rank_deficient_log_formula="withheld unless faithful on support(E(rho))",
        identity="-d/du D_tau(T_u(rho)||sigma)=sum_(v!=0)q(v)*D_tau(Ad(U_v)(T_u(rho))||T_u(rho))",
        coefficient_identity="tau((A-Ad(U_v)(A))*log(A))=D_tau(Ad(U_v)(A)||A)",
        nonnegative=True,
        equality_guard="production0 iff A=E(A), on the admitted faithful support",
        rank_deficient_u_zero="relative entropy finite; production can be +infinity; no finite full-matrix log",
        initial_witness=faithful_witness_production(data))


def decay(data, u):
    return dict(**rate_receipt(),
        decomposition="G=c*(E-I)+R, R=sum_(v!=0)(q(v)-q4)*(Ad(U_v)-I)",
        residual_rates_nonnegative=True,
        residual_channel="B_u=exp(u*R), unital trace-preserving random-unitary",
        commuting_decomposition=True,
        actual_channel_factorization="T_u(rho)=exp(-c*u)*B_u(rho)+(1-exp(-c*u))*sigma",
        relative_entropy_bound="D_tau(T_u(rho)||sigma)<=exp(-c*u)*D_tau(rho||sigma)",
        rational_relative_entropy_bound="D_tau(T_u(rho)||sigma)<=exp(-(45619/1179648)*u)*D_tau(rho||sigma)",
        uniform_entropy_bound="D_tau(T_u(rho)||sigma)<=log(81)*exp(-c*u)",
        decay_multiplier="1" if u == 0 else "exp(-("+str(u)+")*(4*Psi(3)-6*Psi(6)+4*Psi(9)-Psi(12)))",
        rational_decay_multiplier="1" if u == 0 else "exp(-("+str(u)+")*(45619/1179648))",
        production_inequality="EP(A)>=c*D_tau(A||E(A)); c=81*q4; convention has no factor2",
        dephasing_production="c*(D_tau(A||sigma)+D_tau(sigma||A))",
        faithful_production_domain="A faithful on support(sigma); entropy decay extends to all PSD densities",
        u_zero_equality=True,
        convergence_target="E(rho), retaining its81fixed-algebra coordinates",
        optimal_entropy_constant_claimed=False,
        written_complete_finite_amplification_entropy_bound=True,
        amplification_scope="each finite n>=1; M81 tensor M_n; traceTr/(81n); E_n=E tensor id_n",
        amplification_fixed_algebra="N tensor M_n; dimension81*n^2",
        native_ancilla_allocation_api=False, infinite_amplification_claimed=False)


def capacity_witness():
    factor = dict(kind="gram-plus-identity", columns=1, epsilon="0",
                  entries=[[0, 0, ["1", "0"]]])
    data = density(factor)
    if data["rho"] != {(0, 0): Q(81)} or data["sigma"] != identity():
        raise ArithmeticError("native pure-vertex capacity witness")
    return dict(factor=factor, density=density_receipt(data),
                relative_entropy=symbolic_entropy(data),
                exact_value="log(81)", sharp=True)


def finite_amplification_witness():
    """One hardcoded n2 entangled exact witness; no ancillary allocation API."""
    # Address 2*i+a uses actual vertex address i and ancilla a in{0,1}.
    # b=|e0,0>+|e1,1>, P=b b*/2, rho=162P. All translated P_v
    # are mutually orthogonal; their sum is the rank81 support of E_2 rho.
    rho = {(i, j): Q(81) for i in (0, 3) for j in (0, 3)}
    projections, sigma = [], {}
    for v in V:
        p = clock.permutation(v)
        support = (2*p[0], 2*p[1]+1)
        projection = {(i, j): Q(F(1, 2)) for i in support for j in support}
        projections.append(projection)
        for i in support:
            for j in support:
                sigma[i, j] = sigma.get((i, j), ZERO)+ONE
    actual_trace = lambda x: sum((x.get((i, i), ZERO) for i in range(162)), ZERO)/162
    if actual_trace(rho) != ONE or actual_trace(sigma) != ONE or len(sigma) != 324:
        raise ArithmeticError("actual n2 entangled witness trace and supports")
    supports = [set(i for i, j in p) for p in projections]
    if len(set.union(*supports)) != 162 or sum(map(len, supports)) != 162:
        raise ArithmeticError("translated entangled projectors are not orthogonal")
    return dict(ancilla_dimension=2, carrier="M162(C)=M81(C) tensor M2(C)",
        trace="Tr162/162", address="2*vertex_address+ancilla_address",
        pure_entangled_vector="(|e0,0>+|e1,1>)/sqrt(2)",
        actual_rho=entries(rho), actual_E2_rho=entries(sigma),
        rho_positive_eigenvalue=162, rho_rank=1,
        E2_positive_eigenvalue=2, E2_rank=81,
        orthogonal_translated_rank_one_projectors=81,
        rho_functional="log(162)", reference_functional="log(2)",
        exact_relative_entropy="log(162)-log(2)=log(81)",
        ancilla_reduced_normalized_density="I2; physical reduced stateI2/2",
        fixed_algebra_dimension=324, native_ancilla_allocation_api=False,
        written_uniform_finite_amplification_theorem=True,
        infinite_amplification_claimed=False)


def nonprimitive_hostile():
    data = density(fixed_factor_fixture())
    rho = data["rho"]
    if data["rho_rank"] != 81 or expectation(rho) != rho or rho == identity():
        raise ArithmeticError("actual faithful nonscalar fixed entropy hostile")
    for v in V:
        if clock.conjugate(v, rho) != rho:
            raise ArithmeticError("actual fixed hostile translated")
    eigens = Counter(e["eigenvalue"] for e in data["fourier"])
    if eigens != Counter({F(9, 5): 27, F(3, 5): 54}):
        raise ArithmeticError("actual fixed hostile Fourier eigenvalues")
    return dict(density=density_receipt(data),
        relative_entropy=symbolic_entropy(data),
        faithful_nonscalar_fixed_rho="I+(2/5)*(U_w+U_w*), w=(0,0,0,1)",
        exact_scalar_entropy="(3/5)*log(9/5)+(2/5)*log(3/5)>0",
        scalar_entropy_D_rho_I_positive=True,
        T_u_rho_equals_rho_for_all_u=True,
        relative_entropy_to_E_exact_zero=True,
        scalar_convergence_or_scalar_entropy_decay_is_false=True,
        whole_semigroup_fixed_dimension=81, single_u_zero_fixed_dimension=6561,
        diagonal_restriction_fixed_dimension=1)


def fixture(mode=MODES[0]):
    if type(mode) is not str or mode not in MODES:
        raise ValueError("literal fixed-algebra-relative entropy mode")
    return dict(schema=SCHEMA, input_sort=INPUT_SORT, mode=mode, baseline=BASELINE,
        carrier="actual-M81(C)-ell2(C3^4)-all81translation-permutations",
        coefficient="exact-Qzeta3-Gram-density;symbolic-matrix-logs-and-Gamma",
        domain="positive-semidefinite-densities-tau1;logs-on-reference-support",
        trace="Tr81/81", realization="original-lexicographic81vertex-addresses",
        branch="matched-principal-upper-Gamma-and-Log;positive-matrix-log-on-support",
        clock="actual353-normalized-Psi0=0;actual354-random-unitary-channel",
        sign="negative-Laplace;G=-L", reference="actual81dimensionaltranslation-commutant-E",
        authority="receiver-local-written-proof-and-exact-native-maps;root-alone-adjudicates",
        factor=fixed_factor_fixture() if mode == "nonprimitive-hostile" else factor_fixture(),
        u="1", automatic_promotions=0)


def checked(packet):
    if type(packet) is not dict:
        raise ValueError("literal fixed-algebra entropy packet")
    expected = fixture(packet.get("mode"))
    if set(packet) != set(expected):
        raise ValueError("exact fixed-algebra entropy packet fields")
    for key in set(expected)-{"u", "factor"}:
        if type(packet[key]) is not type(expected[key]) or packet[key] != expected[key]:
            raise ValueError("changed actual entropy carrier/coefficient/trace/reference/domain/authority: "+key)
    u = clock.rational(packet["u"])
    if packet["mode"] == "nonprimitive-hostile" and packet["factor"] != fixed_factor_fixture():
        raise ValueError("named nonprimitive hostile uses its actual frozen factor")
    return u, density(packet["factor"])


def receive_packet(packet):
    u, data = checked(packet)
    verify_dependencies()
    construction = dict(density=density_receipt(data),
        conditional_expectation="E(X)=(1/81)*sum_v U_v X U_v*",
        fixed_algebra="span_C{U_v:v in C3^4}; dimension81; Fourier diagonal",
        expectation_CP_unital_trace_preserving_idempotent=True,
        expectation_bimodule_over_fixed_algebra=True,
        fixed_dimension_at_supplied_single_channel=6561 if u == 0 else 81,
        semigroup_fixed_dimension=81,
        native_parent_input=clock.fixture("quantum-channel"),
        actual_permutations=[dict(vertex=v, column_to_row=clock.permutation(v)) for v in V])
    construction["native_parent_input"]["u"] = str(u)
    if packet["mode"] != "conditional-expectation":
        construction["relative_entropy"] = symbolic_entropy(data)
    if packet["mode"] == "entropy-dissipation":
        construction["dissipation"] = dissipation(data, u)
        construction["rates"] = rate_receipt()
    if packet["mode"] == "entropy-decay":
        construction["decay"] = decay(data, u)
    if packet["mode"] == "nonprimitive-hostile":
        construction = nonprimitive_hostile()
    result = dict(output_sort=OUTPUT_SORT, mode=packet["mode"], actual_time=u,
        construction=construction, clock_functions=clock.functions(u),
        ingress_budget=deepcopy(INGRESS), proof_dependencies=deepcopy(DEPENDENCIES),
        written_proof="theory355-entropy.md",
        authority="advisory receiver-local written proof and exact finite construction",
        analytical_scope="all finite real u>=0; every PSD tau-normalized density on actual M81(C)",
        native_ingress_scope="bounded exact Q(zeta3) Gram-plus-identity factors only",
        written_complete_finite_amplification_entropy_bound=True,
        native_ancilla_allocation_api=False, infinite_amplification_claimed=False,
        matrix_log_numerical_evaluation=False, numerical_Gamma_evaluation=False,
        normalized_diffuse_RDIC_entropy_closure=False, standing_hard_gate_discharged=False,
        formal_verification=False, companion_family_count=1, automatic_promotions=0)
    return dict(accepted=True, analysis=dict(input=deepcopy(packet), result=clock.encode(result)),
                automatic_promotions=0)


analyze = execute = receive_packet


def certificate():
    verify_dependencies()
    endpoints = []
    for eps, u in (("1", "0"), ("0", "0"), ("0", "1/1000000"), ("1", "64")):
        packet = fixture("entropy-dissipation")
        packet["factor"]["epsilon"], packet["u"] = eps, u
        received = receive_packet(packet)["analysis"]["result"]["construction"]
        endpoints.append(dict(epsilon=eps, u=u, rho_rank=received["density"]["rho_rank"],
            reference_rank=received["density"]["E_rho_rank"],
            log_formula_admitted=received["dissipation"]["log_formula_admitted_at_supplied_time"]))
    return dict(schema="Theory355FixedAlgebraEntropyEvidence-v1", baseline=BASELINE,
        proof_dependencies=deepcopy(DEPENDENCIES),
        code_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        proof_sha256=sha256((ROOT/"theory355-entropy.md").read_bytes()).hexdigest(),
        tests_sha256=sha256((ROOT/"tests/test_theory355_entropy.py").read_bytes()).hexdigest(),
        modes={m: receive_packet(fixture(m))["analysis"]["result"] for m in MODES},
        endpoint_examples=endpoints,
        exact_capacity_witness=clock.encode(capacity_witness()),
        exact_finite_amplification_witness=clock.encode(finite_amplification_witness()),
        source_guard_receipts=[dict(path=path, sha256=sha256((ROOT/path).read_bytes()).hexdigest(),
            authority="compatibility and hostile-source challenge; not an analytic premise")
            for path in ("theory355-source-packet.json", "theory355-source-reading.md")],
        new_discoveries=["actual E-relative entropy with rank-deficient support guards",
            "actual quantum entropy-production identity on faithful reference support",
            "strict actual jump-shell ordering and exact minimum at Hamming weight4",
            "relative entropy decay at c=4Psi3-6Psi6+4Psi9-Psi12>=45619/1179648",
            "relative modified entropy inequality EP>=cD; no optimal constant claim",
            "sharp entropy capacitylog81, with actual pure-vertex and entangled witnesses",
            "same conditional entropy bound and constant at every finite amplification; written theorem"],
        obstructions=["faithful nonscalar fixed densities defeat primitive entropy decay",
            "rank-deficient u0 can have infinite entropy production and no finite log",
            "q0 jump integral diverges; identity generator coefficient is negative exit rate"],
        residuals=["optimal conditional/complete entropy constant and tensorization",
            "native ancillary allocation port and infinite amplification", "certified Gamma evaluation and sampling",
            "normalized diffuse RDIC entropy closure", "unbounded/nonabelian native extension",
            "all15standing hard gates"],
        exact_test_command="PYTHONPATH=apoly:tests python -m unittest test_theory355_entropy -v",
        source_dependence="inherited353/354 mathematical premises; no new literature premise",
        automatic_promotions=0, formal_verification=False, companion_family_count=1)


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--mode", choices=MODES)
    parser.add_argument("--certificate", action="store_true")
    parser.add_argument("--output")
    args = parser.parse_args()
    result = certificate() if args.certificate else receive_packet(fixture(args.mode or MODES[0]))
    serialized = json.dumps(clock.encode(result), indent=2, sort_keys=True)+"\n"
    if args.output:
        target = Path(args.output)
        if target.exists():
            raise SystemExit("refuse to overwrite frozen entropy evidence")
        target.write_text(serialized)
    else:
        print(serialized)
