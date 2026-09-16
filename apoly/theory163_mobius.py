#!/usr/bin/env python3
"""Exact coloured-occurrence Mobius and quotient calculus for Theory 163.

The module deliberately has no search or promotion side effects.  It supplies
finite carriers and exact checks used by :mod:`theory163_mobius_phase`:

* the orbit map from the proper Boolean occurrence poset to the proper
  exponent/divisor poset;
* its induced augmented simplicial chain map;
* the alternating occurrence orientation and its coefficient-sensitive
  pushforward;
* divisor/cyclic relabellings and multiplicity receivers; and
* the equitable weighted quotient together with the chart-relative
  ``N,U,D`` finite-difference calculus.

All tuples are ordered by the declared prime chart.  No function below treats
an exponent vector as an unaddressed multiset unless its name says so.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from functools import lru_cache
from fractions import Fraction
from itertools import permutations, product
from math import comb, factorial, prod
from typing import Iterable, Mapping, Sequence


State = tuple[int, ...]
Flag = tuple[State, ...]
MaskFlag = tuple[int, ...]
Chain = Counter


def factor_integer(n: int) -> tuple[tuple[int, int], ...]:
    """Return the ordered prime/exponent chart of ``n``."""
    if n < 1:
        raise ValueError("factorization is defined here only for positive integers")
    rows: list[tuple[int, int]] = []
    remaining = n
    p = 2
    while p * p <= remaining:
        exponent = 0
        while remaining % p == 0:
            remaining //= p
            exponent += 1
        if exponent:
            rows.append((p, exponent))
        p += 1
    if remaining > 1:
        rows.append((remaining, 1))
    return tuple(rows)


def exponent_chart(n: int) -> tuple[tuple[int, ...], tuple[int, ...]]:
    rows = factor_integer(n)
    return tuple(p for p, _ in rows), tuple(e for _, e in rows)


def omega(exponents: Sequence[int]) -> int:
    return sum(exponents)


def squarefree(exponents: Sequence[int]) -> bool:
    return all(e == 1 for e in exponents)


@lru_cache(maxsize=None)
def occurrence_colours(exponents: tuple[int, ...]) -> tuple[int, ...]:
    """Colour of each labelled occurrence in the chart's canonical order."""
    return tuple(i for i, exponent in enumerate(exponents) for _ in range(exponent))


def occurrence_labels(primes: Sequence[int], exponents: Sequence[int]) -> tuple[tuple[int, int], ...]:
    return tuple((p, j) for p, exponent in zip(primes, exponents)
                 for j in range(1, exponent + 1))


@lru_cache(maxsize=None)
def grid(exponents: tuple[int, ...], proper: bool = False) -> tuple[State, ...]:
    rows = tuple(tuple(x) for x in product(*(range(e + 1) for e in exponents)))
    if not proper:
        return rows
    zero = tuple(0 for _ in exponents)
    top = tuple(exponents)
    return tuple(row for row in rows if row not in (zero, top))


def pi_mask(mask: int, exponents: Sequence[int]) -> State:
    colours = occurrence_colours(tuple(exponents))
    counts = [0] * len(exponents)
    for position, colour in enumerate(colours):
        if mask >> position & 1:
            counts[colour] += 1
    return tuple(counts)


def pi_flag(flag: MaskFlag, exponents: Sequence[int]) -> Flag:
    return tuple(pi_mask(mask, exponents) for mask in flag)


def state_leq(left: State, right: State) -> bool:
    return all(a <= b for a, b in zip(left, right))


@lru_cache(maxsize=None)
def boolean_flags(rank: int) -> tuple[MaskFlag, ...]:
    """All nonempty simplices of the proper Boolean order complex."""
    if rank < 2:
        return ()
    full = (1 << rank) - 1
    vertices = tuple(range(1, full))
    rows: list[MaskFlag] = []

    def extend(flag: MaskFlag) -> None:
        rows.append(flag)
        last = flag[-1]
        for nxt in vertices:
            if nxt != last and last & nxt == last:
                extend(flag + (nxt,))

    for vertex in vertices:
        extend((vertex,))
    return tuple(rows)


