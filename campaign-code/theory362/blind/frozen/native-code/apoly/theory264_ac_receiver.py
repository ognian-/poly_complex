"""Exact, proof-carrying ordinary/stable Andrews--Curtis receiver.

Independent move and free-reduction kernel.  Only group-ring arithmetic and
Fox differentiation are reused from presentation_residual_core.  No search
transition has mathematical promotion authority.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
import hashlib
import heapq
import itertools
import json
from typing import Iterable

if __package__:
    from .presentation_residual_core import fox_derivative, ring_add, ring_mul, ring_scale
else:
    from presentation_residual_core import fox_derivative, ring_add, ring_mul, ring_scale

Word = tuple[int, ...]
State = tuple[Word, ...]
ORDINARY = "ac-r2-v1"
STABLE = "sac-r8-v1"
TARGET: State = ((1,), (2,))


class GuardError(ValueError):
    """A typed rejection, not evidence of mathematical impossibility."""


def digest(value) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def free_reduce(word: Iterable[int]) -> Word:
    stack: list[int] = []
    for letter in word:
        if type(letter) is not int or letter == 0:
            raise GuardError("letter must be a nonzero integer, not bool")
        if stack and stack[-1] + letter == 0:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def inverse(word: Word) -> Word:
    return tuple(-letter for letter in reversed(word))


def validate_state(state: State, spec: str) -> None:
    if spec not in (ORDINARY, STABLE):
        raise GuardError("unknown receiver")
    if type(state) is not tuple or any(type(w) is not tuple for w in state):
        raise GuardError("state and words must be tuples")
    rank = len(state)
    if (spec == ORDINARY and rank != 2) or not 0 <= rank <= 8:
        raise GuardError("rank guard")
    for word in state:
        if free_reduce(word) != word or any(abs(a) > rank for a in word):
            raise GuardError("state is not freely reduced in its declared alphabet")


@dataclass(frozen=True)
class Move:
    kind: str
    i: int | None = None
    j: int | None = None
    sign: int = 1
    letter: int | None = None


def move_table(spec: str) -> tuple[Move, ...]:
    if spec not in (ORDINARY, STABLE):
        raise GuardError("unknown receiver")
    rows = [Move("invert", 0), Move("invert", 1)]
    rows += [Move("multiply", i, 1 - i, sign) for i in range(2) for sign in (1, -1)]
    rows += [Move("conjugate", i, letter=a) for i in range(2) for a in (1, -1, 2, -2)]
    if spec == ORDINARY:
        return tuple(rows)
    rows += [Move("stabilize")]
    rows += [Move("destabilize", i) for i in range(8)]
    rows += [Move("invert", i) for i in range(2, 8)]
    rows += [Move("multiply", i, j, sign) for i in range(8) for j in range(8)
             if i != j and not (i < 2 and j < 2) for sign in (1, -1)]
    rows += [Move("conjugate", i, letter=sign * g) for i in range(8) for g in range(1, 9)
             if not (i < 2 and g <= 2) for sign in (1, -1)]
    return tuple(rows)


def decode(move_id: int, spec: str) -> Move:
    table = move_table(spec)
    if type(move_id) is not int or not 0 <= move_id < len(table):
        raise GuardError("move id guard")
    return table[move_id]


def apply(state: State, move_id: int, spec: str = ORDINARY) -> State:
    validate_state(state, spec)
    move = decode(move_id, spec)
    rank = len(state)
    if move.kind == "stabilize":
        if rank == 8:
            raise GuardError("max_rank_exceeded")
        return state + ((rank + 1,),)
    i = move.i
    if i is None or i >= rank:
        raise GuardError("relator_out_of_rank")
    old = state[i]
    if move.kind == "destabilize":
        if len(old) != 1 or old[0] < 1:
            raise GuardError("destabilize_precondition")
        g = old[0]
        rest = state[:i] + state[i + 1:]
        if any(abs(a) == g for word in rest for a in word):
            raise GuardError("destabilize_precondition")
        return tuple(tuple(a - (1 if a > 0 else -1) if abs(a) > g else a for a in word)
                     for word in rest)
    if move.kind == "invert":
        new = inverse(old)
    elif move.kind == "multiply":
        if move.j is None or move.j >= rank:
            raise GuardError("relator_out_of_rank")
        other = state[move.j]
        new = free_reduce(old + (other if move.sign == 1 else inverse(other)))
    else:
        if move.letter is None or abs(move.letter) > rank:
            raise GuardError("generator_out_of_rank")
        new = free_reduce((move.letter,) + old + (-move.letter,))
    return state[:i] + (new,) + state[i + 1:]


def inverse_move(move_id: int, spec: str = ORDINARY) -> int:
    move = decode(move_id, spec)
    if move.kind == "invert":
        return move_id
    if move.kind == "multiply":
        wanted = Move("multiply", move.i, move.j, -move.sign)
    elif move.kind == "conjugate":
        wanted = Move("conjugate", move.i, letter=-move.letter)
    else:
        raise GuardError("rank-changing inverse requires an addressed relabeling witness")
    return move_table(spec).index(wanted)


@dataclass(frozen=True)
class Limits:
    max_path_length: int = 2000
    max_total_relator_length: int = 10000
    max_work: int = 5000000

    def validate(self):
        if any(type(v) is not int or v < 0 for v in asdict(self).values()):
            raise GuardError("invalid limits")


@dataclass(frozen=True)
class Certificate:
    spec: str
    source: State
    target: State
    moves: tuple[int, ...]
    atomic_length: int
    peak_total_length: int
    work: int
    states_digest: str


def replay(source: State, moves: Iterable[int], *, spec: str = ORDINARY,
           target: State | None = None, limits: Limits = Limits()) -> Certificate:
    limits.validate()
    validate_state(source, spec)
    if target is not None:
        validate_state(target, spec)
    moves = tuple(moves)
    if len(moves) > limits.max_path_length:
        raise GuardError("path limit")
    total = sum(map(len, source))
    peak = work = total
    if total > limits.max_total_relator_length or work > limits.max_work:
        raise GuardError("initial cost limit")
    state = source
    states = [state]
    for move_id in moves:
        state = apply(state, move_id, spec)
        total = sum(map(len, state))
        peak = max(peak, total)
        work += total
        if total > limits.max_total_relator_length:
            raise GuardError("length limit")
        if work > limits.max_work:
            raise GuardError("work limit")
        states.append(state)
    if target is not None and state != target:
        raise GuardError("exact ordered target mismatch")
    return Certificate(spec, source, state, moves, len(moves), peak, work, digest(states))


def check_certificate(cert: Certificate, limits: Limits = Limits()) -> Certificate:
    certificate_shape(cert)
    reconstructed = replay(cert.source, cert.moves, spec=cert.spec, target=cert.target, limits=limits)
    if reconstructed != cert:
        raise GuardError("mutated cost, endpoint or history receipt")
    return cert


def certificate_shape(cert: Certificate) -> None:
    if type(cert) is not Certificate or type(cert.moves) is not tuple:
        raise GuardError("literal certificate required")
    if any(type(cost) is not int or cost < 0 for cost in
           (cert.atomic_length, cert.peak_total_length, cert.work)):
        raise GuardError("literal integer costs required")
    validate_state(cert.source, cert.spec)
    validate_state(cert.target, cert.spec)


def compose(left: Certificate, right: Certificate, limits: Limits = Limits()) -> Certificate:
    check_certificate(left, limits)
    check_certificate(right, limits)
    if left.spec != right.spec or left.target != right.source:
        raise GuardError("composition boundary mismatch")
    result = replay(left.source, left.moves + right.moves, spec=left.spec,
                    target=right.target, limits=limits)
    assert result.work == left.work + right.work - sum(map(len, left.target))
    return result


def reverse(cert: Certificate, limits: Limits = Limits()) -> Certificate:
    check_certificate(cert, limits)
    moves = tuple(inverse_move(m, cert.spec) for m in reversed(cert.moves))
    return replay(cert.target, moves, spec=cert.spec, target=cert.source, limits=limits)


def lifted_edge(source_lift: Certificate, representative_path: Certificate,
                target_lift: Certificate, limits: Limits = Limits()) -> Certificate:
    """Lift x->rep(x)->rep(y)->y; no quotient equality is inferred."""
    return compose(compose(source_lift, representative_path, limits), reverse(target_lift, limits), limits)


def fox_matrix(state: State):
    """Relator rows, generator columns; integral free group ring, left derivative."""
    return tuple(tuple(fox_derivative(word, g) for g in range(1, len(state) + 1)) for word in state)


def fox_transport(state: State, move_id: int, spec: str = ORDINARY):
    """Predict the whole next Jacobian from product/inverse/conjugation laws."""
    target = apply(state, move_id, spec)
    move = decode(move_id, spec)
    rank = len(state)
    old = fox_matrix(state)
    if move.kind == "stabilize":
        predicted = tuple(row + ({},) for row in old) + (tuple({} for _ in range(rank)) + ({(): 1},),)
    elif move.kind == "destabilize":
        g = state[move.i][0]
        def relabel(coefficient):
            result = {}
            for word, value in coefficient.items():
                if any(abs(a) == g for a in word):
                    raise GuardError("deleted generator survives Fox coefficient")
                shifted = tuple(a - (1 if a > 0 else -1) if abs(a) > g else a for a in word)
                result[shifted] = result.get(shifted, 0) + value
            return {w: v for w, v in result.items() if v}
        predicted = tuple(tuple(relabel(c) for j, c in enumerate(row) if j != g - 1)
                          for i, row in enumerate(old) if i != move.i)
    else:
        i = move.i
        r = state[i]
        changed = []
        for g in range(1, rank + 1):
            dr = old[i][g - 1]
            if move.kind == "invert":
                value = ring_scale(-1, ring_mul({inverse(r): 1}, dr))
            elif move.kind == "multiply":
                s, ds = state[move.j], old[move.j][g - 1]
                if move.sign == -1:
                    ds = ring_scale(-1, ring_mul({inverse(s): 1}, ds))
                value = ring_add(dr, ring_mul({r: 1}, ds))
            else:
                c = (move.letter,)
                dc = fox_derivative(c, g)
                value = ring_add(ring_add(dc, ring_mul({c: 1}, dr)),
                                 ring_scale(-1, ring_mul({target[i]: 1}, dc)))
            changed.append(value)
        predicted = old[:i] + (tuple(changed),) + old[i + 1:]
    return {"predicted": predicted, "actual": fox_matrix(target),
            "exact": predicted == fox_matrix(target), "target": target}


@dataclass(frozen=True)
class SearchResult:
    status: str
    certificate: Certificate | None
    atomic_probes: int
    seen_states: int
    expanded_states: int
    rejected: int
    macro_edges_completed: int
    budget: int
    limits: Limits
    remaining_queue: int
    # Every accepted arc (including duplicates) retains its actual atomic route.
    proof_arcs: tuple[tuple[State, State, tuple[int, ...]], ...]


def search(source: State, target: State = TARGET, *, spec: str = ORDINARY,
           budget: int = 2000, limits: Limits = Limits(30, 40, 1000),
           macros: tuple[Certificate, ...] = (), templates: tuple[tuple[int, ...], ...] = (),
           ordering: str = "breadth") -> SearchResult:
    """Bounded search; every attempted atomic application costs one probe.

    Macro validation is charged to the same quota, not a free preprocessing
    phase. Final result replay is a separately disclosed certification pass.
    Native states are dictionary keys; cyclic/permutation shadows are absent.
    """
    if type(budget) is not int or budget < 0 or ordering not in ("breadth", "length"):
        raise GuardError("search budget/order guard")
    replay(source, (), spec=spec, limits=limits)
    validate_state(target, spec)
    counter = itertools.count()
    queue = [(0, next(counter), source, (), sum(map(len, source)))]
    best = {source: {(0, sum(map(len, source)))}}
    probes = expanded = rejected = macro_done = 0
    arcs = []
    macro_by_source: dict[State, list[Certificate]] = {}
    # Preflight validates schema/boundaries only; content is replayed and charged below.
    for cert in macros:
        certificate_shape(cert)
        if type(cert) is not Certificate or cert.spec != spec:
            raise GuardError("macro receiver mismatch")
        macro_by_source.setdefault(cert.source, []).append(cert)
    while queue:
        _, _, state, path, path_work = heapq.heappop(queue)
        if (len(path), path_work) not in best[state]:
            continue
        if state == target:
            cert = replay(source, path, spec=spec, target=target, limits=limits)
            return SearchResult("found", cert, probes, len(best), expanded, rejected,
                                macro_done, budget, limits, len(queue), tuple(arcs))
        if probes >= budget:
            break
        expanded += 1
        proposals = [(cert.moves, cert, True) for cert in macro_by_source.get(state, ())]
        # A template is only a proposal; exact charged replay creates its witness.
        proposals += [(segment, None, True) for segment in templates]
        proposals += [((move_id,), None, False) for move_id in range(len(move_table(spec)))]
        for segment, declared, is_macro in proposals:
            if len(path) + len(segment) > limits.max_path_length:
                rejected += 1
                continue
            current, new_work = state, path_work
            local_work = local_peak = sum(map(len, state))
            local_states = [state]
            failed = False
            for move_id in segment:
                if probes >= budget:
                    failed = True
                    break
                probes += 1
                try:
                    current = apply(current, move_id, spec)
                except GuardError:
                    rejected += 1
                    failed = True
                    break
                total = sum(map(len, current))
                new_work += total
                local_work += total
                local_peak = max(local_peak, total)
                local_states.append(current)
                if total > limits.max_total_relator_length or new_work > limits.max_work:
                    rejected += 1
                    failed = True
                    break
            if failed:
                if probes >= budget:
                    break
                continue
            if declared is not None:
                actual = Certificate(spec, state, current, segment, len(segment), local_peak,
                                     local_work, digest(local_states))
                if actual != declared:
                    rejected += 1
                    continue
            if is_macro:
                macro_done += 1
            arcs.append((state, current, segment))
            new_path = path + segment
            # Exact native-state deduplication only. Keep all arc witnesses above.
            costs = best.get(current, set())
            new_cost = (len(new_path), new_work)
            if any(length <= new_cost[0] and work <= new_cost[1] for length, work in costs):
                continue
            best[current] = {old for old in costs
                             if not (new_cost[0] <= old[0] and new_cost[1] <= old[1])} | {new_cost}
            priority = len(new_path) if ordering == "breadth" else sum(map(len, current))
            heapq.heappush(queue, (priority, next(counter), current, new_path, new_work))
    return SearchResult("bounded_stop", None, probes, len(best), expanded, rejected,
                        macro_done, budget, limits, len(queue), tuple(arcs))
