"""Native separate-univariate rational prefix jets, with exact divided differences.

The literal grammar admits q(C)^-1 for nonzero q in Q[T] of degree <= 4.
No mixed-prefix or s/e inverse expression is parsed. Coefficients are a
Laurent-Q[u] shadow, not an equality/nonzero oracle for the whole native E.
"""
from math import comb
import sympy as s
from theory301_native import U
from theory304_native import _rational

X = s.symbols('X0:10')
ONE = {(0, 0): s.Integer(1)}
TOKENS = frozenset(('C', 'Cinv', 'e', 's', 'u', 'uinv'))


def clean(value):
    out = {}
    for key, coefficient in value.items():
        coefficient = s.cancel(coefficient)
        if coefficient != 0:
            if s.count_ops(coefficient) > 12000:
                raise ValueError('rational prefix expression budget exceeded; not nonexistence')
            out[key] = coefficient
    if len(out) > 128:
        raise ValueError('normal layer budget exceeded')
    return out


def add(*values):
    out = {}
    for value in values:
        for key, coefficient in value.items():
            out[key] = out.get(key, 0)+coefficient
    return clean(out)


def scale(value, coefficient):
    return clean({key: coefficient*v for key, v in value.items()})


def derivative(base, precision):
    """Internal derivation on prefix functions, keyed only by e-count."""
    out = {}
    for n, f in base.items():
        # Each existing e is replaced by -u C e; move its coefficient left.
        out[n] = out.get(n, 0)-U*sum((-1)**i*X[i] for i in range(n))*f
        if n+2 >= precision:
            continue
        for i in range(n+1):
            remap = {X[j]: X[j if j < i else j+2] for j in range(n+1) if j != i}
            left = f.xreplace({**remap, X[i]: X[i]})
            right = f.xreplace({**remap, X[i]: X[i+2]})
            divided = s.cancel((left-right)/(X[i]-X[i+2]))
            out[n+2] = out.get(n+2, 0)-(-1)**i*divided/U
    return {n: f for (n, _), f in clean({(n, 0): f for n, f in out.items()}).items()}


def concatenate(a, na, b, nb):
    return a*b.xreplace({U: (-1)**na*U, **{X[j]: X[na+j] for j in range(nb+1)}})


def multiply(left, right, precision):
    out = {}
    for (na, ja), a in left.items():
        for (nb, jb), b in right.items():
            derivatives = {nb: b}
            for order in range(ja+1):
                for nd, d in derivatives.items():
                    if na+nd < precision:
                        key = (na+nd, ja-order+jb)
                        out[key] = out.get(key, 0)+comb(ja, order)*concatenate(a, na, d, nd)
                if order < ja:
                    derivatives = derivative(derivatives, precision)
                    if not derivatives:
                        break
    return clean(out)


def commutator(left, right, precision):
    return add(multiply(left, right, precision), scale(multiply(right, left, precision), -1))


def polynomial(coefficients):
    if type(coefficients) is not list or not 1 <= len(coefficients) <= 5:
        raise ValueError('one to five ascending rational polynomial coefficients required')
    values = [_rational(c) for c in coefficients]
    if values[-1] == 0:
        raise ValueError('nonzero final polynomial coefficient required')
    return sum(c*X[0]**i for i, c in enumerate(values))


def generator(token):
    if type(token) is dict:
        if set(token) not in ({'inverse'}, {'polynomial'}):
            raise ValueError('only separate univariate polynomial/inverse tokens are admitted')
        key = next(iter(token))
        value = polynomial(token[key])
        return {(0, 0): 1/value if key == 'inverse' else value}
    if type(token) is not str or token not in TOKENS:
        raise ValueError('undeclared native token; mixed denominators are not admitted')
    return {'C': {(0, 0): X[0]}, 'Cinv': {(0, 0): 1/X[0]},
            'e': {(1, 0): s.Integer(1)}, 's': {(0, 1): s.Integer(1)},
            'u': {(0, 0): U}, 'uinv': {(0, 0): 1/U}}[token]


def word_value(word, precision):
    result = ONE
    for token in word:
        result = multiply(result, generator(token), precision)
    return result


def separate_denominators(f, n):
    """Exact polynomial factor certificate that no mixed denominator survived."""
    numerator, denominator = s.fraction(s.cancel(f))
    constant, factors = s.factor_list(denominator)
    rows = []
    for factor, exponent in factors:
        variables = factor.free_symbols.intersection(set(X))
        if len(variables) > 1 or any(v not in X[:n+1] for v in variables):
            raise AssertionError('a mixed-prefix denominator escaped the native grammar')
        if variables and U in factor.free_symbols:
            raise AssertionError('the Q[C] parser produced an undeclared coefficient denominator')
        if not factor.free_symbols.issubset(set(X[:n+1]) | {U}):
            raise AssertionError('undeclared normal variable')
        rows.append({'factor': str(factor), 'power': exponent,
                     'prefix': str(next(iter(variables))) if variables else 'coefficient'})
    return numerator, denominator, rows


