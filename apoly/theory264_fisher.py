"""Exact finite statistical folds, with parameter and conditional loss retained.

Not an estimator, general manifold constructor, or automatic atlas promotion.
"""
from fractions import Fraction as Q
from theory263_leaf_information import rank, enumerated_masses, positive_weights


def rational(x):
    if type(x) not in (int, str, Q):
        raise ValueError('exact rational input required')
    try:
        return Q(x)
    except (ValueError, ZeroDivisionError) as error:
        raise ValueError('well-defined exact rational input required') from error


def outer(a, b):
    return [[x*y for y in b] for x in a]


def covariance(probabilities, features):
    d = len(features[0])
    mean = [sum(p*t[j] for p, t in zip(probabilities, features)) for j in range(d)]
    cov = [[sum(p*(t[j]-mean[j])*(t[k]-mean[k]) for p, t in zip(probabilities, features))
            for k in range(d)] for j in range(d)]
    return mean, cov


def fold_information(masses, features, labels):
    """Fisher at a positive exponential-family point, in the supplied features.

    p_theta(x) proportional to masses[x] exp(theta.features[x]); theta=0.
    Labels define an actual deterministic statistic, not a metric quotient.
    """
    if not isinstance(masses, list) or not 1 <= len(masses) <= 4096:
        raise ValueError('finite nonempty support of at most 4096 required')
    n = len(masses)
    if not isinstance(features, list) or len(features) != n or not features or not isinstance(features[0], list):
        raise ValueError('one feature vector per support point required')
    d = len(features[0])
    if not 1 <= d <= 64 or any(not isinstance(t, list) or len(t) != d for t in features):
        raise ValueError('rectangular feature chart of dimension 1..64 required')
    if not isinstance(labels, list) or len(labels) != n or any(type(y) not in (int, str) for y in labels):
        raise ValueError('explicit scalar statistic labels required')
    masses = list(map(rational, masses)); features = [[rational(t) for t in row] for row in features]
    if any(m <= 0 for m in masses):
        raise ValueError('strict positivity is essential')
    z = sum(masses); p = [m/z for m in masses]
    fibres = {}
    for i, y in enumerate(labels):
        fibres.setdefault((type(y).__name__, y), []).append(i)
    mean, full = covariance(p, features)
    block_means, block_p, conditionals, loss = [], [], [], [[Q(0)]*d for _ in range(d)]
    differences = []
    for label, indices in fibres.items():
        py = sum(p[i] for i in indices); conditional = [p[i]/py for i in indices]
        mu, cov = covariance(conditional, [features[i] for i in indices])
        block_p.append(py); block_means.append(mu)
        conditionals.append({'label': label[1], 'indices': indices, 'probability': py,
                             'conditional_probabilities': conditional, 'conditional_covariance': cov})
        for i in indices[1:]:
            differences.append([a-b for a, b in zip(features[i], features[indices[0]])])
        for j in range(d):
            for k in range(d):
                loss[j][k] += py*cov[j][k]
    _, coarse = covariance(block_p, block_means)
    if any(full[j][k] != coarse[j][k] + loss[j][k] for j in range(d) for k in range(d)):
        raise AssertionError('total-covariance identity failed')
    if rank(loss) != rank(differences):
        raise AssertionError('loss rank differs from fibre feature-difference span')
    return {'full': full, 'coarse': coarse, 'loss': loss, 'mean': mean,
            'full_rank': rank(full), 'coarse_rank': rank(coarse), 'loss_rank': rank(loss),
            'fibre_difference_rows': differences, 'fibres': conditionals,
            'coarse_masses': block_p, 'coarse_features': block_means,
            'full_information_preserved': not any(any(row) for row in loss),
            'automatic_promotions': 0}


def pullback(matrix, columns):
    """L^T matrix L; columns are ambient vectors, i.e. a named parameter map."""
    if type(matrix) is not list or not 1 <= len(matrix) <= 64:
        raise ValueError('finite square rational matrix required')
    d = len(matrix)
    if any(type(row) is not list or len(row) != d for row in matrix):
        raise ValueError('finite square rational matrix required')
    matrix = [[rational(x) for x in row] for row in matrix]
    if type(columns) is not list or not 1 <= len(columns) <= 64 or any(type(c) is not list or len(c) != d for c in columns):
        raise ValueError('actual parameter tangent columns required')
    cols = [[rational(x) for x in c] for c in columns]
    return [[sum(a[i]*matrix[i][j]*b[j] for i in range(d) for j in range(d))
             for b in cols] for a in cols]


def leaf_fold(n, leaves, weights, retained_edges):
    _, _, w = positive_weights(n, leaves, weights)
    edges, support = enumerated_masses(n, leaves, w)
    if not isinstance(retained_edges, list) or any(type(i) is not int or not 0 <= i < len(edges) for i in retained_edges):
        raise ValueError('retained edge indices required')
    if len(set(retained_edges)) != len(retained_edges):
        raise ValueError('duplicate statistic coordinates')
    features = [[int(i in chosen) for i in range(len(edges))] for chosen, _ in support]
    labels = [''.join(str(row[i]) for i in retained_edges) for row in features]
    return {'edges': edges, 'support_size': len(support), 'retained_edges': retained_edges,
            **fold_information([m for _, m in support], features, labels)}


def construct(packet):
    if not isinstance(packet, dict) or set(packet) != {'masses', 'features', 'labels'}:
        raise ValueError('FiniteExponentialStatisticInput needs exactly masses, features, labels')
    return fold_information(**packet)


def squared_plucker_pilot():
    """Specified source-formula instance; no generic geometric linearity oracle."""
    n, leaves, q = 4, [0], [Q(1), Q(2), Q(3), Q(5)]
    x = [v*v for v in q]
    weights = [[x[i]*x[j] if i != j else Q(0) for j in range(n)] for i in range(n)]
    edges, support = enumerated_masses(n, leaves, weights)
    squared, features = [], []
    for chosen, mass in support:
        degrees = [0]*n
        for i in chosen:
            a, b = edges[i]; degrees[a] += 1; degrees[b] += 1
        p = Q(1)
        for i in range(n): p *= q[i]**(degrees[i]-1)
        squared.append(p*p); features.append([d-1 for d in degrees])
        if mass != p*p*x[0]*x[1]*x[2]*x[3]:
            raise AssertionError('Plucker-to-edge-weight identity')
    return {'n': n, 'leaves_zero_indexed': leaves, 'q': q, 'x': x,
            'tree_count': len(support), 'squared_coordinate_normalizer': sum(squared),
            'fisher': fold_information(squared, features, list(range(len(support)))),
            'source_linearity_scope': 'codimension-one L^S(X) source formula, supplied generic chart',
            'forgotten': ['orientation sign', 'complex phase'], 'automatic_promotions': 0}
