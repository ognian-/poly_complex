"""Charged native baselines and bounded prefix-exposure producer.

No coordinate quotient, cyclic reduction, row permutation, or Tietze move.
"""
from __future__ import annotations

from dataclasses import asdict
import heapq
import itertools

import theory264_ac_receiver as ac
import theory265_ac_substitution as sub
import theory266_ac_acquisition as aq
from theory267_ac_masks import legal_mask


class Exhausted(ac.GuardError):
    pass


class Ledger:
    def __init__(self, native_cap, named_cap):
        if any(type(x) is not int or x < 0 for x in (native_cap, named_cap)):
            raise ac.GuardError("literal nonnegative quota required")
        self.native_cap, self.named_cap = native_cap, named_cap
        self.native = self.named = 0
        self.components = {}

    def pay(self, kind, count=1, native=False):
        if self.named + count > self.named_cap or (native and self.native + count > self.native_cap):
            raise Exhausted("native or named-operation quota exhausted before next operation")
        self.named += count
        self.components[kind] = self.components.get(kind, 0) + count
        if native:
            self.native += count

    def receipt(self):
        return {"native_probes": self.native, "named_charge": self.named,
                "native_cap": self.native_cap, "named_cap": self.named_cap,
                "components": dict(self.components)}


class ChargedMeter(aq.Meter):
    """Acquisition increments are charged BEFORE the named work occurs.

    Gauges are not work counts. The pinned acquire code below otherwise
    preserves Theory266's witness calculations and complete partials.
    """
    def __init__(self, ledger):
        object.__setattr__(self, "_ledger", ledger)
        object.__setattr__(self, "_partial", None)
        super().__init__()

    def __setattr__(self, name, value):
        old = getattr(self, name, 0)
        if name in aq.Meter.__dataclass_fields__ and name != "peak_projected_word_length" and value > old:
            try:
                self._ledger.pay("acquisition_" + name, value - old)
            except Exhausted as error:
                # The rejected increment has not happened. Preserve exactly the
                # packet already constructed, including previously checked steps.
                partial = self._partial
                if partial is not None:
                    partial.status, partial.reason = "bounded_stop", str(error)
                error.acquisition = None if partial is None else asdict(partial)
                raise
        object.__setattr__(self, name, value)


class ChargedCompiler(sub.Compiler):
    def __init__(self, source, ledger, limits, prefix):
        super().__init__(source, budget=ledger.native_cap, limits=limits)
        self.ledger = ledger
        self.prefix_length, self.prefix_work = prefix
        self.failed_attempt = None

    def emit(self, move):
        if self.prefix_length + len(self.moves) >= self.limits.max_path_length:
            raise ac.GuardError("combined prefix/compiler path limit")
        self.ledger.pay("compiler_native", native=True)
        # The historical compiler mutates its move/cost lists before checking
        # caps. This wrapper keeps an accepted prefix separate from an attempted
        # paid atom; it performs only one native application, with no free replay.
        try:
            move_id = ac.move_table(self.spec).index(move)
        except ValueError as error:
            raise ac.GuardError("move not in receiver") from error
        self.atomic_probes += 1
        state = ac.apply(self.state, move_id, self.spec)
        total = sum(map(len, state))
        work, peak = self.work + total, max(self.peak, total)
        combined_work = self.prefix_work + work - sum(map(len, self.source))
        reason = ("compiler cost limit" if total > self.limits.max_total_relator_length
                  or work > self.limits.max_work else
                  "combined prefix/compiler work limit" if combined_work > self.limits.max_work else None)
        if reason is not None:
            self.failed_attempt = {"move": move_id, "source": self.state, "state": state,
                                   "work": work, "peak": peak, "combined_work": combined_work,
                                   "reason": reason, "accepted": False,
                                   "scope": "paid native endpoint; excluded from accepted capped prefix"}
            raise ac.GuardError(reason)
        self.moves.append(move_id)
        self.state, self.work, self.peak = state, work, peak


def witness_cost(packet, ledger):
    # Exact free-word input lengths for sub.evaluate_witness's accumulator
    # reductions, plus literal alphabet/reduction checks, are charged.
    w = packet.witness
    costs = 2 * sum(map(len, packet.source)) + 2 * len(w.word) + 1
    accumulator = ()
    for f in w.factors:
        signed = packet.source[f.row] if f.sign == 1 else ac.inverse(packet.source[f.row])
        raw = accumulator + f.conjugator + signed + ac.inverse(f.conjugator)
        costs += 1 + 2 * len(f.conjugator) + len(raw)
        # Estimating the second check's accumulator size is itself real word
        # processing: it is not free measurement work.
        ledger.pay("compiler_meter_reduction_letters", len(raw))
        accumulator = ac.free_reduce(raw)
    return costs


