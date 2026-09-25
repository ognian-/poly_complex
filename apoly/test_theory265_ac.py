"""Hostile, independent-sibling, and exact-Fox tests of Theory265 producers."""
from dataclasses import replace
from pathlib import Path
import sys
import unittest

if __package__:
    from . import theory264_ac_receiver as ac
    from . import theory265_ac_substitution as sub
    from . import theory265_ac_geometry as geo
else:
    import theory264_ac_receiver as ac
    import theory265_ac_substitution as sub
    import theory265_ac_geometry as geo

SIBLING = Path(__file__).resolve().parents[2] / "Andrews-Curtis"


def audit_fox(cert):
    state = cert.source
    for move in cert.moves:
        result = ac.fox_transport(state, move, cert.spec)
        if not result["exact"]:
            raise AssertionError("Fox transport mismatch")
        state = result["target"]
    if state != cert.target:
        raise AssertionError("expanded endpoint mismatch")


class SubstitutionTests(unittest.TestCase):
    def test_witness_and_cost(self):
        source = ((1, 2, -1), (2, 1, 2))
        factors = (sub.Factor(1, -1, (2, -1)), sub.Factor(1, 1, (1, 2)), sub.Factor(1, -1))
        word = ()
        for f in factors:
            r = source[f.row] if f.sign == 1 else ac.inverse(source[f.row])
            word = ac.free_reduce(word + f.conjugator + r + ac.inverse(f.conjugator))
        for spec in (ac.ORDINARY, ac.STABLE):
            cert = sub.multiply_by_witness(source, 0, sub.Witness(word, factors), spec=spec)
            self.assertEqual(cert.target[1], source[1])
            self.assertEqual(cert.atomic_length, 11)
            audit_fox(cert)

    def test_wrong_witnesses_and_self_use(self):
        bad = [sub.Witness((1,), (sub.Factor(1, 1),)),
               sub.Witness((1,), (sub.Factor(0, 1),)),
               sub.Witness((2,), (sub.Factor(True, 1),)),
               sub.Witness((2,), (sub.Factor(1, True),)),
               sub.Witness((2,), (sub.Factor(1, 1, (3,)),)),
               sub.Witness((2,), (sub.Factor(1, 1, (1, -1)),)),
               sub.Witness((True,), (sub.Factor(1, 1),))]
        for witness in bad:
            with self.assertRaises(ac.GuardError):
                sub.multiply_by_witness(ac.TARGET, 0, witness)

    def test_stable_introduction(self):
        witness = sub.Witness((2, 1, -2), (sub.Factor(0, 1, (2,)),))
        cert = sub.introduce_null_word(ac.TARGET, witness)
        self.assertEqual(cert.target, ((1,), (2,), (3, 2, -1, -2)))
        self.assertEqual(cert.atomic_length, 4)
        audit_fox(cert)
        with self.assertRaises(ac.GuardError):
            sub.introduce_null_word(ac.TARGET, witness, spec=ac.ORDINARY)
        with self.assertRaisesRegex(ac.GuardError, "max_rank"):
            sub.introduce_null_word(tuple((i,) for i in range(1, 9)), sub.Witness((), ()))
        with self.assertRaisesRegex(ac.GuardError, "false"):
            sub.introduce_null_word(ac.TARGET, replace(witness, word=(1,)))

    def test_positive_and_negative_substitution(self):
        word = (1, 2, 1)
        for sign in (-1, 1):
            occurrence = word if sign == 1 else ac.inverse(word)
            source = ((2,) + occurrence + (2,), (2,), (3,) + ac.inverse(word))
            cert = sub.substitute_occurrence(source, 0, 2, word, 1, sign=sign)
            self.assertEqual(cert.target[0], (2, sign * 3, 2))
            self.assertEqual(cert.target[1:], source[1:])
            audit_fox(cert)
        for kwargs in ({"row": 2}, {"helper_row": 1}, {"offset": 0}, {"sign": True}, {"offset": True}):
            args = dict(row=0, helper_row=2, word=word, offset=1, sign=-1)
            args.update(kwargs)
            with self.assertRaises(ac.GuardError):
                sub.substitute_occurrence(source, **args)

    def test_singleton_clearing_and_renumbering(self):
        source = ((2, 1, -2, 3, 2), (-2,), (3, -2, 1))
        compiler = sub.Compiler(source)
        sub.eliminate_singleton(compiler, 1)
        cert = compiler.certificate(((1, 2), (2, 1)))
        audit_fox(cert)
        # Raw deletion is invalid until clearing; a negative singleton is not free.
        for source, row in [(((1,), (1, 2)), 0), (((-1,), (2,)), 0), (((2, 1, -2), (2,)), 0)]:
            with self.assertRaises(ac.GuardError):
                ac.apply(source, 15 + row, ac.STABLE)

    def test_budget_and_forged_cost(self):
        witness = sub.Witness((2, 1, -2), (sub.Factor(0, 1, (2,)),))
        with self.assertRaisesRegex(ac.GuardError, "probe budget"):
            sub.introduce_null_word(ac.TARGET, witness, budget=3)
        cert = sub.introduce_null_word(ac.TARGET, witness)
        for bad in (replace(cert, work=0), replace(cert, atomic_length=True), replace(cert, states_digest="x")):
            with self.assertRaises(ac.GuardError):
                ac.check_certificate(bad)
        with self.assertRaises(ac.GuardError):
            sub.introduce_null_word(ac.TARGET, witness, limits=ac.Limits(100, 4, 1000))
        compiler = sub.Compiler(((1,), (1, 2)), budget=1)
        with self.assertRaises(ac.GuardError):
            compiler.emit(ac.Move("destabilize", 0))
        self.assertEqual(compiler.atomic_probes, 1)
        with self.assertRaisesRegex(ac.GuardError, "probe budget"):
            compiler.emit(ac.Move("invert", 0))


