"""Exact ready-history reachability for the literal initialized base49 machine.

Every tape has separately constant complete-cell tails. The backward macro
uses the actual retained ordered instruction record, then a forward replay
checks every original three-cell microstep and its exact affine checkpoint.
"""
import sys
import json
from pathlib import Path
from fractions import Fraction as Q
from itertools import product

ROOT = Path.cwd()
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "campaign-code/theory366/higher-history"))
import checkpoint_decoder_v1 as C
R = C.R


def decode_absolute(point):
    aligned = C.ready_alignment(point)
    control, relative, left, right = C.decode(point)
    head = aligned["head"]
    low, high = head - len(left[0]), head + len(right[0]) - 1
    data = {j: relative(j - head) for j in range(low, high + 1)}
    lt, rt = left[1], right[1]
    def tape(j):
        return data.get(j, lt if j < low else rt)
    return aligned, data, tape, low, high, lt, rt


def point_of(control, data, head, low, high, lt, rt):
    def tape(j):
        return data.get(j, lt if j < low else rt)
    return C.encode(control, tape, head, min(low - 2, head - 3), max(high + 2, head + 3))


class BudgetStop(ValueError):
    pass


def bounded_point_guard(point, max_prefix_cells=1024, max_rational_bits=8192):
    """Bound decoding before calling the inherited complete mathematical codec."""
    if not isinstance(point,(tuple,list)) or len(point)!=3:
        raise ValueError('literal three rational coordinates')
    point=tuple(Q(v)for v in point)
    if any(max(v.numerator.bit_length(),v.denominator.bit_length())>max_rational_bits for v in point):
        raise BudgetStop('rational bit budget exceeded; no domain/reachability conclusion')
    if point[2]!=Q(1,4):raise ValueError('literal checkpoint plane')
    normalized=None
    for control in R.CONTROLS:
        lo,sigma=C.layout(control)
        if lo[0]<point[0]<lo[0]+sigma and lo[1]<point[1]<lo[1]+sigma:
            normalized=((point[0]-lo[0])/sigma,(point[1]-lo[1])/sigma)
    if normalized is None:raise ValueError('no admitted control square interior')
    for coordinate in normalized:
        x=coordinate;seen=set()
        for _ in range(max_prefix_cells+1):
            if x in seen:raise ValueError('nonconstant periodic full tail')
            seen.add(x);digit=int(R.B*x)
            if digit not in range(1,3*len(R.CELLS),3):raise ValueError('forbidden complete-cell digit')
            if x==Q(digit,R.B-1):break
            x=R.B*x-digit
        else:raise BudgetStop('full-tail prefix budget exceeded; no eventual-constancy/reachability conclusion')
    return point