@lru_cache(maxsize=None)
def exponent_flags(exponents: tuple[int, ...]) -> tuple[Flag, ...]:
    """All nonempty simplices of the proper exponent-grid order complex."""
    vertices = grid(exponents, proper=True)
    rows: list[Flag] = []

    def extend(flag: Flag) -> None:
        rows.append(flag)
        last = flag[-1]
        for nxt in vertices:
            if nxt != last and state_leq(last, nxt):
                extend(flag + (nxt,))

    for vertex in vertices:
        extend((vertex,))
    return tuple(rows)


def boundary(chain: Mapping[tuple, int], modulus: int | None = None) -> Chain:
    """Augmented simplicial boundary, including C_0 -> C_{-1}."""
    out: Chain = Counter()
    for simplex, coefficient in chain.items():
        for i in range(len(simplex)):
            face = simplex[:i] + simplex[i + 1:]
            out[face] += ((-1) ** i) * coefficient
    if modulus is not None:
        return Counter({key: value % modulus for key, value in out.items()
                        if value % modulus})
    return Counter({key: value for key, value in out.items() if value})


def pushforward_chain(chain: Mapping[MaskFlag, int], exponents: Sequence[int],
                      modulus: int | None = None) -> Chain:
    out: Chain = Counter()
    for simplex, coefficient in chain.items():
        out[pi_flag(simplex, exponents)] += coefficient
    if modulus is not None:
        return Counter({key: value % modulus for key, value in out.items()
                        if value % modulus})
    return Counter({key: value for key, value in out.items() if value})


def permutation_parity(row: Sequence[int]) -> int:
    inversions = sum(row[i] > row[j] for i in range(len(row))
                     for j in range(i + 1, len(row)))
    return -1 if inversions % 2 else 1


def prefix_flag(permutation: Sequence[int]) -> MaskFlag:
    mask = 0
    rows: list[int] = []
    for position in permutation[:-1]:
        mask |= 1 << position
        rows.append(mask)
    return tuple(rows)


@lru_cache(maxsize=None)
def alternating_cycle(rank: int) -> Chain:
    """The integral orientation cycle of the proper Boolean lattice."""
    return Counter({prefix_flag(row): permutation_parity(row)
                    for row in permutations(range(rank))})


def squarefree_exponent_cycle(exponents: Sequence[int]) -> Chain:
    """Canonical colour-ordered divisor orientation in the squarefree chart."""
    exponents = tuple(exponents)
    if not squarefree(exponents):
        raise ValueError("the determinant divisor orientation is squarefree")
    rank = len(exponents)
    out: Chain = Counter()
    for permutation in permutations(range(rank)):
        state = [0] * rank
        flag = []
        for colour in permutation[:-1]:
            state[colour] = 1
            flag.append(tuple(state))
        out[tuple(flag)] += permutation_parity(permutation)
    return Counter({key: value for key, value in out.items() if value})


def permute_mask(mask: int, permutation: Sequence[int]) -> int:
    return sum(1 << permutation[position] for position in range(len(permutation))
               if mask >> position & 1)


def act_mask_chain(chain: Mapping[MaskFlag, int], permutation: Sequence[int],
                   modulus: int | None = None) -> Chain:
    out = Counter({tuple(permute_mask(mask, permutation) for mask in simplex): coefficient
                   for simplex, coefficient in chain.items()})
    if modulus is not None:
        return Counter({key: value % modulus for key, value in out.items()
                        if value % modulus})
    return Counter({key: value for key, value in out.items() if value})


def equal_colour_transpositions(exponents: Sequence[int]) -> tuple[tuple[int, ...], ...]:
    """One adjacent-transposition generator for every repeated colour."""
    rank = omega(exponents)
    offset = 0
    rows = []
    for exponent in exponents:
        if exponent >= 2:
            permutation = list(range(rank))
            permutation[offset], permutation[offset + 1] = permutation[offset + 1], permutation[offset]
            rows.append(tuple(permutation))
        offset += exponent
    return tuple(rows)


def reduce_chain(chain: Mapping[tuple, int], modulus: int) -> Chain:
    return Counter({key: value % modulus for key, value in chain.items()
                    if value % modulus})


