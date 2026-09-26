"""Bounded post-freeze cost-theorem check; no panel changes or retuning.

Prospective supplement domain: m=1,...,8 in the displayed commutator family,
plus exact closed work-formula checks against the twelve retained panel paths.
"""
from dataclasses import asdict
import json
from unittest.mock import patch

import theory279_ac as stream
import theory264_ac_receiver as ac
import test_theory270_ac_independent as independent


def reduced_length(word):
    return len(independent.independent_reduce(word))


def exact_work_formula(source, data):
    """Separate arithmetic evaluation of proof §5, not native simulation."""
    i, j = data["helper_row"], data["active_row"]
    a, b, epsilon, d = (data[k] for k in ("generator", "other_generator", "epsilon", "d"))
    p, q, c = data["p"], data["q"], tuple(data["conjugator"])
    assert independent.independent_reduce(c+stream.power(b, p)+(epsilon*a,)+stream.power(b, q)+independent.inverse(c)) == source[i]
    D, H, n, c0, N0 = abs(d), abs(d)+1, len(source[j]), len(c), sum(map(len, source))
    work = (c0+1)*N0-c0*(c0+1)+abs(q)*(H+n)
    carry = 0
    for offset in range(n-1, n-data["scanned_letters"]-1, -1):
        letter = source[j][offset]
        u = source[j][:offset]
        sign = 1 if letter > 0 else -1
        if abs(letter) == b:
            carry += sign
            work += H+reduced_length(stream.power(b, carry)+u)
        elif D == 0:
            work += 1+reduced_length(stream.power(b, carry)+u)
        else:
            r = -sign*epsilon*d
            delta = 1 if r > 0 else -1
            if sign != epsilon:
                work += H+reduced_length(stream.power(b, carry)+u+(letter,))
            work += sum(H+reduced_length(stream.power(b, carry+t*delta)+u+
                                         stream.power(b, r-t*delta)) for t in range(D+1))
            carry += r
            if sign != epsilon:
                work += H+reduced_length(stream.power(b, carry)+u)
    if D:
        work += (D+1)*(D+4)//2
    work += 2*data["sign_inversions"]+14*int(data["row_swap"])
    return work


def run():
    panel = json.loads((stream.ROOT/"theory279-ac.json").read_text())
    panel_checks = []
    for row in panel["cases"]:
        source = tuple(tuple(w) for w in row["source"])
        result = row["arms"]["cyclic-stream"]
        formula = exact_work_formula(source, result["recognition"])
        assert formula == result["certificate"]["work"]
        panel_checks.append({"id": row["id"], "exact_work": formula})
    limits = ac.Limits(1024, 512, 1000000)
    rows = []
    with patch.object(ac, "apply", wraps=ac.apply) as native:
        with patch.object(independent, "independent_step", wraps=independent.independent_step) as audit:
            for m in range(1, 9):
                source = ((1,), (1, 2, -1, -2)*(m-1)+(1, 2, -1))
                row = {"m": m, "source": source, "arms": {}, "audit": {}}
                for arm in ("cyclic-stream", "restored-factor"):
                    result = stream.compile_source(source, arm=arm, limits=limits)
                    assert result["status"] == "found"
                    certificate = result["certificate"]
                    if arm == "cyclic-stream":
                        assert (certificate["atomic_length"], certificate["peak_total_length"], certificate["work"]) == (4*m-1, 4*m, 8*m*m+4*m)
                        assert exact_work_formula(source, result["recognition"]) == certificate["work"]
                    else:
                        assert certificate["atomic_length"] == 8*m*m-2*m
                    row["arms"][arm] = result
                    row["audit"][arm] = stream.audit(source, result)
                rows.append(row)
    record = {"schema": "Theory279ACCostTheoremSupplement-v1",
              "timing": "post-freeze, after the unchanged completed prospective panel",
              "domain": "integers m=1 through 8, no selected successes or discarded attempts",
              "limits": asdict(limits), "native_allowance_per_arm": stream.ALLOWANCE,
              "panel_formula_checks": panel_checks, "family": rows,
              "author_native_calls": native.call_count,
              "independent_native_calls": audit.call_count,
              "comparison_panel_mutated": False, "automatic_promotions": 0,
              "pins": {name: stream.sha(stream.ROOT/name) for name in
                       ("theory279-ac-design.json", "theory279-ac.json", "theory279-ac-proof.md",
                        "apoly/theory279_ac.py", "apoly/theory279_ac_supplement.py",
                        "apoly/test_theory270_ac_independent.py")}}
    assert native.call_count == sum(r["arms"][a]["native_calls_total"] for r in rows for a in r["arms"])
    assert audit.call_count == sum(r["audit"][a]["native_calls"] for r in rows for a in r["arms"])
    stream.install(stream.ROOT/"theory279-ac-supplement.json", record)
    return {"family_cases": len(rows), "panel_formula_checks": len(panel_checks),
            "author_native_calls": native.call_count, "independent_native_calls": audit.call_count}


if __name__ == "__main__":
    print(json.dumps(run(), sort_keys=True))