def construct(packet):
    if type(packet) is not dict or set(packet) != {'precision', 'terms'}:
        raise ValueError('exact precision/terms fields required')
    precision, terms = packet['precision'], packet['terms']
    if type(precision) is not int or not 1 <= precision <= 5:
        raise ValueError('precision must be an integer in 1..5')
    if type(terms) is not list or len(terms) > 16:
        raise ValueError('at most 16 rational word terms required')
    result, total = {}, 0
    for term in terms:
        if type(term) is not dict or set(term) != {'coefficient', 'word'}:
            raise ValueError('exact coefficient/word fields required')
        word = term['word']
        if type(word) is not list or len(word) > 8:
            raise ValueError('at most eight tokens per word')
        total += len(word)
        if total > 48:
            raise ValueError('at most 48 tokens per request')
        result = add(result, scale(word_value(word, precision), _rational(term['coefficient'])))
    normal = []
    for (n, power), f in sorted(result.items()):
        _, _, factors = separate_denominators(f, n)
        normal.append({'e_count': n, 's_power': power, 'prefix_function': str(f),
                       'denominator_factors': factors})
    return {'schema': 'Theory306NativeRationalPrefixJet-v1', 'precision': precision,
            'normal_terms': normal, 'univariate_rational_extension_executed': True,
            'inverse_scope': 'nonzero Q[C] polynomials of degree at most four',
            'native_receiver': 'actual W_rat/(e)^p inside A/I^p',
            'coefficient_shadow': 'Laurent Q[u], not an actual E nonzero oracle',
            'mixed_denominator_inverses_admitted': False,
            'full_native_A_section_obstruction': False, 'automatic_promotions': 0}


def matrix_polynomial(f, variable, matrix):
    out = s.zeros(matrix.rows)
    for coefficient in s.Poly(f, variable).all_coeffs():
        out = out*matrix+coefficient*s.eye(matrix.rows)
    return out


def reconstruct(value, cm, em, sm, um):
    """Independent finite native matrix evaluation of a prefix normal form."""
    result = s.zeros(cm.rows)
    for (n, power), f in value.items():
        numerator, denominator, _ = separate_denominators(f, n)
        constant, factors = s.factor_list(denominator)
        coefficient_den = s.sympify(constant)
        local_den = [s.Integer(1)]*(n+1)
        for factor, exponent in factors:
            variables = factor.free_symbols.intersection(set(X))
            if variables:
                local_den[X.index(next(iter(variables)))] *= factor**exponent
            else:
                coefficient_den *= factor**exponent
        denominators = [matrix_polynomial(local_den[i], X[i], cm).inv() for i in range(n+1)]
        for powers, coefficient in s.Poly(numerator, *X[:n+1]).terms():
            coefficient /= coefficient_den
            term = s.diag(*(coefficient.subs(U, um[i, i]) for i in range(cm.rows)))
            for i, exponent in enumerate(powers):
                term = term*cm**exponent*denominators[i]
                if i < n:
                    term = term*em
            result += term*sm**power
    return result.applyfunc(s.cancel)


def matrix_checks():
    from theory300_native import alternating_receiver
    receiver = alternating_receiver((2, -3))
    substitutions = {receiver['b']: s.Integer(3), receiver['u']: s.Integer(2), receiver['s']: s.Integer(5)}
    um, sm, bm, em = [receiver[k].subs(substitutions).applyfunc(s.simplify) for k in ('U', 'S', 'B', 'e')]
    cm = bm+um.inv()*em
    inverse = {'inverse': [1, 0, 1]}
    words = [['s', inverse], [inverse, 's', 'e'], ['s', 's', inverse],
             [inverse, 'e', inverse, 'e'], ['e', 'u', inverse, 's'],
             ['s', {'inverse': [2, 1]}, 'Cinv']]
    for word in words:
        direct = s.eye(cm.rows)
        for token in word:
            if type(token) is dict:
                key = next(iter(token))
                f = polynomial(token[key])
                factor = matrix_polynomial(f, X[0], cm)
                direct *= factor.inv() if key == 'inverse' else factor
            else:
                direct *= {'C': cm, 'Cinv': cm.inv(), 'e': em, 's': sm, 'u': um, 'uinv': um.inv()}[token]
        assert direct == reconstruct(word_value(word, 3), cm, em, sm, um)
    return {'receiver_size': cm.rows, 'precision': 3, 'words_checked': len(words),
            'q_C2_plus_1_determinant': str((cm*cm+s.eye(cm.rows)).det())}


def receipt():
    inv = {'inverse': [1, 0, 1]}
    poly = {'polynomial': [1, 0, 1]}
    qv, iv, sv = generator(poly), generator(inv), generator('s')
    assert multiply(qv, iv, 5) == multiply(iv, qv, 5) == ONE
    curvature = commutator(sv, iv, 5)
    expected = {(2, 0): (X[0]+X[2])/(U*(X[0]**2+1)*(X[2]**2+1))}
    assert add(curvature, scale(expected, -1)) == {}
    return {'schema': 'Theory306NativeRationalChecks-v1',
            'baseline': '7167b0488ef73250facf822c724368dd04055ffe',
            'both_inverse_orders': True, 'matrix_checks': matrix_checks(),
            'inverse_curvature': construct({'precision': 5, 'terms': [
                {'coefficient': 1, 'word': ['s', inv]}, {'coefficient': -1, 'word': [inv, 's']}]}),
            'authority': 'implemented rational prefix algebra; native realization inherited from reviewed Theory305 theorem',
            'automatic_promotions': 0}