class GeometricTests(unittest.TestCase):
    def test_all_small_triangulations(self):
        for n in range(3, 8):
            for i in range(len(geo.triangulations(tuple(range(n))))):
                cert, rotation = geo.realize(geo.prospective_polygon(n, i, i + 2))
                self.assertEqual(cert.target, ())
                self.assertEqual(rotation["capped_euler_characteristic"], 2)
                audit_fox(cert)

    def test_geometry_hostiles(self):
        polygon = geo.prospective_polygon(5, 2, 0)
        bad = [replace(polygon, coordinates=((0, 0), (1, 1), (2, 0), (3, 9), (4, 16))),
               replace(polygon, triangles=polygon.triangles[:-1]),
               replace(polygon, triangles=(polygon.triangles[0],) * 3),
               replace(polygon, triangles=((0, 1, []),) + polygon.triangles[1:]),
               replace(polygon, triangles=((0, {}, 2),) + polygon.triangles[1:]),
               replace(polygon, tree=polygon.tree[:-1]),
               replace(polygon, chords=polygon.chords[::-1] + polygon.chords[:1]),
               replace(polygon, coordinates=polygon.coordinates + ((5, 25),))]
        for p in bad:
            with self.assertRaises(ac.GuardError):
                geo.realize(p)
        with self.assertRaises(ac.GuardError):
            geo.realize(geo.prospective_polygon(11, 0, 0))

    def test_no_unrestricted_termination_claim(self):
        with self.assertRaisesRegex(ac.GuardError, "no singleton"):
            sub.singleton_collapse(((1, 2), (2, 1)))


@unittest.skipUnless(SIBLING.exists(), "read-only sibling oracle unavailable")
class SiblingTests(unittest.TestCase):
    def test_expanded_new_paths(self):
        sys.dont_write_bytecode = True
        sys.path.insert(0, str(SIBLING / "competition" / "tools"))
        from verifier import stable_core
        cases = [geo.realize(geo.prospective_polygon(n, 0, n))[0] for n in range(3, 11)]
        cases += [sub.introduce_null_word(ac.TARGET, sub.Witness((2, 1, -2), (sub.Factor(0, 1, (2,)),)))]
        for cert in cases:
            state, work, peak = cert.source, sum(map(len, cert.source)), sum(map(len, cert.source))
            for move in cert.moves:
                state, reason = stable_core.apply_move(state, move)
                self.assertIsNone(reason)
                work += sum(map(len, state))
                peak = max(peak, sum(map(len, state)))
            self.assertEqual((state, work, peak), (cert.target, cert.work, cert.peak_total_length))


if __name__ == "__main__":
    unittest.main()