def certify(point, expected_initial=None, max_work_steps=256, max_microsteps=140000):
    point=bounded_point_guard(point)
    if expected_initial is not None:
        expected_initial=bounded_point_guard(expected_initial)
        initial_alignment=C.ready_alignment(expected_initial)
        if initial_alignment['control']!='Rq' or initial_alignment['head']!=0 or initial_alignment['completed_work_steps']!=0:
            raise ValueError('expected initial point must have literal ready initialization and headzero')
    aligned, data, tape, low, high, lt, rt = decode_absolute(point)
    history = aligned["ordered_history"]
    n = len(history)
    if n > max_work_steps:
        raise BudgetStop("work-history budget exceeded; no reachability conclusion")
    control, head = aligned["control"], aligned["head"]
    final_data = dict(data)
    # Reverse the source macro exactly; the source microsteps will be checked
    # independently on the forward pass, including marks, scans and return.
    for step in range(n - 1, -1, -1):
        ident = history[step]
        ins = R.INSTRUCTIONS[ident]
        if control != "R" + ins["outq"]:
            raise ValueError("instruction output control disagrees with ready control")
        old_head = head - ins["e"]
        old_work, mark, tag = tape(old_head)
        if old_work != ins["write"] or mark:
            raise ValueError("recorded instruction write disagrees with work tape")
        if tape(step + 2)[2] != ident:
            raise ValueError("ordered frontier record disagrees with reverse step")
        data[old_head] = (ins["a"], mark, tag)
        a, m, _ = tape(step + 2)
        data[step + 2] = (a, m, "perp")
        head = old_head
        control = "R" + ins["q"]
    if control != "Rq" or head != 0:
        raise ValueError("backward history does not end at initialized ready head zero")
    for j in range(min(low, 0) - 2, max(high, n + 2) + 3):
        if tape(j)[1:] != (0, "#" if j < 2 else "perp"):
            raise ValueError("backward history does not end at exact initialized tracks")
    initial_data = dict(data)
    initial_point = point_of(control, data, head, low, high, lt, rt)
    if expected_initial is not None and tuple(expected_initial) != initial_point:
        raise ValueError("reconstructed initialized work tape differs from supplied input")
    replay = []
    micro = 0
    p = initial_point
    for step, ident in enumerate(history):
        if control != "Rq":
            raise ValueError("history attempts a work step after a terminal checkpoint")
        if "i" + str(tape(head)[0]) != ident:
            raise ValueError("instruction record disagrees with actual initialized work symbol")
        before_head = head
        expected_count = 2 * step + 7 - 2 * (head + R.INSTRUCTIONS[ident]["e"])
        local_micro = 0
        while True:
            if micro >= max_microsteps:
                raise BudgetStop("microstep budget exceeded; no reachability conclusion")
            window = tuple(tape(head + j) for j in (-1, 0, 1))
            branch = R.branch(control, window)
            if branch is None:
                raise ValueError("initialized replay left actual admitted branch table")
            nxt, e, changed, row = R.step(control, window)
            lo, sigma = C.layout(control)
            next_lo, _ = C.layout(nxt)
            sx, sy = map(Q, branch["linear"])
            tx, ty = map(Q, branch["translation"])
            predicted = (next_lo[0] + sx * (p[0] - lo[0]) + sigma * tx,
                         next_lo[1] + sy * (p[1] - lo[1]) + sigma * ty, Q(1, 4))
            data.update(zip((head - 1, head, head + 1), changed))
            head += e
            control = nxt
            p = point_of(control, data, head, low, high, lt, rt)
            if p != predicted:
                raise ArithmeticError("full infinite-tail affine endpoint square failed")
            micro += 1
            local_micro += 1
            if control in ("Rq", "Rh"):
                check = C.ready_alignment(p)
                if check["completed_work_steps"] != step + 1 or check["ordered_history"] != history[:step + 1]:
                    raise ValueError("forward checkpoint history differs from supplied ordered prefix")
                if local_micro != expected_count:
                    raise ArithmeticError("exact initialized microstep count failed")
                replay.append({"instruction": ident, "old_head": before_head,
                               "new_head": head, "microsteps": local_micro,
                               "all_complete_affine_squares": True})
                break
    if p != tuple(point):
        raise ValueError("full endpoint differs from reconstructed initialized replay")
    return {"status": "certified-reachable", "work_steps": n, "microsteps": micro,
            "max_microstep_theorem_bound": 2 * n * n + 7 * n,
            "initial_point": list(map(str, initial_point)), "final_point": list(map(str, p)),
            "head": head, "control": control, "ordered_history": history, "replay": replay,
            "absolute_tape_not_translation_quotiented": True,
            "finite_support_interval": [low, high], "initial_work_cells": [[j, c[0]] for j, c in sorted(initial_data.items())],
            "initial_left_work_tail": lt[0], "initial_right_work_tail": rt[0]}


