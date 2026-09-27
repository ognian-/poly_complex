from copy import deepcopy
import unittest

from theory285_compression_typed import make_macro, compress, expand, tree_cost, cost, normalize


def port(i):
    return {"kind": "port", "index": i, "type": "SameSort", "binding": {"id": str(i), "payload_digest": str(i) * 64}}


def call(*args):
    return {"kind": "call", "rule": "supplied-pair", "contract": "test-only", "output": "SameSort", "inputs": list(args)}


class TypedCompressionTests(unittest.TestCase):
    def setUp(self):
        self.ast = call(call(call(port(0), port(1)), port(0)), port(1))
        self.macro = make_macro(self.ast, "engine")
        self.debt = ["native guards not checked"]

    def test_order_and_repeated_port_equalities(self):
        shape, binding = normalize(self.ast)
        self.assertEqual([x["index"] for x in binding], [0, 1])
        _, encoded = compress(self.ast, [self.macro], "engine", self.debt)
        self.assertEqual(encoded["kind"], "macro")
        self.assertEqual(expand(encoded, [self.macro], "engine", self.debt), self.ast)
        encoded["bindings"].reverse()
        with self.assertRaises(ValueError):
            expand(encoded, [self.macro], "engine", self.debt)

    def test_changed_payload_and_context_rejected(self):
        _, encoded = compress(self.ast, [self.macro], "engine", self.debt)
        stale = deepcopy(encoded)
        stale["bindings"][0]["binding"]["payload_digest"] = "a" * 64
        with self.assertRaises(ValueError):
            expand(stale, [self.macro], "engine", self.debt)
        with self.assertRaises(ValueError):
            expand(encoded, [self.macro], "different-engine", self.debt)

    def test_guard_debt_cannot_be_erased(self):
        _, encoded = compress(self.ast, [self.macro], "engine", self.debt)
        with self.assertRaises(ValueError):
            expand(encoded, [self.macro], "engine", [])
        with self.assertRaises(ValueError):
            compress(self.ast, [self.macro], "engine", [])

    def test_dictionary_port_and_guard_cost_paid(self):
        expected = tree_cost(self.macro["shape"]) + 1 + 2 + 1
        self.assertEqual(self.macro["definition_cost"], expected)

    def test_alias_padding_cannot_improve_cost(self):
        row = {"id": "x", "ast": self.ast, "context": "engine", "family": "one", "guard_debt": self.debt}
        baseline = cost([row], [self.macro])
        self.assertEqual(cost([row] * 100, [self.macro]), baseline)
        self.assertEqual(baseline["effective_root_contract_families"], 1)


if __name__ == "__main__":
    unittest.main()
