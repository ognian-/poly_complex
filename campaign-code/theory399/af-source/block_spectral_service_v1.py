"""Rigorous positive heat/zeta tails for actual congruence-block coarsenings.

Run with the Sage Python interpreter via glibc-local-run, followed by this
absolute file path and `--input request.json`; current-execution-v1.json pins it.
Integer block_group_size groups consecutive inherited blocks. Positive rational
spectral_scale rescales the entire generator. The receiver stays explicit.
"""
from sage.all import QQ, RealBallField, RealIntervalField
from pathlib import Path
from hashlib import sha256
import argparse
import json
import re

ROOT = Path(__file__).resolve().parents[3]
BASE_DIM = 419004
SOURCE = 'campaign-code/theory398/root/af-block-form-v1.json'
SOURCE_SHA = '3467f802f59b741958723c215206912c863e3f30014e4b8db8c751f6538a46a7'


def prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def blocks(count, group_size=1):
    p, end = 3, 0
    for j in range(count):
        previous = end
        primes = []
        for _ in range(group_size):
            while not prime(p):
                p += 2
            order, length = p * (p * p - 1), 1
            while 6 ** length < order:
                length += 1
            end += length
            primes.append(p)
            p += 2
        yield dict(index=j + 1, primes=primes, previous_end=previous, end=end,
                   eigenvalue=QQ(46 * 6 ** (end - 1) - 6) / 5,
                   multiplicity=BASE_DIM * (36 ** end - 36 ** previous))


def rational(x):
    if type(x) is not str or len(x) > 2048 or re.fullmatch(r'-?[0-9]+(?:/[1-9][0-9]*)?', x) is None:
        raise ValueError('Exact rational string required')
    return QQ(x)


def evaluate(p):
    required = {'schema','receiver','trace','mode','argument','block_group_size','spectral_scale','absolute_bits','term_budget'}
    if type(p) is not dict or set(p) != required:
        raise ValueError('Exact spectral request fields required')
    if p['schema'] != 'Theory399BlockSpectrumRequest-v1' or p['receiver'] != 'actual-PF-AF-congruence-block-coarsening':
        raise ValueError('Actual congruence block receiver required')
    if p['trace'] != 'positive-Hilbert-trace-minus-104436-kernel':
        raise ValueError('Hilbert trace cannot be replaced by PF state or boundary-amplified trace')
    if p['mode'] not in ['heat','zeta-real']:
        raise ValueError('Only positive heat and real convergent zeta are implemented')
    h, bits, budget = p['block_group_size'], p['absolute_bits'], p['term_budget']
    if type(h) is not int or not 1 <= h <= 4:
        raise ValueError('Whole inherited block group size must be an integer in1..4')
    if type(bits) is not int or not 24 <= bits <= 80:
        raise ValueError('Absolute precision budget24..80 required')
    if type(budget) is not int or not 1 <= budget <= 96:
        raise ValueError('Term budget1..96 required')
    q, z = rational(p['spectral_scale']), rational(p['argument'])
    if not QQ(1)/100 <= q <= 100:
        raise ValueError('Positive spectral scale in[1/100,100] required')
    if p['mode'] == 'heat' and not QQ(10)**(-300) <= z <= 100:
        raise ValueError('Positive heat time in[10^-300,100] required')
    if p['mode'] == 'zeta-real' and not QQ(9)/4 <= z <= 8:
        raise ValueError('Implemented convergent real zeta domain is[9/4,8]')
    raw = (ROOT / SOURCE).read_bytes()
    if sha256(raw).hexdigest() != SOURCE_SHA:
        raise ValueError('Inherited actual block spectrum evidence changed')
    prec = max(256, bits + 2 * max(z.denominator().nbits(), z.numerator().nbits()) + 192)
    R, I = RealBallField(prec), RealIntervalField(prec)
    rows = list(blocks(budget + 1, h))
    first_end = rows[0]['end']
    A, delta = QQ(23)/15, QQ(6)/5
    K = QQ(BASE_DIM) / (q * (A - delta / 6**first_end))**2
    threshold = QQ(2)**(-bits - 8)
    if p['mode'] == 'heat':
        total = R(314568) * (-R(z * q * 4)).exp()
    else:
        total = R(314568) * (-R(z) * R(q * 4).log()).exp()
    tail = None
    for used, row in enumerate(rows[:-1], 1):
        mu = q * row['eigenvalue']
        nxt = q * rows[used]['eigenvalue']
        if p['mode'] == 'heat':
            total += R(row['multiplicity']) * (-R(z * mu)).exp()
            x = z * nxt
            if x < 2:
                continue
            decay_ratio = 36 * (-R(5 * x)).exp()
            tail = R(K / z**2) * R(x**2) * (-R(x)).exp() / (1-decay_ratio)
        else:
            total += R(row['multiplicity']) * (-R(z) * R(mu).log()).exp()
            tail = R(K) * (R(2-z)*R(nxt).log()).exp() / (1-(R(2-z)*R(6).log()).exp())
        if I(tail).upper() < threshold:
            break
    else:
        raise ValueError('Declared finite term budget cannot certify requested tail')
    enclosure = I(total) + I(0, I(tail).upper())
    if enclosure.absolute_diameter() >= QQ(2)**(-bits):
        raise ValueError('Working precision failed requested absolute width')
    def endpoints(x):
        return [str(x.lower().exact_rational()), str(x.upper().exact_rational())]
    return dict(schema='Theory399BlockSpectrumCheckedValue-v1', request=p,
                inherited_input=dict(path=SOURCE,sha256=SOURCE_SHA,bytes=len(raw)),
                working_bits=int(prec), series_terms=used,
                final_block_end=rows[used-1]['end'], next_block_end=rows[used]['end'],
                next_eigenvalue=str(nxt), dimension_over_eigenvalue_squared_bound=str(K),
                guaranteed_eigenvalue_ratio=6, tail_upper_bound=str(threshold),
                tail_upper_bound_policy='Dyadic upper bound certified above the internal Arb tail; avoids materializing enormous dyadic denominators.',
                internal_tail_ball=str(tail),
                value_interval=endpoints(enclosure), value_ball=str(R(enclosure)),
                width_below_requested=True, kernel_dimension=104436,
                base_positive_multiplicity=314568, base_positive_eigenvalue=str(4*q),
                heat_limsup_coefficient=str(QQ(BASE_DIM)*(QQ(30)/46)**2/q**2)+' * 4/e^2',
                no_meromorphic_continuation_inferred=True,
                native_composition=False, automatic_promotions=0)


def request(mode='heat', argument='1/1000', group=1, scale='1', bits=50, budget=64):
    return dict(schema='Theory399BlockSpectrumRequest-v1',
                receiver='actual-PF-AF-congruence-block-coarsening',
                trace='positive-Hilbert-trace-minus-104436-kernel', mode=mode,
                argument=argument,block_group_size=group,spectral_scale=scale,
                absolute_bits=bits,term_budget=budget)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--input', required=True)
    args = ap.parse_args()
    print(json.dumps(evaluate(json.loads(Path(args.input).read_text())), indent=2, sort_keys=True))