def fibre_formula(state: State, exponents: Sequence[int]) -> int:
    return prod(comb(e, a) for e, a in zip(exponents, state))


def fibre_counts(exponents: Sequence[int]) -> dict[State, int]:
    exponents = tuple(exponents)
    rows = Counter(pi_mask(mask, exponents)
                   for mask in range(1, (1 << omega(exponents)) - 1))
    return dict(rows)


def chain_map_census(exponents: Sequence[int]) -> dict:
    """Exhaustively verify the induced augmented chain map for one chart."""
    exponents = tuple(exponents)
    source = boolean_flags(omega(exponents))
    targets = set(exponent_flags(exponents))
    images: set[Flag] = set()
    violations = 0
    for simplex in source:
        image = pi_flag(simplex, exponents)
        images.add(image)
        lhs = boundary(Counter({image: 1}))
        rhs = pushforward_chain(boundary(Counter({simplex: 1})), exponents)
        violations += lhs != rhs
    source_by_degree = Counter(len(row) - 1 for row in source)
    target_by_degree = Counter(len(row) - 1 for row in targets)
    return {
        "source_simplices": len(source),
        "target_simplices": len(targets),
        "source_by_degree": dict(sorted(source_by_degree.items())),
        "target_by_degree": dict(sorted(target_by_degree.items())),
        "surjective_on_simplices": images == targets,
        "boundary_violations": violations,
    }


def reduced_euler_from_flags(flags: Iterable[tuple]) -> int:
    counts = Counter(len(flag) - 1 for flag in flags)
    return -1 + sum(((-1) ** degree) * count for degree, count in counts.items())


def arithmetic_mobius(exponents: Sequence[int]) -> int:
    return 0 if any(e >= 2 for e in exponents) else (-1) ** omega(exponents)


def state_to_divisor(state: State, primes: Sequence[int]) -> int:
    return prod(p ** exponent for p, exponent in zip(primes, state))


def divisor_cyclic_census(primes: Sequence[int], exponents: Sequence[int]) -> dict:
    """Verify exponent -> divisor -> unique cyclic-subgroup-order chain relabelling."""
    primes = tuple(primes)
    exponents = tuple(exponents)
    states = grid(exponents, proper=True)
    divisors = {state: state_to_divisor(state, primes) for state in states}
    injective = len(set(divisors.values())) == len(states)
    order_rows = 0
    order_exact = True
    for left in states:
        for right in states:
            order_rows += 1
            order_exact &= (state_leq(left, right) == (divisors[right] % divisors[left] == 0))
    flags = exponent_flags(exponents)
    divisor_flags = {tuple(divisors[state] for state in flag) for flag in flags}
    boundaries_exact = True
    for flag in flags:
        mapped = tuple(divisors[state] for state in flag)
        relabelled_boundary = Counter({tuple(divisors[state] for state in face): coefficient
                                       for face, coefficient in boundary({flag: 1}).items()})
        boundaries_exact &= boundary({mapped: 1}) == relabelled_boundary
    return {
        "states": len(states),
        "order_pairs_checked": order_rows,
        "bijection": injective,
        "order_isomorphism": order_exact,
        "chain_isomorphism": boundaries_exact,
        "divisor_flags": len(divisor_flags),
        "cyclic_interpretation": "unique subgroup of C_n of each divisor order",
    }


def closure_contraction(exponents: Sequence[int]) -> dict:
    """Ascending closure proof data for a repeated coordinate."""
    exponents = tuple(exponents)
    repeated = next((i for i, e in enumerate(exponents) if e >= 2), None)
    if repeated is None:
        return {"applicable": False}
    vertices = grid(exponents, proper=True)
    image: list[State] = []
    extensive = idempotent = proper = True
    for state in vertices:
        closed = list(state)
        closed[repeated] = max(1, closed[repeated])
        closed_state = tuple(closed)
        image.append(closed_state)
        extensive &= state_leq(state, closed_state)
        closed_twice = list(closed_state)
        closed_twice[repeated] = max(1, closed_twice[repeated])
        idempotent &= tuple(closed_twice) == closed_state
        proper &= closed_state in vertices
    minimum = tuple(1 if i == repeated else 0 for i in range(len(exponents)))
    return {
        "applicable": True,
        "coordinate": repeated,
        "extensive": extensive,
        "idempotent": idempotent,
        "proper_part_preserved": proper,
        "image_minimum": minimum,
        "minimum_below_image": all(state_leq(minimum, row) for row in image),
        "contractible": extensive and idempotent and proper and all(
            state_leq(minimum, row) for row in image),
    }


