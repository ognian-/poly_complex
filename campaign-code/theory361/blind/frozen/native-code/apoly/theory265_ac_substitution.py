"""Witness-backed AC substitutions; no quotient equality is a free move.

The only imported authority is Theory264's exact native receiver. Witnesses
are equalities in the ambient free group, with literal addressed relators.
"""
from __future__ import annotations

from dataclasses import dataclass

if __package__:
    from . import theory264_ac_receiver as ac
else:
    import theory264_ac_receiver as ac


@dataclass(frozen=True)
class Factor:
    row: int
    sign: int
    conjugator: ac.Word = ()


@dataclass(frozen=True)
class Witness:
    word: ac.Word
    factors: tuple[Factor, ...]


def checked_word(word, rank):
    if type(word) is not tuple or ac.free_reduce(word) != word:
        raise ac.GuardError("witness word must be a literal reduced tuple")
    if any(abs(a) > rank for a in word):
        raise ac.GuardError("witness alphabet guard")


def evaluate_witness(state, witness, *, exclude=None, spec=ac.STABLE):
    ac.validate_state(state, spec)
    if type(witness) is not Witness or type(witness.factors) is not tuple:
        raise ac.GuardError("literal normal-closure witness required")
    checked_word(witness.word, len(state))
    result = ()
    for factor in witness.factors:
        if (type(factor) is not Factor or type(factor.row) is not int
                or not 0 <= factor.row < len(state) or factor.row == exclude
                or type(factor.sign) is not int or factor.sign not in (-1, 1)):
            raise ac.GuardError("witness row/sign guard; changed row cannot witness itself")
        checked_word(factor.conjugator, len(state))
        r = state[factor.row]
        signed = r if factor.sign == 1 else ac.inverse(r)
        result = ac.free_reduce(result + factor.conjugator + signed + ac.inverse(factor.conjugator))
    if result != witness.word:
        raise ac.GuardError("false free-group normal-closure witness")
    return result


class Compiler:
    """Every emitted atom is immediately checked and charged, including no-ops."""
    def __init__(self, source, *, spec=ac.STABLE, budget=10000, limits=ac.Limits()):
        if type(budget) is not int or budget < 0:
            raise ac.GuardError("compiler probe budget guard")
        ac.replay(source, (), spec=spec, limits=limits)
        self.source = self.state = source
        self.spec, self.budget, self.limits = spec, budget, limits
        self.moves = []
        self.atomic_probes = 0
        self.work = self.peak = sum(map(len, source))

    def emit(self, move):
        if self.atomic_probes >= self.budget:
            raise ac.GuardError("compiler atomic probe budget exhausted")
        if len(self.moves) >= self.limits.max_path_length:
            raise ac.GuardError("compiler path limit")
        try:
            move_id = ac.move_table(self.spec).index(move)
        except ValueError as exc:
            raise ac.GuardError("move not in receiver") from exc
        # Failed native probes count too; callers can inspect this object.
        self.atomic_probes += 1
        state = ac.apply(self.state, move_id, self.spec)
        self.moves.append(move_id)
        total = sum(map(len, state))
        self.work += total
        self.peak = max(self.peak, total)
        if total > self.limits.max_total_relator_length or self.work > self.limits.max_work:
            raise ac.GuardError("compiler cost limit")
        self.state = state

    def append_factor(self, target, factor):
        if factor.row == target:
            raise ac.GuardError("changed row cannot witness itself")
        original = self.state[factor.row]
        # Conjugation by c=a1...ak is performed from ak back to a1.
        for letter in reversed(factor.conjugator):
            self.emit(ac.Move("conjugate", factor.row, letter=letter))
        self.emit(ac.Move("multiply", target, factor.row, factor.sign))
        for letter in factor.conjugator:
            self.emit(ac.Move("conjugate", factor.row, letter=-letter))
        if self.state[factor.row] != original:
            raise AssertionError("native source row restoration failed")

    def certificate(self, target=None):
        # Independent second replay; its cost is disclosed separately from probes.
        return ac.replay(self.source, self.moves, spec=self.spec, target=target, limits=self.limits)


def multiply_by_witness(source, row, witness, *, spec=ac.STABLE,
                        budget=10000, limits=ac.Limits()):
    if type(row) is not int or not 0 <= row < len(source):
        raise ac.GuardError("target row guard")
    evaluate_witness(source, witness, exclude=row, spec=spec)
    compiler = Compiler(source, spec=spec, budget=budget, limits=limits)
    for factor in witness.factors:
        compiler.append_factor(row, factor)
    target = source[:row] + (ac.free_reduce(source[row] + witness.word),) + source[row + 1:]
    result = compiler.certificate(target)
    assert result.atomic_length == sum(2 * len(f.conjugator) + 1 for f in witness.factors)
    return result


