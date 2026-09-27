"""Exact companions to T284 native reconstruction; no native category is executed.

CLI writes JSON to stdout only. All examples are one mathematical family.
"""

from __future__ import annotations

import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import platform


ROOT = Path(__file__).resolve().parents[1]
BASELINE = "98e56028ecf097520d1746e9d0a3da106a7d81a4"
DESIGN = ROOT / "theory284-solid-design.json"


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def degree_guard(n):
    if type(n) is not int or not 0 <= n <= 12:
        raise ValueError("literal degree in 0..12 required")
    return n


def v2(x):
    x = F(x)
    if not x:
        raise ValueError("valuation of zero is not a finite integer")
    n, d, out = abs(x.numerator), x.denominator, 0
    while n % 2 == 0:
        n //= 2
        out += 1
    while d % 2 == 0:
        d //= 2
        out -= 1
    return out


def dyadic(x):
    d = F(x).denominator
    return d & (d - 1) == 0


def split_two(x):
    """Exact rational companion to x=b+a, b 2-integral, a dyadic."""
    x = F(x)
    d, e = x.denominator, 0
    while d % 2 == 0:
        d //= 2
        e += 1
    if not e:
        return x, F(0)
    modulus = 2**e
    residue = x.numerator * pow(d, -1, modulus) % modulus
    a = F(residue, modulus)
    b = x - a
    assert b.denominator % 2 == 1 and dyadic(a)
    return b, a


def conv(a, b, n):
    return sum((a[i] * b[n - i] for i in range(n + 1)), F(0))


def d0_associate(f):
    degree_guard(len(f) - 1)
    f = list(map(F, f))
    if not f[0] or any(x.denominator % 2 == 0 for x in f):
        raise ValueError("2-integral coefficients and nonzero constant required")
    valuation = v2(f[0])
    modulus = 2**valuation
    q, c = [F(modulus) / f[0]], [F(modulus)]
    for n in range(1, len(f)):
        s = sum((f[i] * q[n - i] for i in range(1, n + 1)), F(0))
        cn = 0 if modulus == 1 else s.numerator * pow(s.denominator, -1, modulus) % modulus
        q.append((cn - s) / f[0])
        c.append(F(cn))
    assert v2(q[0]) == 0
    assert all(x.denominator % 2 for x in q)
    assert all(conv(f, q, n) == c[n] for n in range(len(f)))
    return q, c


def g_associate(f):
    degree_guard(len(f) - 1)
    f = list(map(F, f))
    if any(not dyadic(x) for x in f) or f[0].denominator != 1 or f[0].numerator % 2 == 0:
        raise ValueError("dyadic coefficients and nonzero odd integer constant required")
    q, c = [F(1)], [f[0]]
    for n in range(1, len(f)):
        s = sum((f[i] * q[n - i] for i in range(1, n + 1)), F(0))
        _, qn = split_two(-s / f[0])
        q.append(qn)
        cn = f[0] * qn + s
        assert cn.denominator == 1
        c.append(cn)
    assert all(dyadic(x) for x in q)
    assert all(conv(f, q, n) == c[n] for n in range(len(f)))
    return q, c


