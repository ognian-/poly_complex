"""Independent post-freeze capped-orientation hostile for Theory268.

The native proof kernel below does not import the author's receiver. The
suppression reproduction uses only the tiny cap-three guide (217 vertices),
not the frozen experiment's cap-five graph or its twelve evaluation cases.
"""
import hashlib
import json
import unittest

SOURCE = ((-1,), (1, 2))
TARGET = ((1,), (2,))
GOOD_PATH = (11, 0, 5)
WRONG_FIBRE_PATH = (2, 5)
GOOD_DIGEST = "e886a17d243ab1a44cc94a459fb5f7021372753c0e0b63ae7976cf019777e3a2"


def reduce_word(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        else:
            stack.append(letter)
    return tuple(stack)


def invert_word(word):
    return tuple(-letter for letter in reversed(word))


TABLE = (
    [("invert", 0, None, None), ("invert", 1, None, None)]
    + [("multiply", i, 1-i, sign) for i in range(2) for sign in (1, -1)]
    + [("conjugate", i, None, letter) for i in range(2)
       for letter in (1, -1, 2, -2)]
)


def independent_step(state, move):
    operation, i, j, parameter = TABLE[move]
    out = list(state)
    if operation == "invert":
        out[i] = invert_word(state[i])
    elif operation == "multiply":
        other = state[j] if parameter == 1 else invert_word(state[j])
        out[i] = reduce_word(state[i] + other)
    else:
        out[i] = reduce_word((parameter,) + state[i] + (-parameter,))
    return tuple(out)


def independent_receipt(path):
    trace = [SOURCE]
    for move in path:
        trace.append(independent_step(trace[-1], move))
    lengths = [sum(map(len, state)) for state in trace]
    digest = hashlib.sha256(json.dumps(trace, sort_keys=True,
                                      separators=(",", ":")).encode()).hexdigest()
    return {"trace": trace, "target": trace[-1], "moves": path,
            "atoms": len(path), "peak": max(lengths), "work": sum(lengths),
            "states_digest": digest}


class IndependentCappedFibreTest(unittest.TestCase):
    def test_independent_native_certificates(self):
        good = independent_receipt(GOOD_PATH)
        bad = independent_receipt(WRONG_FIBRE_PATH)
        self.assertEqual(good["target"], TARGET)
        self.assertEqual((good["atoms"], good["peak"], good["work"]), (3, 3, 11))
        self.assertEqual(good["states_digest"], GOOD_DIGEST)
        self.assertEqual(bad["target"], TARGET[::-1])
        self.assertEqual((bad["atoms"], bad["peak"], bad["work"]), (2, 3, 8))
        self.assertEqual(min(good["target"], good["target"][::-1]),
                         min(bad["target"], bad["target"][::-1]))
        # The implemented orbit-Pareto test treats this as dominance.
        self.assertLessEqual(bad["atoms"], good["atoms"])
        self.assertLessEqual(bad["work"], good["work"])
        # Independent execution of the supplied five-atom alignment.
        state = bad["target"]
        for move in (2, 5, 2, 1, 9):
            state = independent_step(state, move)
        self.assertEqual(state, TARGET)
        self.assertGreater(bad["atoms"] + 5, 3)

    def test_tiny_actual_search_exhibits_suppression(self):
        import theory264_ac_receiver as ac
        import theory268_ac_experiment as experiment
        heat, model = experiment.guide(3, 8)
        self.assertEqual(model["vertices"], 217)
        self.assertEqual(model["native_graph_apply_calls"], 3038)
        self.assertEqual(model["guide_values_digest"],
                         "66b539cadf311597e719f6372d1c343e5f299a44d5b577fa2c7a5e4e0f57c75e")
        limits = ac.Limits(3, 5, 600)
        literal = experiment.search(SOURCE, "heat-literal", heat,
                                    budget=2000, limits=limits)
        folded = experiment.search(SOURCE, "heat-fold", heat,
                                   budget=2000, limits=limits)
        self.assertEqual(literal["certificate"]["moves"], GOOD_PATH)
        self.assertEqual(literal["online_native_calls"], 56)
        self.assertEqual(folded["status"], "bounded_stop")
        self.assertEqual(folded["reason"], "finite capped queue exhausted")
        self.assertEqual(folded["online_native_calls"], 840)
        self.assertEqual(folded["queue_remaining"], 0)
        self.assertTrue(any(p["state"] == TARGET[::-1]
                            and p["path"] == WRONG_FIBRE_PATH and p["work"] == 8
                            for p in folded["popped"]))
        # The viable exact-target edge was generated from its viable prefix.
        self.assertIn((((1,), (2, 1)), TARGET, 5, 0), folded["accepted_arcs"])
        # But target (3,11) was pruned under the previously kept orbit (2,8).
        self.assertFalse(any(p["state"] == TARGET for p in folded["popped"]))


if __name__ == "__main__":
    unittest.main()