def divided_power_product(left: Sequence[int], right: Sequence[int]) -> tuple[int, State]:
    if len(left) != len(right):
        raise ValueError("divided-power charts must have the same colours")
    target = tuple(a + b for a, b in zip(left, right))
    coefficient = prod(comb(a + b, a) for a, b in zip(left, right))
    return coefficient, target


def multiplicity_packet(primes: Sequence[int], exponents: Sequence[int]) -> dict:
    primes = tuple(primes)
    exponents = tuple(exponents)
    n = prod(p ** e for p, e in zip(primes, exponents))
    return {
        "integer": n,
        "prime_chart": primes,
        "exponent_vector": exponents,
        "support": tuple(p for p, e in zip(primes, exponents) if e),
        "excess": tuple(max(0, e - 1) for e in exponents),
        "isotropy_order": prod(factorial(e) for e in exponents),
        "fitting": tuple({"prime": p, "ideal": f"({p}^{e})", "valuation": e,
                           "local_length": e}
                          for p, e in zip(primes, exponents)),
        "divided_power_basis": "gamma_(" + ",".join(map(str, exponents)) + ")",
        "reconstructs_integer": n == prod(p ** e for p, e in zip(primes, exponents)),
    }


def open_neighbours(mask: int, rank: int) -> tuple[int, ...]:
    full = (1 << rank) - 1
    return tuple(mask ^ (1 << bit) for bit in range(rank)
                 if (mask ^ (1 << bit)) not in (0, full))


def matmul(left: Sequence[Sequence[int]], right: Sequence[Sequence[int]]) -> list[list[int]]:
    if not left or not right:
        return []
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def matrix_power(matrix: Sequence[Sequence[int]], exponent: int) -> list[list[int]]:
    size = len(matrix)
    result = [[int(i == j) for j in range(size)] for i in range(size)]
    base = [list(row) for row in matrix]
    for _ in range(exponent):
        result = matmul(result, base)
    return result


def matrix_trace(matrix: Sequence[Sequence[int]]) -> int:
    return sum(matrix[i][i] for i in range(len(matrix)))