class DGWords:
    """Typed free dg paths, with an explicitly supplied finite rewrite system."""

    def __init__(self, symbols, differential, rewrites=None):
        self.symbols = {"1R": ("R", "R", 0), "1V": ("V", "V", 0), **symbols}
        self.differential = differential
        self.rewrites = rewrites or {}

    def normalize(self, word):
        word = tuple(word)
        if not word:
            raise ValueError("a typed identity must specify its vertex")
        for left, right in zip(word, word[1:]):
            if self.symbols[left][0] != self.symbols[right][1]:
                raise ValueError(f"noncomposable path {word}")
        source, target = self.symbols[word[-1]][0], self.symbols[word[0]][1]
        word = tuple(x for x in word if not x.startswith("1"))
        if not word:
            assert source == target
            return F(1), ("1" + source,)
        coefficient = F(1)
        while True:
            changed = False
            for pattern, (factor, replacement) in self.rewrites.items():
                for i in range(len(word) - len(pattern) + 1):
                    if word[i:i + len(pattern)] == pattern:
                        coefficient *= factor
                        if not coefficient:
                            return F(0), ()
                        word = word[:i] + replacement + word[i + len(pattern):]
                        changed = True
                        break
                if changed:
                    break
            if not changed:
                return coefficient, word

    def poly(self, terms):
        out = {}
        for word, value in terms:
            factor, key = self.normalize(word)
            if factor and value:
                out[key] = out.get(key, F(0)) + factor * value
        return {w: v for w, v in out.items() if v}

    def atom(self, name):
        return {(name,): F(1)}

    def add(self, *polys):
        return self.poly((w, v) for p in polys for w, v in p.items())

    def scale(self, value, p):
        return {w: value * v for w, v in p.items() if value * v}

    def mul(self, *polys):
        out = polys[0]
        for p in polys[1:]:
            out = self.poly((a + b, x * y) for a, x in out.items() for b, y in p.items())
        return out

    def d(self, p):
        terms = []
        for word, value in p.items():
            prefix_degree = 0
            for i, symbol in enumerate(word):
                sign = -1 if prefix_degree % 2 else 1
                for replacement, factor in self.differential.get(symbol, {}).items():
                    terms.append((word[:i] + replacement + word[i + 1:], value * sign * factor))
                prefix_degree += self.symbols[symbol][2]
        return self.poly(terms)


def word_checks():
    symbols = {
        "e": ("R", "R", -1), "r1": ("R", "V", 0), "r2": ("R", "V", 0),
        "l1": ("V", "R", 1), "l2": ("V", "R", 1),
        "h1": ("V", "V", 0), "h2": ("V", "V", 0), "k": ("R", "R", 0),
    }
    diff = {"e": {("1R",): F(1)}, "h1": {("r1", "l1"): F(1)},
            "h2": {("r2", "l2"): F(1)}, "k": {("l1", "r2"): F(1)}}
    w = DGWords(symbols, diff)
    a = {s: w.atom(s) for s in symbols}
    f1 = w.add(w.mul(a["r1"], a["e"], a["l1"]), w.scale(-1, a["h1"]))
    f2 = w.add(w.mul(a["r2"], a["e"], a["l2"]), w.scale(-1, a["h2"]))
    A = w.add(w.mul(a["r1"], a["k"]), w.scale(-1, w.mul(a["h1"], a["r2"])))
    B = w.add(w.mul(a["k"], a["l2"]), w.mul(a["l1"], a["h2"]))
    reduced = w.add(w.mul(A, a["e"], a["l2"]), w.scale(-1, w.mul(a["r1"], a["e"], B)),
                    w.mul(a["h1"], a["h2"]))
    primitive = w.mul(a["r1"], a["e"], a["k"], a["e"], a["l2"])
    for p in [*a.values(), f1, f2, A, B, primitive]:
        assert not w.d(w.d(p))
    assert not w.d(f1) and not w.d(f2) and not w.d(A) and not w.d(B)
    assert not w.add(w.mul(f1, f2), w.scale(-1, reduced), w.d(primitive))
    assert not w.d(reduced)
    try:
        w.mul(a["r1"], a["r2"])
    except ValueError:
        pass
    else:
        raise AssertionError("ill-typed composition admitted")

    symbols2 = {
        "e": ("R", "R", -1), "r": ("R", "V", 0), "c": ("V", "R", 0),
        "ls": ("V", "R", 1), "s": ("V", "V", 0), "kg": ("R", "R", 0),
        "lg": ("V", "R", 1), "ly": ("V", "R", 1), "lgy": ("V", "R", 1),
    }
    diff2 = {"e": {("1R",): F(1)}, "c": {("ls",): F(1)}, "kg": {("lg", "r"): F(1)}}
    rules = {("r", "c"): (F(1), ("s",)), ("r", "kg"): (F(0), ()),
             ("kg", "ly"): (F(-1), ("lgy",))}
    rules.update({("r", name): (F(0), ()) for name in ("ls", "lg", "ly", "lgy")})
    z = DGWords(symbols2, diff2, rules)
    b = {s: z.atom(s) for s in symbols2}
    phi = {s: z.mul(b["r"], b["e"], b[s]) for s in ("ls", "lg", "ly", "lgy")}
    scalar_primitive = z.mul(b["r"], b["e"], b["c"])
    assert not z.add(z.d(scalar_primitive), z.scale(-1, b["s"]), phi["ls"])
    g_primitive = z.mul(b["r"], b["e"], b["kg"], b["e"], b["ly"])
    assert not z.add(z.mul(phi["lg"], phi["ly"]), z.scale(-1, phi["lgy"]), z.d(g_primitive))
    for p in [*b.values(), *phi.values(), scalar_primitive, g_primitive]:
        assert not z.d(z.d(p))
    return {"generic_product_reduction": True, "scalar_lift_sign": True,
            "second_field_product_sign": True, "closed_secondary_outputs": True,
            "typed_rejection": True, "authority": "formal finite dg word algebra only"}


