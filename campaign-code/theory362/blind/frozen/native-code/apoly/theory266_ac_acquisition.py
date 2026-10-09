"""Acquire exact unchanged-row witnesses from bare rank-two presentations.

No path, geometry, quotient oracle, or supplied normal-closure expression is
accepted as input. A literal unique-occurrence scan is the bounded producer.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field

if __package__:
    from . import theory264_ac_receiver as ac
    from . import theory265_ac_substitution as sub
else:
    import theory264_ac_receiver as ac
    import theory265_ac_substitution as sub


@dataclass(frozen=True)
class AcquisitionLimits:
    max_row_generator_scans: int = 4
    max_occurrence_rewrites: int = 40
    max_intermediate_word_length: int = 160

    def validate(self):
        if any(type(value) is not int or value < 0 for value in asdict(self).values()):
            raise ac.GuardError("acquisition budgets must be nonnegative literal integers")


@dataclass
class Meter:
    row_generator_scans: int = 0
    scan_letter_visits: int = 0
    occurrence_scans: int = 0
    occurrence_scan_letter_visits: int = 0
    exponent_letter_visits: int = 0
    free_reductions: int = 0
    free_reduction_input_letters: int = 0
    factor_equality_checks: int = 0
    aggregate_equality_checks: int = 0
    occurrence_rewrites: int = 0
    peak_projected_word_length: int = 0

    def reduce(self, word):
        self.free_reductions += 1
        self.free_reduction_input_letters += len(word)
        return ac.free_reduce(word)


@dataclass
class Acquisition:
    status: str
    source: ac.State
    reason: str
    costs: Meter
    determinant: int
    helper_row: int | None = None
    target_row: int | None = None
    generator: int | None = None
    helper_sign: int | None = None
    defining_word: ac.Word | None = None
    projected_word: ac.Word | None = None
    witness: sub.Witness | None = None
    steps: list = field(default_factory=list)


def acquire(source, limits=AcquisitionLimits()):
    """Deterministic row-major, generator-major acquisition; no native probes.

    The only success theorem is rank two + determinant ±1 + one generator
    occurring exactly once in one relator. Caps can still cause a bounded stop.
    Failed attempts and successfully checked partial factors stay in steps.
    """
    if type(limits) is not AcquisitionLimits:
        raise ac.GuardError("literal acquisition limits required")
    limits.validate()
    ac.validate_state(source, ac.ORDINARY)
    meter = Meter()
    matrix = []
    for word in source:
        row = []
        for generator in (1, 2):
            meter.exponent_letter_visits += len(word)
            row.append(sum(1 if a > 0 else -1 for a in word if abs(a) == generator))
        matrix.append(row)
    det = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]
    result = Acquisition("bounded_stop", source, "unique-occurrence scan exhausted", meter, det)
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


def compile_acquisition(acquired, *, budget=4096, limits=ac.Limits(300, 180, 20000)):
    if type(acquired) is not Acquisition or acquired.status != "acquired" or acquired.witness is None:
        raise ac.GuardError("successful acquisition packet required")
    # This independently checks acquired data before compiling any native atom.
    sub.evaluate_witness(acquired.source, acquired.witness, exclude=acquired.target_row)
    if (type(acquired.target_row) is not int or not 0 <= acquired.target_row < 2
            or acquired.projected_word != ac.free_reduce(acquired.source[acquired.target_row] + acquired.witness.word)):
        raise ac.GuardError("acquisition endpoint guard")
    compiler = sub.Compiler(acquired.source, budget=budget, limits=limits)
    for factor in acquired.witness.factors:
        compiler.append_factor(acquired.target_row, factor)
    acquisition_atoms = len(compiler.moves)
    acquired_endpoint = compiler.state
    while compiler.state:
        row = next((i for i, word in enumerate(compiler.state) if len(word) == 1), None)
        if row is None:
            raise ac.GuardError("acquired endpoint has no singleton frontier")
        sub.eliminate_singleton(compiler, row)
    return compiler.certificate(()), {
        "atomic_probes": compiler.atomic_probes,
        "acquisition_factor_atoms": acquisition_atoms,
        "collapse_atoms": len(compiler.moves) - acquisition_atoms,
        "acquired_endpoint": acquired_endpoint,
        "independent_witness_validation_passes": 1,
        "final_replay_atoms_outside_probe_budget": len(compiler.moves),
    }