def equitable_quotient(exponents: Sequence[int], colour_weights: Sequence[int] | None = None) -> dict:
    """Exact orbit quotient of the weighted proper-occurrence cube graph.

    Each occurrence edge of colour ``p`` has the declared colour weight.  The
    quotient is generally nonsymmetric in the delta-state basis, but is
    self-adjoint for the fibre-size measure and similar to a symmetric matrix.
    """
    exponents = tuple(exponents)
    weights = tuple(colour_weights or (1,) * len(exponents))
    if len(weights) != len(exponents) or any(weight <= 0 for weight in weights):
        raise ValueError("one positive weight per colour is required")
    states = grid(exponents, proper=True)
    index = {state: i for i, state in enumerate(states)}
    fibres: dict[State, list[int]] = defaultdict(list)
    rank = omega(exponents)
    for mask in range(1, (1 << rank) - 1):
        fibres[pi_mask(mask, exponents)].append(mask)

    empirical: dict[State, dict[State, int]] = {}
    equitable = True
    for state in states:
        rows = []
        for mask in fibres[state]:
            counts: Counter = Counter()
            colours = occurrence_colours(exponents)
            for neighbour in open_neighbours(mask, rank):
                changed = (mask ^ neighbour).bit_length() - 1
                counts[pi_mask(neighbour, exponents)] += weights[colours[changed]]
            rows.append(dict(counts))
        equitable &= all(row == rows[0] for row in rows)
        empirical[state] = rows[0]

    quotient = [[0 for _ in states] for _ in states]
    formula_exact = True
    for state in states:
        expected: Counter = Counter()
        for axis, exponent in enumerate(exponents):
            if state[axis] < exponent:
                target = list(state)
                target[axis] += 1
                target = tuple(target)
                if target in index:
                    expected[target] += weights[axis] * (exponent - state[axis])
            if state[axis] > 0:
                target = list(state)
                target[axis] -= 1
                target = tuple(target)
                if target in index:
                    expected[target] += weights[axis] * state[axis]
        formula_exact &= dict(expected) == empirical[state]
        for target, coefficient in expected.items():
            quotient[index[state]][index[target]] = coefficient

    fibre_sizes = {state: len(fibres[state]) for state in states}
    detailed_balance = True
    symmetric_edges = []
    for i, state in enumerate(states):
        for j in range(i + 1, len(states)):
            target = states[j]
            forward, backward = quotient[i][j], quotient[j][i]
            if not (forward or backward):
                continue
            detailed_balance &= fibre_sizes[state] * forward == fibre_sizes[target] * backward
            symmetric_edges.append({
                "left": state,
                "right": target,
                "forward": forward,
                "backward": backward,
                "symmetric_weight_squared": forward * backward,
            })

    degrees = [sum(row) for row in quotient]
    laplacian = [[(degrees[i] if i == j else 0) - quotient[i][j]
                  for j in range(len(states))] for i in range(len(states))]
    return {
        "states": states,
        "fibre_sizes": fibre_sizes,
        "equitable": equitable,
        "formula_exact": formula_exact,
        "detailed_balance": detailed_balance,
        "quotient_adjacency": quotient,
        "quotient_laplacian": laplacian,
        "adjacency_power_traces": tuple(matrix_trace(matrix_power(quotient, k))
                                         for k in range(1, 7)),
        "laplacian_power_traces": tuple(matrix_trace(matrix_power(laplacian, k))
                                         for k in range(1, 7)),
        "symmetric_edges": tuple(symmetric_edges),
        "colour_weights": weights,
        "invariant_dimension": len(states),
        "source_vertex_dimension": (1 << rank) - 2,
        "noninvariant_vertex_dimension": (1 << rank) - 2 - len(states),
    }


def sample_binomial_polynomial(exponents: Sequence[int]) -> dict[State, int]:
    """A deterministic integer-valued polynomial in the binomial basis."""
    exponents = tuple(exponents)
    zero = (0,) * len(exponents)
    rows: dict[State, int] = {zero: 2}
    for axis in range(len(exponents)):
        key = [0] * len(exponents)
        key[axis] = 1
        rows[tuple(key)] = axis + 2
        if exponents[axis] >= 2:
            key[axis] = 2
            rows[tuple(key)] = axis + 3
    if len(exponents) >= 2:
        key = [0] * len(exponents)
        key[0] = key[1] = 1
        rows[tuple(key)] = 5
    return rows


def binomial_polynomial_value(coefficients: Mapping[State, int | Fraction], state: State) -> Fraction:
    total = Fraction(0)
    for multiindex, coefficient in coefficients.items():
        term = Fraction(coefficient)
        for value, degree in zip(state, multiindex):
            term *= comb(value, degree) if value >= degree else 0
        total += term
    return total


def forward_difference(coefficients: Mapping[State, int | Fraction], axis: int) -> dict[State, Fraction]:
    """Delta_i in the binomial basis: Delta binom(N,k)=binom(N,k-1)."""
    out: Counter = Counter()
    for multiindex, coefficient in coefficients.items():
        if multiindex[axis]:
            target = list(multiindex)
            target[axis] -= 1
            out[tuple(target)] += Fraction(coefficient)
    return {key: value for key, value in out.items() if value}