def compile_charged(packet, ledger, limits, prefix):
    ledger.pay("compiler_witness_precheck", witness_cost(packet, ledger))
    sub.evaluate_witness(packet.source, packet.witness, exclude=packet.target_row)
    compiler = ChargedCompiler(packet.source, ledger, limits, prefix)
    try:
        for factor in packet.witness.factors:
            compiler.append_factor(packet.target_row, factor)
        while compiler.state:
            row = next((i for i, w in enumerate(compiler.state) if len(w) == 1), None)
            if row is None:
                raise ac.GuardError("singleton frontier absent")
            sub.eliminate_singleton(compiler, row)
        return {"status": "found", "moves": tuple(compiler.moves), "state": compiler.state}
    except ac.GuardError as error:
        return {"status": "bounded_stop", "reason": str(error),
                "moves": tuple(compiler.moves), "state": compiler.state,
                "work": compiler.work, "peak": compiler.peak,
                "atomic_probes": compiler.atomic_probes,
                "failed_attempt": compiler.failed_attempt,
                "partial_scope": "moves/state/work/peak describe accepted compiler prefix only; not a complete certificate"}


def run(source, *, arm, budget=4096, named_budget=16384,
        limits=ac.Limits(300, 180, 20000), acquisition_limits=aq.AcquisitionLimits(),
        prefix_depth=3, prefix_states=64):
    if arm not in ("raw", "masked", "exposing"):
        raise ac.GuardError("unknown arm")
    ac.replay(source, (), spec=ac.STABLE, limits=limits)
    ledger = Ledger(budget, named_budget)
    serial = itertools.count()
    initial_work = sum(map(len, source))
    queue = [(initial_work, next(serial), source, (), initial_work)]
    best = {source: {(0, initial_work)}}
    arcs, attempts, trace = [], [], []
    expanded = rejected = exposure_visited = 0
    found = None
    reason = "queue exhausted in frozen finite slice"
    try:
        while queue:
            _, _, state, path, work = heapq.heappop(queue)
            if (len(path), work) not in best[state]:
                continue
            if state == ():
                found = path
                break
            if arm == "exposing":
                if exposure_visited >= prefix_states:
                    reason = "prefix-state cap"
                    break
                exposure_visited += 1
                before = ledger.receipt()
                try:
                    packet = acquire_charged(state, ledger, acquisition_limits)
                except Exhausted as error:
                    attempts.append({"source": state, "prefix": path, "status": "quota_interrupted_acquisition",
                                     "before": before, "after": ledger.receipt(), "reason": str(error),
                                     "acquisition": getattr(error, "acquisition", None),
                                     "partial_scope": "checked steps retained; no acquired aggregate witness or native certificate inferred"})
                    raise
                item = {"source": state, "prefix": path, "acquisition": asdict(packet)}
                attempts.append(item)
                if packet.status == "acquired":
                    compiled = compile_charged(packet, ledger, limits, (len(path), work))
                    item["compile"] = compiled
                    if compiled["status"] == "found":
                        found = path + compiled["moves"]
                        break
                if len(path) >= prefix_depth:
                    continue
            expanded += 1
            if arm == "raw":
                moves = range(257)
            else:
                # Reserve exact preprocessing cost before executing its loops.
                spec = ac.ORDINARY if arm == "exposing" else ac.STABLE
                prepaid = 3 * sum(map(len, state)) + len(ac.move_table(spec))
                ledger.pay("mask_preprocessing", prepaid)
                mask, cost = legal_mask(state, spec)
                assert prepaid == cost.charge
                moves = [i for i, allowed in enumerate(mask) if allowed]
                trace.append({"state": state, "cost": asdict(cost), "legal_ids": moves})
            if len(path) >= limits.max_path_length:
                continue
            for move in moves:
                ledger.pay("prefix_native" if arm == "exposing" else "search_native", native=True)
                try:
                    nxt = ac.apply(state, move, ac.STABLE)
                except ac.GuardError:
                    rejected += 1
                    continue
                total = sum(map(len, nxt))
                new_work = work + total
                if total > limits.max_total_relator_length or new_work > limits.max_work:
                    rejected += 1
                    continue
                new_path = path + (move,)
                arcs.append((state, nxt, (move,)))
                costs = best.get(nxt, set())
                candidate = (len(new_path), new_work)
                if any(a <= candidate[0] and b <= candidate[1] for a, b in costs):
                    continue
                best[nxt] = {c for c in costs if not (candidate[0] <= c[0] and candidate[1] <= c[1])} | {candidate}
                heapq.heappush(queue, (total, next(serial), nxt, new_path, new_work))
    except Exhausted as error:
        reason = str(error)
    cert = ac.replay(source, found, spec=ac.STABLE, target=(), limits=limits) if found is not None else None
    return {"arm": arm, "status": "found" if cert else "bounded_stop", "reason": None if cert else reason,
            "certificate": asdict(cert) if cert else None, "ledger": ledger.receipt(),
            "expanded": expanded, "exposure_visited": exposure_visited, "seen_states": len(best), "rejected": rejected,
            "remaining_queue": len(queue), "proof_arcs": arcs,
            "acquisition_attempts": attempts, "mask_trace": trace,
            "final_replay_atoms_outside_quotas": len(found) if found is not None else 0,
            "reopening": [] if cert else ["changed prefix grammar/depth", "native/named quota", "path/length/work caps", "proposal order"]}