def introduce_null_word(source, witness, *, spec=ac.STABLE,
                         budget=10000, limits=ac.Limits()):
    """(r_1,...,r_n) -> (r_1,...,r_n,z w^-1), given w in N(r).

    This is NOT unrestricted generator introduction: the supplied identity
    is checked in F_n before any stabilization. The rank-eight cap remains.
    """
    if spec != ac.STABLE:
        raise ac.GuardError("null-word introduction requires stable receiver")
    evaluate_witness(source, witness)
    if len(source) == 8:
        raise ac.GuardError("max_rank_exceeded")
    compiler = Compiler(source, spec=spec, budget=budget, limits=limits)
    compiler.emit(ac.Move("stabilize"))
    for factor in reversed(witness.factors):
        compiler.append_factor(len(source), Factor(factor.row, -factor.sign, factor.conjugator))
    target = source + (ac.free_reduce((len(source) + 1,) + ac.inverse(witness.word)),)
    return compiler.certificate(target)


def substitute_occurrence(source, row, helper_row, word, offset, *, sign=1,
                          budget=10000, limits=ac.Limits()):
    """Replace a literal w^sign occurrence by z^sign, using helper z w^-1.

    The helper must be the last row and z the last generator. That explicit
    address prevents silent column/row renumbering or arbitrary Tietze use.
    """
    ac.validate_state(source, ac.STABLE)
    rank = len(source)
    if (type(row) is not int or not 0 <= row < rank or type(helper_row) is not int
            or helper_row != rank - 1 or row == helper_row
            or type(sign) is not int or sign not in (-1, 1)
            or type(offset) is not int or offset < 0):
        raise ac.GuardError("substitution address/sign guard")
    checked_word(word, rank - 1)
    if not word or source[helper_row] != (rank,) + ac.inverse(word):
        raise ac.GuardError("exact addressed defining row required")
    occurrence = word if sign == 1 else ac.inverse(word)
    old = source[row]
    if old[offset:offset + len(occurrence)] != occurrence:
        raise ac.GuardError("literal occurrence not present")
    prefix, suffix = old[:offset], old[offset + len(occurrence):]
    conjugator = ac.inverse(suffix)
    if sign == 1:
        conjugator = ac.free_reduce(conjugator + ac.inverse(word))
    factor = Factor(helper_row, sign, conjugator)
    correction = ac.free_reduce(ac.inverse(old) + prefix + (sign * rank,) + suffix)
    result = multiply_by_witness(source, row, Witness(correction, (factor,)),
                                 budget=budget, limits=limits)
    expected = source[:row] + (ac.free_reduce(prefix + (sign * rank,) + suffix),) + source[row + 1:]
    if result.target != expected:
        raise AssertionError("substitution endpoint mismatch")
    return result


def eliminate_singleton(compiler, row):
    """Clear ALL other occurrences by native moves, then legal deletion.

    Negative singleton inversion, relator address, and generator relabeling
    are explicit. No deletion is performed while an occurrence remains.
    """
    state = compiler.state
    if compiler.spec != ac.STABLE or type(row) is not int or not 0 <= row < len(state):
        raise ac.GuardError("stable singleton row guard")
    if len(state[row]) != 1:
        raise ac.GuardError("singleton required")
    if state[row][0] < 0:
        compiler.emit(ac.Move("invert", row))
    generator = compiler.state[row][0]
    for other in range(len(state)):
        if other == row:
            continue
        while any(abs(a) == generator for a in compiler.state[other]):
            current = compiler.state[other]
            index = next(i for i, a in enumerate(current) if abs(a) == generator)
            letter, suffix = current[index], current[index + 1:]
            factor = Factor(row, -1 if letter > 0 else 1, ac.inverse(suffix))
            compiler.append_factor(other, factor)
    compiler.emit(ac.Move("destabilize", row))


def singleton_collapse(source, *, budget=10000, limits=ac.Limits()):
    compiler = Compiler(source, budget=budget, limits=limits)
    while compiler.state:
        row = next((i for i, word in enumerate(compiler.state) if len(word) == 1), None)
        if row is None:
            raise ac.GuardError("bounded class rejected: no singleton elimination frontier")
        eliminate_singleton(compiler, row)
    return compiler.certificate(())