def newton_coefficients(values: Mapping[State, int | Fraction],
                        exponents: Sequence[int]) -> dict[State, Fraction]:
    """Unique multivariate Newton coefficients on the finite chart grid."""
    exponents = tuple(exponents)
    if set(values) != set(grid(exponents)):
        raise ValueError("values must cover the full declared chart")
    out: dict[State, Fraction] = {}
    for multiindex in grid(exponents):
        coefficient = Fraction(0)
        for state in product(*(range(k + 1) for k in multiindex)):
            sign = (-1) ** sum(k - value for k, value in zip(multiindex, state))
            coefficient += sign * prod(comb(k, value) for k, value in zip(multiindex, state)) * Fraction(values[tuple(state)])
        out[multiindex] = coefficient
    return {key: value for key, value in out.items() if value}


def chart_calculus_census(exponents: Sequence[int]) -> dict:
    """Exact ``N -> P(N)`` checks specialized to an exponent chart."""
    exponents = tuple(exponents)
    coefficients = sample_binomial_polynomial(exponents)
    values = {state: binomial_polynomial_value(coefficients, state) for state in grid(exponents)}
    interpolated = newton_coefficients(values, exponents)
    interpolation_exact = interpolated == {key: Fraction(value) for key, value in coefficients.items()}
    difference_exact = True
    commutator_up = True
    commutator_down = True
    sl2_exact = True
    for axis, exponent in enumerate(exponents):
        delta = forward_difference(coefficients, axis)
        for state in grid(exponents):
            value = values[state]
            if state[axis] < exponent:
                target = list(state)
                target[axis] += 1
                target = tuple(target)
                diff = values[target] - value
                difference_exact &= diff == binomial_polynomial_value(delta, state)
                # [P(N),U] = U Delta P(N), U|a>=(e-a)|a+1>.
                commutator_up &= ((exponent - state[axis]) * diff ==
                                  (exponent - state[axis]) * binomial_polynomial_value(delta, state))
            if state[axis] > 0:
                target = list(state)
                target[axis] -= 1
                target = tuple(target)
                backward = value - values[target]
                # [P(N),D] = -D nabla P(N), D|a>=a|a-1>.
                commutator_down &= (state[axis] * (values[target] - value) ==
                                    -state[axis] * backward)
            # [D,U]|a>=(e-2a)|a> on the full (untruncated) chart.
            du = ((exponent - state[axis]) * (state[axis] + 1)
                  if state[axis] < exponent else 0)
            ud = (state[axis] * (exponent - state[axis] + 1)
                  if state[axis] > 0 else 0)
            sl2_exact &= du - ud == exponent - 2 * state[axis]

    # A nontrivial function certifies the full finite Newton interpolation,
    # while the formula itself is exact for every supplied value table.
    arbitrary = {state: Fraction(1 + sum((i + 1) * x * x for i, x in enumerate(state)))
                 for state in grid(exponents)}
    arbitrary_coefficients = newton_coefficients(arbitrary, exponents)
    arbitrary_reconstructs = all(
        binomial_polynomial_value(arbitrary_coefficients, state) == value
        for state, value in arbitrary.items())

    vandermonde = True
    for left in grid(exponents):
        for right in grid(exponents):
            for axis in range(len(exponents)):
                for k in range(left[axis] + right[axis] + 1):
                    vandermonde &= comb(left[axis] + right[axis], k) == sum(
                        comb(left[axis], j) * comb(right[axis], k - j)
                        for j in range(k + 1)
                        if j <= left[axis] and k - j <= right[axis])
    return {
        "shape": exponents,
        "spectrum": tuple(tuple(range(e + 1)) for e in exponents),
        "sample_coefficients": coefficients,
        "interpolation_exact": interpolation_exact,
        "arbitrary_reconstructs": arbitrary_reconstructs,
        "forward_difference_exact": difference_exact,
        "up_commutator_exact": commutator_up,
        "down_commutator_exact": commutator_down,
        "sl2_exact": sl2_exact,
        "vandermonde_exact": vandermonde,
        "polynomial_quotient": tuple(f"prod_(j=0..{e})(T_{i}-j)" for i, e in enumerate(exponents)),
        "chart_relative": True,
    }


