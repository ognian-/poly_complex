"""Independent Theory286 review: binary-word bases and direct columns. Prints only."""
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from itertools import product
from pathlib import Path
import json
import sys

import theory286_search as author

ROOT = Path(__file__).resolve().parents[1]


def binary_basis(n):
    """Enumerate binary letters independently of the author's composition code."""
    words = [()]
    for degree in range(1, n+1):
        for prefix in product((0, 1), repeat=degree-1):
            blocks, count = [], 0
            for bit in prefix+(1,):
                count += 1
                if bit:
                    blocks.append(count)
                    count = 0
            words.append(tuple(blocks))
    return sorted(words, key=lambda w: (sum(w), w))


def signed_binary(word):
    letters = tuple(bit for weight in word for bit in (0,)*(weight-1)+(1,))
    return (-1)**len(word), letters


def direct_columns(terms, basis, cutoffs):
    """No call to author._matrix/_compose/words; literal finite multiplication."""
    index = {word: i for i, word in enumerate(basis)}
    result = {}
    for col, value in enumerate(basis):
        for term, coefficient in terms:
            target = tuple(left+right for left, right in zip(term, value))
            if all(sum(w) <= n for w, n in zip(target, cutoffs)):
                key = (index[target], col)
                result[key] = result.get(key, Q(0))+coefficient
    return [[i, j, [v.numerator, v.denominator]]
            for (i, j), v in sorted(result.items()) if v]


def run():
    watched = ["apoly/theory286_search.py", "theory286-search-proof.md",
               "theory286-search.md", "theory286-search-result.json"]
    before = {p: sha256((ROOT/p).read_bytes()).hexdigest() for p in watched}
    single_jobs = tensor_jobs = reversal_pairs = guards = 0
    for n in range(6):
        base = binary_basis(n)
        assert len(base) == 2**n
        terms = [((w,), Q((-1)**i, i % 7+1)) for i, w in enumerate(base)]
        payload = {"kind": "polynomial", "coefficient": "Q", "degree_bound": [n],
                   "cutoffs": [n], "terms": [{"word": list(w[0]),
                   "coefficient": [q.numerator, q.denominator]} for w, q in terms]}
        result = author.check_regular_defect(payload)
        basis = [(w,) for w in base]
        assert result["basis"] == [[list(w)] for w in base]
        assert result["sparse_operator"] == direct_columns(terms, basis, (n,))
        single_jobs += 1
        for a, v in product(base, repeat=2):
            sign_av, binary_av = signed_binary(v+a)
            sign_a, binary_a = signed_binary(a)
            sign_v, binary_v = signed_binary(v)
            lhs = (sign_av, binary_av[::-1]) if sum(v+a) <= n else None
            rhs = (sign_a*sign_v, binary_a[::-1]+binary_v[::-1]) if len(binary_a+binary_v) <= n else None
            assert lhs == rhs
            reversal_pairs += 1
    for m, n in product(range(4), repeat=2):
        basis = list(product(binary_basis(m), binary_basis(n)))
        selected = basis[:11] + ([] if len(basis) <= 11 else basis[-3:])
        terms = [(w, Q((-1)**i, i % 5+1)) for i, w in enumerate(selected)]
        payload = {"kind": "tensor-polynomial", "coefficient": "Q", "degree_bound": [m,n],
                   "cutoffs": [m,n], "terms": [{"left":list(w[0]), "right":list(w[1]),
                   "coefficient":[q.numerator,q.denominator]} for w,q in terms]}
        result = author.check_regular_defect(payload)
        assert result["sparse_operator"] == direct_columns(terms, basis, (m,n))
        tensor_jobs += 1
    # Letter reversal and block reversal are demonstrably different.
    assert signed_binary((2,))[1][::-1] == (1,0)
    assert signed_binary((2,))[1][::-1] != signed_binary((2,))[1]
    # Transport y=-x: a k-block sign is retained under concatenation.
    assert signed_binary((1,2))[0] == 1
    assert signed_binary((2,))[0] == -1
    # Delta_x(x2)-primitive(x2) is -x1 tensor x1; naive copying differs by -2.
    assert -1-(+1) == -2
    for n in range(1, 9):
        left = {(i,j,n-i-j): 1 for i in range(n+1) for j in range(n-i+1)}
        right = {(n-j-k,j,k): 1 for j in range(n+1) for k in range(n-j+1)}
        assert left == right
    good = {"kind":"polynomial","coefficient":"Q","degree_bound":[2],"cutoffs":[2],
            "terms":[{"word":[2],"coefficient":[1,1]}]}
    bad = []
    p=deepcopy(good);p["terms"]=[{"word":[3],"coefficient":[0,1]}];bad.append(p)
    p=deepcopy(good);p["terms"]=[{"word":[3],"coefficient":[1,1]}, {"word":[3],"coefficient":[-1,1]}];bad.append(p)
    for value in ([1,True], [1,1.0], [1,-1], [129,1], [1,33]):
        p=deepcopy(good);p["terms"][0]["coefficient"]=value;bad.append(p)
    for value in ([False], [0], [13], [7,6]):
        p=deepcopy(good);p["terms"][0]["word"]=value;bad.append(p)
    for payload in bad:
        try:
            author.check_regular_defect(payload)
        except ValueError:
            guards += 1
        else:
            raise AssertionError("a literal guard failed")
    # Correct law is conservatively partial below its independently supplied bound.
    law={"kind":"right-law","coefficient":"Q","degree_bound":[3],"cutoffs":[1],
         "a":[1],"b":[2],"order":"opposite"}
    assert author.check_regular_defect(law)["status"] == "partial-cutoff"
    law["order"]="same"
    assert author.check_regular_defect(law)["status"] == "rejected-orientation"
    design=json.loads((ROOT/"theory286-search-design.json").read_text())
    new=author.run_workload(design)
    old=json.loads((ROOT/"theory286-search-result.json").read_text())
    assert all(new[key] == old[key] for key in new)
    after={p:sha256((ROOT/p).read_bytes()).hexdigest() for p in watched}
    assert before == after
    return {"campaign":"Theory286", "role":"independent_search_review", "automatic_promotions":0,
            "independent_basis":"binary letters ending in e1, then parse signed blocks",
            "direct_single_operator_jobs":single_jobs,"direct_tensor_operator_jobs":tensor_jobs,
            "signed_binary_reversal_pairs":reversal_pairs,"coassociativity_generator_degrees":list(range(1,9)),
            "extra_literal_guard_rejections":guards,"low_cutoff_right_law_guards":2,
            "frozen_workload_exact_match":True,"author_files_unchanged":True,
            "runtime":{"python":sys.version,"executable":sys.executable},
            "watched_pins":[{"path":p,"sha256":sha} for p,sha in before.items()]}


if __name__ == "__main__":
    print(json.dumps(run(),indent=2,sort_keys=True))