def run():
    design = json.loads(DESIGN.read_text())
    assert design["baseline"] == BASELINE and design["automatic_promotions"] == 0
    assert design["bounds"] == {
        "series_degrees": [0, 12], "dyadic_denominator_exponents": [0, 12],
        "coefficient_numerators": [-16, 16], "coefficient_odd_denominators": [1, 3, 5, 7],
        "odd_constants": [-9, -7, -5, -3, -1, 1, 3, 5, 7, 9],
        "two_adic_constant_valuations": [0, 5], "formal_word_max_length": 7,
    }
    for path, expected in design["dependency_sha256"].items():
        assert digest(ROOT / path) == expected, path
    for source in design["sources"]:
        assert digest(ROOT / source["path"]) == source["sha256"], source["path"]
    words = word_checks()
    split_cases = d_cases = g_cases = 0
    for n in range(-16, 17):
        for e in range(13):
            for odd in (1, 3, 5, 7):
                x = F(n, 2**e * odd)
                b, a = split_two(x)
                assert b + a == x and b.denominator % 2 == 1 and dyadic(a)
                split_cases += 1
    for n in range(13):
        for m in design["bounds"]["odd_constants"]:
            for val in range(6):
                f = [F(2**val * m, 3)] + [F((-1)**i * (i + 2), 2 * i + 1) for i in range(1, n + 1)]
                d0_associate(f)
                d_cases += 1
            g = [F(m)] + [F((-1)**i * (i + 1), 2**i) for i in range(1, n + 1)]
            g_associate(g)
            g_cases += 1
    h = [F(1, 2**(n*n)) for n in range(13)]
    inv = [F(1)]
    for n in range(1, 13):
        inv.append(-sum((h[i] * inv[n-i] for i in range(1, n+1)), F(0)))
    assert all(conv(h, inv, n) == (1 if n == 0 else 0) for n in range(13))
    assert all(dyadic(x) for x in inv)
    rejected = 0
    for bad in (True, False, -1, 13, 1.0, "1", None):
        try:
            degree_guard(bad)
        except ValueError:
            rejected += 1
        else:
            raise AssertionError("degree guard failure")
    for func, bad in ((d0_associate, [0]), (d0_associate, [F(1, 2)]),
                      (g_associate, [2]), (g_associate, [1, F(1, 3)])):
        try:
            func(bad)
        except ValueError:
            rejected += 1
        else:
            raise AssertionError("coefficient guard failure")
    return {
        "schema": "Theory284-solid-companion-v1", "baseline": BASELINE,
        "automatic_promotions": 0, "pass": True,
        "design_sha256": digest(DESIGN), "proof_sha256": digest(ROOT / "theory284-solid.md"),
        "script_sha256": digest(__file__), "environment": {"python": platform.python_version()},
        "dg_words": words,
        "coefficient_splits": split_cases, "D0_associates": d_cases, "G_associates": g_cases,
        "inverse_coefficients_checked": 13, "malformed_inputs_rejected": rejected,
        "h_valuation_profile": [-n*n for n in range(13)],
        "inverse_first_five": [str(x) for x in inv[:5]],
        "independent_mathematical_families": 1,
        "authority": "exact finite algebra companions; not native category execution or infinite proof",
        "non_claims": design["non_claims"],
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-frozen", action="store_true", required=True)
    parser.parse_args()
    print(json.dumps(run(), indent=2, sort_keys=True))