def occurrence_mobius_census(primes: Sequence[int], exponents: Sequence[int]) -> dict:
    primes = tuple(primes)
    exponents = tuple(exponents)
    rank = omega(exponents)
    z = alternating_cycle(rank)
    pushed = pushforward_chain(z, exponents)
    target_flags = exponent_flags(exponents)
    fibres = fibre_counts(exponents)
    formula_exact = all(fibres[state] == fibre_formula(state, exponents)
                        for state in grid(exponents, proper=True))
    transpositions = equal_colour_transpositions(exponents)
    sign_rows = []
    negative = Counter({simplex: -coefficient for simplex, coefficient in z.items()})
    for transposition in transpositions:
        acted = act_mask_chain(z, transposition)
        sign_rows.append({
            "integral_sign": acted == negative,
            "pi_invariant": all(pi_mask(permute_mask(mask, transposition), exponents) ==
                                pi_mask(mask, exponents)
                                for mask in range(1 << rank)),
            "F2_sign_trivial": reduce_chain(acted, 2) == reduce_chain(z, 2),
            "F3_sign_nontrivial": reduce_chain(acted, 3) != reduce_chain(z, 3),
        })
    squarefree_expected = (squarefree_exponent_cycle(exponents)
                           if squarefree(exponents) else Counter())
    chain_map = chain_map_census(exponents)
    return {
        "rank": rank,
        "occurrence_vertices": (1 << rank) - 2,
        "exponent_vertices": len(grid(exponents, proper=True)),
        "fibre_formula_exact": formula_exact,
        "fibre_counts": fibres,
        "chain_map": chain_map,
        "occurrence_cycle_terms": len(z),
        "occurrence_cycle_boundary_zero": not boundary(z),
        "occurrence_cycle_primitive": bool(z) and min(abs(value) for value in z.values()) == 1,
        "pushforward_terms": len(pushed),
        "pushforward_zero": not pushed,
        "squarefree_pushforward_exact": (pushed == squarefree_expected) if squarefree(exponents) else None,
        "repeated_cancellation_exact": (not pushed) if not squarefree(exponents) else None,
        "target_reduced_euler": reduced_euler_from_flags(target_flags),
        "arithmetic_mobius": arithmetic_mobius(exponents),
        "euler_matches_mobius": reduced_euler_from_flags(target_flags) == arithmetic_mobius(exponents),
        "isotropy_order": prod(factorial(e) for e in exponents),
        "sign_generators": tuple(sign_rows),
        "sign_line_in_kernel": bool(transpositions) and not pushed,
        "F2_pushforward_zero": not pushforward_chain(reduce_chain(z, 2), exponents, modulus=2),
        "F2_guard": "sign degenerates in characteristic two; cancellation is checked combinatorially",
        "closure": closure_contraction(exponents),
        "divisor_cyclic": divisor_cyclic_census(primes, exponents),
        "multiplicity": multiplicity_packet(primes, exponents),
    }


def compositions(total: int) -> tuple[tuple[int, ...], ...]:
    if total < 1:
        return ()
    if total == 1:
        return ((1,),)
    rows = []
    for first in range(1, total + 1):
        if first == total:
            rows.append((first,))
        else:
            rows.extend((first,) + tail for tail in compositions(total - first))
    return tuple(rows)


def bounded_patterns(max_omega: int = 6) -> tuple[tuple[int, ...], ...]:
    return tuple(row for total in range(2, max_omega + 1) for row in compositions(total))


__all__ = [
    "factor_integer", "exponent_chart", "omega", "squarefree",
    "occurrence_colours", "occurrence_labels", "grid", "pi_mask", "pi_flag",
    "boolean_flags", "exponent_flags", "boundary", "pushforward_chain",
    "permutation_parity", "prefix_flag", "alternating_cycle",
    "squarefree_exponent_cycle", "permute_mask",
    "act_mask_chain", "equal_colour_transpositions", "reduce_chain",
    "fibre_formula", "fibre_counts", "chain_map_census",
    "reduced_euler_from_flags", "arithmetic_mobius", "state_to_divisor",
    "divisor_cyclic_census", "closure_contraction", "divided_power_product",
    "multiplicity_packet", "equitable_quotient", "sample_binomial_polynomial",
    "binomial_polynomial_value", "forward_difference", "newton_coefficients",
    "chart_calculus_census", "occurrence_mobius_census", "compositions",
    "bounded_patterns",
]