def main():
    rows = []
    for length in range(0, 8):
        for word in product((0, 1), repeat=length):
            trace = C.run(list(word), max_steps=150)
            p = tuple(map(Q, trace["final_point"]))
            data, tape = C.initial(list(word))
            initial = C.encode("Rq", tape, 0, -3, len(word) + 3)
            result = certify(p, initial)
            result["input"] = list(word)
            rows.append(result)
    # These use changed complete work tails; all finite cells are decoded.
    for word, left, right in [([0, 0, 0, 1], 1, 1), ([0, 1, 0], 1, 0)]:
        trace = C.run(word, max_steps=200, left_work=left, right_work=right)
        data, tape = C.initial(word, left, right)
        initial = C.encode("Rq", tape, 0, -3, len(word) + 3)
        rows.append(certify(tuple(map(Q, trace["final_point"])), initial))
    # Seam-valid fabricated histories expose why alignment alone was weaker.
    hostiles = []
    valid = C.run([0, 0, 1], max_steps=200)
    aligned, data, tape, low, high, lt, rt = decode_absolute(tuple(map(Q, valid["final_point"])))
    cases = []
    d = dict(data); a, m, h = tape(2); d[2] = (a, m, "i1")
    cases.append(("fabricated early terminal instruction", "Rh", d))
    d = dict(data); j = aligned["head"] + 1; a, m, h = tape(j); d[j] = (1 - a, m, h)
    cases.append(("wrong final work write", "Rh", d))
    cases.append(("wrong ready output control", "Rq", dict(data)))
    for label, ctl, changed in cases:
        p = point_of(ctl, changed, aligned["head"], low, high, lt, rt)
        C.ready_alignment(p)  # all hostiles survive the previous seam checker
        try:
            certify(p)
        except ValueError as e:
            hostiles.append({"label": label, "seam_alignment_passed": True, "reachability_rejected": str(e)})
        else:
            raise AssertionError("fabricated ready history accepted")
    wrong_initial_data, wrong_initial_tape = C.initial([1, 0, 1])
    wrong_initial = C.encode("Rq", wrong_initial_tape, 0, -3, 6)
    try:
        certify(tuple(map(Q, valid["final_point"])), wrong_initial)
    except ValueError as e:
        hostiles.append({"label": "wrong supplied initialized input", "reachability_rejected": str(e)})
    else:
        raise AssertionError("wrong expected initialized input accepted")
    budget_checks=[]
    for label,kwargs in [('workhistory budget',{'max_work_steps':1}),('microstep budget',{'max_microsteps':1})]:
        try:certify(tuple(map(Q,valid['final_point'])),**kwargs)
        except BudgetStop as e:budget_checks.append({'label':label,'status':'bounded-stop','reason':str(e),'unreachable_claimed':False})
        else:raise AssertionError('budget didnot stop')
    out = {"schema": "Theory367InitializedReadyReachability-v2", "automatic_promotions": 0,
           "alphabet_size": 16, "base": 49, "controls": list(R.CONTROLS),
           "actual_machine": R.INSTRUCTIONS, "fixtures": rows, "hostiles": hostiles,
           "complete_affine_squares": sum(r["microsteps"] for r in rows),
           "domain": "rational exact ready checkpoint with separately constant complete-cell tails and initialized permanent # seam",
           "complete_for_domain": "accepted iff actual finite ready history replays from its reconstructed exact initialized tape; optionally compare an explicitly supplied initialized input",
           "default_budgets": {"work_steps": 256, "microsteps": 140000,"rational_bits":8192,"decoded_prefix_cells_per_tail":1024},
           "budget_checks":budget_checks,
           "budget_stop_is_not_unreachable": True, "all_machines_or_PDE_observer": False,
           "original_native_chain_faithfulness": False, "finite_native_port_candidate": True}
    (OUT / "initialized-reachability-receipt-v2.json").write_text(json.dumps(out, indent=2) + "\n")
    print("initialized reachable codec", len(rows), "fixtures", out["complete_affine_squares"], "full endpoint squares", len(hostiles), "hostiles PASS")


if __name__ == "__main__":
    main()
