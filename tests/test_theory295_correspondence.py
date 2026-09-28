import sympy as q
import unittest

from apoly.theory295_correspondence import (
    domination_certificate, elliptic_quotients, fermat_surface_lines,
    group_annihilator, receipt, sector_character_audit, full_e_sector_audit,
)


def test_literal_map_and_generic_degree():
    data = domination_certificate()
    assert data["containment_residual"] == 0
    assert data["generic_degree"] == 64
    assert data["not_a_global_morphism"]


def test_group_annihilator_is_not_a_heuristic_character_match():
    data = group_annihilator()
    assert data["group_order"] == 512
    assert len(data["annihilator"]) == 8
    assert len(data["rho_q_squared_minus_eigenspace"]) == 4


def test_exhaustive_source_sector_and_native_character_match():
    from apoly.theory293_hodge import CHARACTERS
    data = sector_character_audit()
    assert data["diagonal_e_rank"] == 8
    assert set(data["native_characters"]) == {a for a in CHARACTERS if a[0] == a[1]}
    assert len(data["source_character_triples"]) == 8
    assert data["surface_characters"] == [(2, 2, 6, 6), (6, 6, 2, 2)]


def test_real_signed_rational_surface_divisors_are_nondegenerate():
    data = fermat_surface_lines()
    assert q.Matrix(data["Gram"]) == -q.eye(2)/4
    assert data["line_count"] == 64
    assert data["primitive"]


def test_drop_diagonal_projector_still_has_only_tate_surface_receiver():
    from apoly.theory293_hodge import CHARACTERS
    data = full_e_sector_audit()
    assert data["source_rank"] == 24
    assert set(data["target_characters"]) == set(CHARACTERS)
    assert data["surface_characters"] == [(2, 2, 6, 6), (6, 6, 2, 2)]
    assert not data["p_diag_required"]


def test_actual_elliptic_maps_not_only_ode_matching():
    data = elliptic_quotients()
    assert data["j_at_zero"] == 8000
    assert data["elliptic_quotient"]["degree"] == 2
    assert data["degree8_quotient"]["genus"] == 3
    assert not data["CM_or_isogeny_calibration_proved"]


def test_authority_and_producer_boundaries():
    data = receipt()
    assert data["automatic_promotions"] == 0
    assert not data["explicit_cycle_equations_algorithm"]
    assert not data["relative_family_of_cycles_on_marked_branch"]
    assert not data["compact_integral_Pham_matrix"]
    assert "rank8" in data["scope"]


class CorrespondenceTests(unittest.TestCase):
    test_map = staticmethod(test_literal_map_and_generic_degree)
    test_group = staticmethod(test_group_annihilator_is_not_a_heuristic_character_match)
    test_rank8 = staticmethod(test_exhaustive_source_sector_and_native_character_match)
    test_surface_divisors = staticmethod(test_real_signed_rational_surface_divisors_are_nondegenerate)
    test_rank24 = staticmethod(test_drop_diagonal_projector_still_has_only_tate_surface_receiver)
    test_elliptic_maps = staticmethod(test_actual_elliptic_maps_not_only_ode_matching)
    test_authority = staticmethod(test_authority_and_producer_boundaries)


if __name__ == "__main__":
    unittest.main()