def acquire_charged(source, ledger, limits=aq.AcquisitionLimits()):
    """Deterministic row-major, generator-major acquisition; no native probes.

    The only success theorem is rank two + determinant ±1 + one generator
    occurring exactly once in one relator. Caps can still cause a bounded stop.
    Failed attempts and successfully checked partial factors stay in steps.
    """
    if type(limits) is not aq.AcquisitionLimits:
        raise ac.GuardError("literal acquisition limits required")
    limits.validate()
    ac.validate_state(source, ac.ORDINARY)
    meter = ChargedMeter(ledger)
    matrix = []
    for word in source:
        row = []
        for generator in (1, 2):
            meter.exponent_letter_visits += len(word)
            row.append(sum(1 if a > 0 else -1 for a in word if abs(a) == generator))
        matrix.append(row)
    det = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    result = aq.Acquisition("bounded_stop", source, "unique-occurrence scan exhausted", meter, det)
    meter._partial = result
    if abs(det) != 1:
        result.status, result.reason = "guard_rejected", "non-unimodular abelianization"
        return result
    choice = None
    for row, word in enumerate(source):
        for generator in (1, 2):
            if meter.row_generator_scans == limits.max_row_generator_scans:
                result.reason = "row-generator scan budget exhausted"
                return result
            meter.row_generator_scans += 1
            meter.scan_letter_visits += len(word)
            indices = [i for i, a in enumerate(word) if abs(a) == generator]
            if len(indices) == 1:
                choice = (row, generator, indices[0])
                break
        if choice is not None:
            break
    if choice is None:
        return result
    row, generator, offset = choice
    target = 1 - row
    helper = source[row]
    u, epsilon, v = helper[:offset], 1 if helper[offset] > 0 else -1, helper[offset + 1:]
    defining = meter.reduce(ac.inverse(u) + ac.inverse(v) if epsilon == 1 else v + u)
    result.helper_row, result.target_row, result.generator = row, target, generator
    result.helper_sign, result.defining_word = epsilon, defining
    current = source[target]
    result.projected_word = current
    meter.peak_projected_word_length = len(current)
    if max(len(current), len(defining)) > limits.max_intermediate_word_length:
        result.reason, result.projected_word = "initial/defining word-length budget exhausted", current
        return result
    factors = []
    while True:
        meter.occurrence_scans += 1
        meter.occurrence_scan_letter_visits += len(current)
        indices = [i for i, a in enumerate(current) if abs(a) == generator]
        if not indices:
            break
        if meter.occurrence_rewrites == limits.max_occurrence_rewrites:
            result.reason, result.projected_word = "occurrence rewrite budget exhausted", current
            return result
        offset = indices[0]
        prefix, delta, suffix = current[:offset], 1 if current[offset] > 0 else -1, current[offset + 1:]
        replacement = defining if delta == 1 else ac.inverse(defining)
        projected = meter.reduce(prefix + replacement + suffix)
        if len(projected) > limits.max_intermediate_word_length:
            result.reason, result.projected_word = "projected word-length budget exhausted", current
            result.steps.append({"status": "length_rejected", "before": current,
                                 "proposed": projected, "offset": offset})
            return result
        if delta == epsilon:
            conjugator, sign = meter.reduce(ac.inverse(suffix) + v), -1
        else:
            conjugator, sign = meter.reduce(ac.inverse(suffix) + ac.inverse(u)), 1
        factor = sub.Factor(row, sign, conjugator)
        signed = helper if sign == 1 else ac.inverse(helper)
        correction = meter.reduce(ac.inverse(current) + projected)
        expanded = meter.reduce(conjugator + signed + ac.inverse(conjugator))
        meter.factor_equality_checks += 1
        if correction != expanded:
            raise AssertionError("acquired occurrence factor is not a free-group equality")
        factors.append(factor)
        result.steps.append({"status": "checked", "before": current, "after": projected,
                             "offset": offset, "occurrence_sign": delta,
                             "factor": asdict(factor), "correction": correction})
        result.projected_word = projected
        meter.occurrence_rewrites += 1
        meter.peak_projected_word_length = max(meter.peak_projected_word_length, len(projected))
        current = projected
    # Products telescope because the source row is unchanged throughout.
    correction = meter.reduce(ac.inverse(source[target]) + current)
    expanded = ()
    for factor in factors:
        signed = helper if factor.sign == 1 else ac.inverse(helper)
        expanded = meter.reduce(expanded + factor.conjugator + signed + ac.inverse(factor.conjugator))
    meter.aggregate_equality_checks += 1
    if correction != expanded:
        raise AssertionError("acquired aggregate witness is false")
    if len(current) != 1 or abs(current[0]) == generator:
        raise AssertionError("unimodular unique-occurrence projection did not become a singleton")
    result.status, result.reason = "acquired", "exact unchanged-row normal-closure witness acquired"
    result.projected_word = current
    result.witness = sub.Witness(correction, tuple(factors))
    return result
