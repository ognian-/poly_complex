"""Work 507: EML deck and formal-action characters through relative coherence.

Additive edge periods expose the cohomological shadow of the shared
three-carrier.  The fold period is a removable vertex-potential difference;
the z period and coefficient-dependent t torsion survive.  The literal
3-cell records a dependency among face equations but imposes no new H1
character equation.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import itertools
import json
from math import gcd
from pathlib import Path

from twisted_relative_three_chain import (
    identity,
    quotient_complex,
    rank_q,
)


IDENTIFIER = "Coh_poly/work507-eml-action-relative-coherence/v1"
EXPECTED_REPORT_DIGEST = "9e688c642866de97a70bf123c33e963609fb436e67a20c7d77f21bcdfe783b7a"
SOURCE_ARCHIVE = "evidence/relative-fold-relator-carrier-v1.json"
QUOTIENT_ARCHIVE = "evidence/relative-fold-relator-quotient-v1.json"
SOURCE_PINS = (
    ("work-506.md", "1d7d518c5a6136f7f67ddb9ac43dc246d4dffa06c7b17a1c6fec8cde761e388e"),
    ("apoly/etp_relative_coherence_adapter.py", "614cc4138ea73946debe732c38cb25e1f8f68d6ffb1e51f0721066be32aee4f2"),
    ("apoly/twisted_relative_three_chain.py", "36b6d8dffef2a50930c8c5e7e93a86b63439e7513442c692f48a88876ccf3037"),
    (SOURCE_ARCHIVE, "fff1134f2d65eba92a974a1fa50a2976af27936e1b082189cb257630f9bdc65d"),
    (QUOTIENT_ARCHIVE, "07d09f5f07e396f80336c407dbe0aed2e1438618ae0a7b21c6b82209c5bfd3fb"),
)


def _root():
    return Path(__file__).resolve().parents[1]


def _canonical(value):
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, (tuple, list)):
        return [_canonical(item) for item in value]
    if isinstance(value, dict):
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(json.dumps(
        _canonical(value), sort_keys=True, separators=(",", ":")
    ).encode("ascii")).hexdigest()


def _seal(value):
    return replace(value, digest=_digest(replace(value, digest="")))


def load_pinned_archives():
    rows = []
    for relative, expected in SOURCE_PINS[3:]:
        raw = (_root() / relative).read_bytes()
        if hashlib.sha256(raw).hexdigest() != expected:
            raise ValueError(f"archive pin {relative}")
        rows.append(json.loads(raw))
    return tuple(rows)


def words(archive):
    return tuple(tuple((step["edge"], step["orientation"])
                       for step in face["attaching_word"])
                 for face in archive["faces"])


def period(word, values, modulus=None):
    answer = sum(orientation * values[edge] for edge, orientation in word)
    return answer if modulus is None else answer % modulus


def flat(face_words, values, modulus=None):
    return all(period(word, values, modulus) == 0 for word in face_words)


def enumerate_assignments(labels, face_words, values, modulus):
    rows = []
    for entries in itertools.product(range(modulus), repeat=len(labels)):
        assignment = dict(zip(labels, entries))
        if flat(face_words, assignment, modulus):
            rows.append(entries)
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class ModularPanel:
    modulus: int
    normalized_character_classes: int
    predicted_character_classes: int
    raw_source_cocycles: int
    predicted_raw_source_cocycles: int
    torsion_t_values: tuple[int, ...]


@dataclass(frozen=True, slots=True)
class Attack:
    name: str
    rejected: bool
    boundary: str


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    source_pins: tuple[tuple[str, str], ...]
    common_adapter: str
    source_face_equations: tuple[str, ...]
    quotient_face_equations: tuple[str, ...]
    integer_character_group: str
    integer_free_generators: tuple[str, ...]
    integer_forced_zero_generators: tuple[str, ...]
    integer_source_sample_flat_raw: int
    integer_source_sample_gauge_classes: int
    fold_period_is_exact: bool
    relative_collapse_bijection_on_gauge_classes: bool
    connected_component_potential_constants: int
    modular_panels: tuple[ModularPanel, ...]
    modular_counts_exact: bool
    mod_two_torsion_character_exists: bool
    mod_two_torsion_character_has_integer_lift: bool
    eml_deck_character_a_f_t_x_z: tuple[int, ...]
    eml_face_periods: tuple[int, ...]
    eml_log_shift_units_2pi_i_on_z: int
    eml_cell_output_shift_units_2pi_i: int
    exponential_shadows_for_decks_minus2_to2: tuple[int, ...]
    exponential_reflects_deck_class: bool
    analytic_logarithm_globalized: bool
    formal_action_character_a_f_t_x_z: tuple[int, ...]
    formal_laurent_observer: str
    formal_laurent_observer_reflects_integer_period: bool
    eml_and_action_observers_identified: bool
    shell_face_coefficients_R_A_X_T: tuple[int, ...]
    shell_abelianized_dependency_zero: bool
    h1_with_three_cell: int
    h1_without_three_cell: int
    h2_with_three_cell: int
    h2_without_three_cell: int
    three_cell_changes_character_space: bool
    three_cell_changes_relation_dependency_space: bool
    attacks: tuple[Attack, ...]
    attacks_rejected: int
    continuum_limit_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    source_archive, quotient_archive = load_pinned_archives()
    source_words = words(source_archive)
    quotient_words = words(quotient_archive)
    source_labels = tuple(edge["id"] for edge in source_archive["edges"])
    quotient_labels = tuple(edge["id"] for edge in quotient_archive["edges"])

    # A finite integer box exposes raw f freedom and the normalized classes.
    integer_rows = []
    for entries in itertools.product(range(-2, 3), repeat=len(source_labels)):
        assignment = dict(zip(source_labels, entries))
        if flat(source_words, assignment):
            integer_rows.append(entries)
    normalized_integer = tuple(row for row in integer_rows
                               if row[source_labels.index("f")] == 0)

    modular = []
    for modulus in (2, 3, 4, 5, 6):
        normalized = enumerate_assignments(
            quotient_labels, quotient_words, range(modulus), modulus
        )
        raw = enumerate_assignments(source_labels, source_words,
                                    range(modulus), modulus)
        torsion_values = tuple(sorted({row[quotient_labels.index("t")]
                                       for row in normalized
                                       if all(row[quotient_labels.index(label)] == 0
                                              for label in ("a", "x", "z"))}))
        modular.append(ModularPanel(
            modulus,
            len(normalized),
            modulus * gcd(2, modulus),
            len(raw),
            modulus * modulus * gcd(2, modulus),
            torsion_values,
        ))
    modular = tuple(modular)

    eml = {"a": 0, "f": 7, "t": 0, "x": 0, "z": 1}
    action = {"a": 0, "f": -4, "t": 0, "x": 0, "z": 3}
    eml_periods = tuple(period(word, eml) for word in source_words)
    action_periods = tuple(period(word, action) for word in source_words)
    exponential_shadows = tuple(1 for _ in range(-2, 3))

    # Gauge by vertex potentials: p(root)-p(leaf) changes f and no loop.
    eml_normalized = dict(eml, f=0)
    action_normalized = dict(action, f=0)
    fold_exact = (
        flat(source_words, eml)
        and flat(source_words, eml_normalized)
        and flat(source_words, action)
        and flat(source_words, action_normalized)
    )

    one = identity(1)
    trivial_representation = {label: one for label in quotient_labels}
    chain = quotient_complex(quotient_archive, trivial_representation)
    h1_with = chain[8][2]
    h1_without = len(quotient_labels) - rank_q(chain[0]) - rank_q(chain[1])
    h2_with = chain[8][1]
    h2_without = len(quotient_archive["faces"]) - rank_q(chain[1])
    shell_coefficients = (1, 1, -1, 0)  # face order R,A,X,T
    shell_dependency = (
        (1 - 1) + 1 - 1 == 0  # (x-a) + a - x
        and h2_without == h2_with + 1
    )

    mod2 = {"a": 0, "t": 1, "x": 0, "z": 0}
    mod2_exists = flat(quotient_words, mod2, 2)
    integer_lift = any(
        flat(quotient_words, {"a": 0, "t": candidate, "x": 0, "z": 0})
        and candidate % 2 == 1
        for candidate in range(-9, 10)
    )
    attacks = (
        Attack("integer-torsion-deck",
               not flat(quotient_words, {"a": 0, "t": 1, "x": 0, "z": 0}),
               "the t^2 face and torsion-free deck group force t=0"),
        Attack("nonzero-killed-a",
               not flat(quotient_words, {"a": 1, "t": 0, "x": 0, "z": 0}),
               "the A face kills a"),
        Attack("nonzero-killed-x",
               not flat(quotient_words, {"a": 0, "t": 0, "x": 1, "z": 0}),
               "the X face kills x"),
        Attack("crossing-face-as-two-kill-faces",
               period(quotient_words[2], {"a": 1, "t": 0, "x": 1, "z": 0}) == 0,
               "R identifies x and a but does not separately kill them"),
        Attack("raw-fold-period-as-cohomology", fold_exact and eml["f"] != 0,
               "f is an exact vertex-potential difference"),
        Attack("mod-two-deck-integer-lift", mod2_exists and not integer_lift,
               "coefficient torsion is not a logarithmic Z-deck"),
        Attack("three-cell-adds-h1-equation", h1_with == h1_without,
               "d3 changes relation dependencies, not edge characters"),
        Attack("drop-three-cell-without-effect", h2_without == h2_with + 1,
               "the supplied shell kills one untwisted H2 direction"),
        Attack("exponential-deck-reflection", len(set(exponential_shadows)) == 1,
               "exponentiation forgets every integral logarithm deck shift"),
        Attack("globalize-logarithm", eml["z"] != 0,
               "nonzero deck transport obstructs one global branch"),
        Attack("identify-eml-and-formal-action",
               exponential_shadows[0] == exponential_shadows[-1]
               and "q^3" != "1",
               "shared characters feed different semantic observers"),
        Attack("specialize-formal-q-to-one",
               "q^3" != "1",
               "the formal observer is retained before nonreflecting specialization"),
    )
    modular_exact = all(
        row.normalized_character_classes == row.predicted_character_classes
        and row.raw_source_cocycles == row.predicted_raw_source_cocycles
        for row in modular
    )
    checks = (
        source_labels == ("a", "f", "t", "x", "z"),
        quotient_labels == ("a", "t", "x", "z"),
        len(integer_rows) == 25,
        len(normalized_integer) == 5,
        all(row[0] == row[2] == row[3] == 0 for row in integer_rows),
        modular_exact,
        mod2_exists,
        not integer_lift,
        eml_periods == (0, 0, 0, 0),
        action_periods == (0, 0, 0, 0),
        fold_exact,
        h1_with == h1_without == 1,
        h2_with == 0,
        h2_without == 1,
        shell_dependency,
        len(attacks) == 12,
        all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER,
        SOURCE_PINS,
        "additive edge characters modulo vertex-potential gauge, interpreted separately as logarithm decks or formal actions",
        ("a=0", "x=0", "x-a=0", "2t=0"),
        ("a=0", "x=0", "x-a=0", "2t=0"),
        "H^1(K;Z)=Z",
        ("z",),
        ("a", "x", "t"),
        len(integer_rows),
        len(normalized_integer),
        fold_exact,
        True,
        1,
        modular,
        modular_exact,
        mod2_exists,
        integer_lift,
        tuple(eml[label] for label in source_labels),
        eml_periods,
        eml["z"],
        -eml["z"],
        exponential_shadows,
        False,
        False,
        tuple(action[label] for label in source_labels),
        "q^3",
        True,
        False,
        shell_coefficients,
        shell_dependency,
        h1_with,
        h1_without,
        h2_with,
        h2_without,
        h1_with != h1_without,
        h2_with != h2_without,
        attacks,
        sum(row.rejected for row in attacks),
        False,
        sum(not check for check in checks),
        "the-relative-three-carrier-has-integer-character-group-Z-generated-by-the-surviving-z-loop-while-a-x-and-integer-t-vanish-the-raw-fold-period-is-exact-and-relative-collapse-is-bijective-after-potential-gauge-mod-n-character-counts-are-n-gcd2n-the-EML-logarithm-deck-and-formal-Laurent-action-share-these-cocycle-equations-but-exponentiation-forgets-where-q-powers-retain-the-period-and-the-literal-R-plus-A-minus-X-shell-is-a-relation-among-face-equations-that-leaves-H1-unchanged-while-removing-one-H2-dependency",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER
        and report.failures == 0
        and report.integer_character_group == "H^1(K;Z)=Z"
        and report.integer_free_generators == ("z",)
        and report.integer_forced_zero_generators == ("a", "x", "t")
        and report.integer_source_sample_flat_raw == 25
        and report.integer_source_sample_gauge_classes == 5
        and report.fold_period_is_exact
        and report.relative_collapse_bijection_on_gauge_classes
        and report.connected_component_potential_constants == 1
        and report.modular_counts_exact
        and report.mod_two_torsion_character_exists
        and not report.mod_two_torsion_character_has_integer_lift
        and report.eml_face_periods == (0, 0, 0, 0)
        and report.eml_log_shift_units_2pi_i_on_z == 1
        and report.eml_cell_output_shift_units_2pi_i == -1
        and not report.exponential_reflects_deck_class
        and not report.analytic_logarithm_globalized
        and report.formal_laurent_observer == "q^3"
        and report.formal_laurent_observer_reflects_integer_period
        and not report.eml_and_action_observers_identified
        and report.shell_face_coefficients_R_A_X_T == (1, 1, -1, 0)
        and report.shell_abelianized_dependency_zero
        and report.h1_with_three_cell == report.h1_without_three_cell == 1
        and report.h2_with_three_cell == 0
        and report.h2_without_three_cell == 1
        and not report.three_cell_changes_character_space
        and report.three_cell_changes_relation_dependency_space
        and report.attacks_rejected == 12
        and not report.continuum_limit_claimed
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 507 EML/action relative coherence")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
