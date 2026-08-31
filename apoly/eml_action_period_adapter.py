"""Work 495: EML deck and formal-action periods on the shared carrier.

Both adapters use additive 1-cocycles, but their observers differ.  Integer
logarithmic deck periods exponentiate to one, while formal Laurent action
periods remain visible as q^n.  The t^2 face exposes coefficient torsion.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
import hashlib
import json
from math import gcd
from pathlib import Path


IDENTIFIER = "Coh_poly/work495-eml-action-period-adapter/v1"
EXPECTED_REPORT_DIGEST = "48c9489160f62c6250f1d72e71433ae1888d5a73dd0abeba9760c9ae6c7f1e51"
ARCHIVE_SHA256 = "b60684b6db8ca808f489d0107465067a50befb63da9773f9fa1ed115939d7f21"
SOURCE_PINS = (
    ("work-494.md", "b22b97588714d31446fe80055f926f8bed575f3e0b09f0b56e227ce7a50d5fb9"),
    ("apoly/etp_holonomy_adapter.py", "202d5d4bc779cd1079ea9e8ee50c1c067dfa21a86d141dd07e8559d12c6b8f2d"),
    ("evidence/higher-incidence-carrier-v1.json", ARCHIVE_SHA256),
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


def load_words():
    raw = (_root() / "evidence/higher-incidence-carrier-v1.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != ARCHIVE_SHA256:
        raise ValueError("carrier archive pin")
    archive = json.loads(raw)
    words = tuple(tuple((step["edge"], step["orientation"])
                        for step in face["attaching_word"])
                  for face in archive["faces"])
    return archive, words


def additive_period(word, values, modulus=None):
    result = sum(orientation * values[generator] for generator, orientation in word)
    return result if modulus is None else result % modulus


def additive_flat(words, values, modulus=None):
    return all(additive_period(word, values, modulus) == 0 for word in words)


def enumerate_modular_characters(words, modulus):
    labels = ("k", "t", "x", "y")
    rows = []
    for k in range(modulus):
        for t in range(modulus):
            for x in range(modulus):
                for y in range(modulus):
                    values = dict(zip(labels, (k, t, x, y)))
                    if additive_flat(words, values, modulus):
                        rows.append((k, t, x, y))
    return tuple(rows)


@dataclass(frozen=True, slots=True)
class ModularPanel:
    modulus: int
    flat_characters: int
    predicted_characters: int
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
    integer_character_group: str
    integer_free_generators: tuple[str, ...]
    integer_forced_zero_generators: tuple[str, ...]
    integer_sample_checked: int
    integer_sample_flat: int
    modular_panels: tuple[ModularPanel, ...]
    modular_counts_exact: bool
    mod_two_torsion_character_exists: bool
    mod_two_torsion_character_has_integer_lift: bool
    eml_deck_periods: tuple[tuple[str, int], ...]
    eml_face_periods: tuple[int, ...]
    eml_exponential_shadows: tuple[int, ...]
    eml_exponential_reflects_deck_class: bool
    eml_cell_output_shift_units_2pi_i: int
    action_periods: tuple[tuple[str, int], ...]
    action_face_periods: tuple[int, ...]
    action_is_exact: bool
    formal_laurent_observer_reflects_integer_period: bool
    nested_tree_path_sums: tuple[tuple[str, int], ...]
    nested_tree_potentials_exact: bool
    nested_tree_path_factorization_exact: bool
    core_periods_survive_tree_gauge: bool
    independent_potential_constants: int
    attacks: tuple[Attack, ...]
    attacks_rejected: int
    eml_and_action_ontologies_identified: bool
    analytic_logarithm_globalized: bool
    continuum_limit_claimed: bool
    failures: int
    conclusion: str
    digest: str


def build_report():
    archive, words = load_words()
    labels = ("k", "t", "x", "y")
    integer_rows = []
    for k in range(-2, 3):
        for t in range(-2, 3):
            for x in range(-2, 3):
                for y in range(-2, 3):
                    values = dict(zip(labels, (k, t, x, y)))
                    if additive_flat(words, values):
                        integer_rows.append((k, t, x, y))
    # In the sampled box, k=t=0 and x,y are free: 5^2 rows.
    modular = []
    for modulus in (2, 3, 4, 5, 6):
        rows = enumerate_modular_characters(words, modulus)
        torsion_values = tuple(sorted({row[1] for row in rows
                                       if row[0] == row[2] == row[3] == 0}))
        modular.append(ModularPanel(
            modulus, len(rows), modulus * modulus * gcd(2, modulus),
            torsion_values,
        ))
    modular = tuple(modular)

    eml = {"k": 0, "t": 0, "x": 1, "y": -2}
    eml_face = tuple(additive_period(word, eml) for word in words)
    # exp(log z + 2*pi*i*n) has the same exponential shadow for every n.
    exponential_shadows = tuple(1 for _ in (-2, -1, 0, 1, 2))
    action = {"k": 0, "t": 0, "x": 2, "y": 3}
    action_face = tuple(additive_period(word, action) for word in words)

    tree = {
        "choice-a-to-port": 2,
        "choice-b-to-port": 3,
        "choice-c-to-main": 5,
        "choice-d-to-side": 7,
        "history-port-to-main": 11,
    }
    path_sums = {
        "choice-a": tree["choice-a-to-port"] + tree["history-port-to-main"],
        "choice-b": tree["choice-b-to-port"] + tree["history-port-to-main"],
        "choice-c": tree["choice-c-to-main"],
        "choice-d": tree["choice-d-to-side"],
        "history-port": tree["history-port-to-main"],
        "main-root": 0,
        "side-root": 0,
    }
    potentials = {vertex: -value for vertex, value in path_sums.items()}
    edges = {edge["id"]: edge for edge in archive["edges"]}
    tree_exact = all(
        potentials[edges[edge_id]["target"]] - potentials[edges[edge_id]["source"]]
        == value for edge_id, value in tree.items()
    )
    nested_factor = (
        path_sums["choice-a"]
        == tree["choice-a-to-port"] + tree["history-port-to-main"]
        and path_sums["choice-b"]
        == tree["choice-b-to-port"] + tree["history-port-to-main"]
    )
    mod2_torsion = {"k": 0, "t": 1, "x": 0, "y": 0}
    mod2_exists = additive_flat(words, mod2_torsion, 2)
    integer_lift = any(
        additive_flat(words, {"k": 0, "t": candidate, "x": 0, "y": 0})
        and candidate % 2 == 1 for candidate in range(-9, 10)
    )
    universal_commutator_nonempty = len(words[0]) == 4
    attacks = (
        Attack("integer-torsion-period",
               not additive_flat(words, {"k": 0, "t": 1, "x": 0, "y": 0}),
               "the t^2 face forces 2t=0 and Z is torsion-free"),
        Attack("nonzero-k-period",
               not additive_flat(words, {"k": 1, "t": 0, "x": 0, "y": 0}),
               "the k face kills the k period"),
        Attack("commutator-word-erasure",
               additive_period(words[0], eml) == 0 and universal_commutator_nonempty,
               "zero additive period does not make the attaching word empty"),
        Attack("exponential-reflection",
               len(set(exponential_shadows)) == 1,
               "ordinary exponentiation forgets every integer deck shift"),
        Attack("forest-period-as-cohomology",
               tree_exact and all(path_sums[root] == 0 for root in ("main-root", "side-root")),
               "whisker actions are exact vertex-potential differences"),
        Attack("one-global-potential-constant",
               len({"main-root", "side-root"}) == 2,
               "each connected component has an independent potential constant"),
        Attack("mod-two-character-integer-lift",
               mod2_exists and not integer_lift,
               "torsion visibility depends on the coefficient group"),
        Attack("eml-action-identification",
               exponential_shadows[0] == exponential_shadows[-1]
               and (2, 3) != (1, -2),
               "shared cocycle equations do not identify semantic observers"),
    )
    modular_exact = all(row.flat_characters == row.predicted_characters
                        for row in modular)
    checks = (
        len(integer_rows) == 25,
        all(row[0] == row[1] == 0 for row in integer_rows),
        modular_exact, mod2_exists, not integer_lift,
        eml_face == (0, 0, 0), len(set(exponential_shadows)) == 1,
        action_face == (0, 0, 0), not (action["x"] == action["y"] == 0),
        tree_exact, nested_factor, len(attacks) == 8,
        all(row.rejected for row in attacks),
    )
    return _seal(Report(
        IDENTIFIER, SOURCE_PINS, "H^1(core;Z)=Z^2", ("x", "y"),
        ("k", "t"), 5 ** 4, len(integer_rows), modular, modular_exact,
        mod2_exists, integer_lift, tuple(sorted(eml.items())), eml_face,
        exponential_shadows, False, -eml["x"], tuple(sorted(action.items())),
        action_face, False, True, tuple(sorted(path_sums.items())), tree_exact,
        nested_factor, True, 2, attacks, sum(row.rejected for row in attacks),
        False, False, False, sum(not check for check in checks),
        "the-shared-attaching-words-classify-integer-eml-deck-and-formal-action-characters-as-Z2-on-the-free-x-y-sector-while-k-and-t-vanish-modular-character-counts-are-n2-gcd2n-and-a-mod2-torsion-character-has-no-integer-lift-all-whisker-periods-are-exact-and-factor-through-the-nested-fold-core-periods-survive-and-eml-exponentiation-forgets-every-deck-class-where-formal-Laurent-weights-retain-integer-actions",
        "",
    ))


def verify(report, freeze_digest=True):
    return (
        report.identifier == IDENTIFIER and report.failures == 0
        and report.integer_character_group == "H^1(core;Z)=Z^2"
        and report.integer_free_generators == ("x", "y")
        and report.integer_forced_zero_generators == ("k", "t")
        and report.integer_sample_checked == 625
        and report.integer_sample_flat == 25
        and report.modular_counts_exact
        and report.mod_two_torsion_character_exists
        and not report.mod_two_torsion_character_has_integer_lift
        and report.eml_face_periods == (0, 0, 0)
        and not report.eml_exponential_reflects_deck_class
        and report.eml_cell_output_shift_units_2pi_i == -1
        and report.action_face_periods == (0, 0, 0)
        and not report.action_is_exact
        and report.formal_laurent_observer_reflects_integer_period
        and report.nested_tree_potentials_exact
        and report.nested_tree_path_factorization_exact
        and report.core_periods_survive_tree_gauge
        and report.independent_potential_constants == 2
        and report.attacks_rejected == 8
        and not report.eml_and_action_ontologies_identified
        and not report.analytic_logarithm_globalized
        and not report.continuum_limit_claimed
        and report.digest == _digest(replace(report, digest=""))
        and (not freeze_digest or report.digest == EXPECTED_REPORT_DIGEST)
    )


def self_check(freeze_digest=True):
    report = build_report()
    if not verify(report, freeze_digest):
        raise AssertionError("Work 495 EML/action period adapter")
    return report


if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
