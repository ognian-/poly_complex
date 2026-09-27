import unittest

from theory285_compression import (
    Trace, Macro, candidates, dag_metrics, dedup_families, description_length,
    encode, expand, guard_ok, learn_dictionary, marginal_gain, power_macro_example,
)


CTX = (("receiver", "supplied-A"), ("coinputs", "left,right"))


class CompressionTests(unittest.TestCase):
    def traces(self):
        return [Trace(str(i), "family-" + str(i), tuple("abcd" * 3), CTX) for i in range(3)]

    def test_definition_charged_and_reversible(self):
        traces = self.traces()
        macro = Macro("m", tuple("abcd"), CTX)
        self.assertEqual(macro.definition_cost, 7)
        self.assertEqual(marginal_gain(traces, [], macro), 20)
        for trace in traces:
            cost, encoded = encode(trace, [macro])
            self.assertEqual(cost, 3)
            self.assertEqual(expand(encoded, [macro], trace), trace.body)

    def test_aliases_have_zero_extra_weight(self):
        traces = self.traces()
        alias = Trace("z-alias", traces[0].family, traces[0].body, CTX)
        self.assertEqual(description_length(traces, []), description_length(traces + [alias] * 20, []))
        self.assertEqual(len(dedup_families(traces + [alias])), 3)

    def test_padded_same_family_refused(self):
        trace = self.traces()[0]
        with self.assertRaises(ValueError):
            dedup_families([trace, Trace("padded", trace.family, trace.body * 20, CTX)])

    def test_one_family_cannot_buy_support(self):
        trace = Trace("one", "one", tuple("abcd" * 30), CTX)
        self.assertEqual(candidates([trace]), [])

    def test_swapped_coinputs_do_not_compress_or_expand(self):
        macro = Macro("m", tuple("abcd"), CTX)
        swapped = Trace("s", "s", tuple("abcd"), (("receiver", "supplied-A"), ("coinputs", "right,left")))
        self.assertFalse(guard_ok(swapped, macro))
        self.assertEqual(encode(swapped, [macro])[0], 4)
        with self.assertRaises(ValueError):
            expand((("macro", "m"),), [macro], swapped)

    def test_guard_debt_and_receiver_change_fail_closed(self):
        macro = Macro("m", tuple("abcd"), CTX)
        unknown = Trace("u", "u", tuple("abcd"), CTX, False)
        self.assertEqual(encode(unknown, [macro])[0], 4)
        self.assertEqual(candidates([unknown]), [])
        changed = Trace("v", "v", tuple("abcd"), (("receiver", "supplied-B"), ("coinputs", "left,right")))
        self.assertFalse(guard_ok(changed, macro))

    def test_greedy_marginals_recomputed(self):
        traces = self.traces()
        dictionary, events = learn_dictionary(traces)
        before = description_length(traces, [])["total"]
        after = description_length(traces, dictionary)["total"]
        self.assertEqual(sum(row["net_gain"] for row in events), before - after)
        self.assertTrue(all(row["net_gain"] > 0 for row in events))
        self.assertLess(after, before)

    def test_unpaid_one_use_macro_has_negative_gain(self):
        trace = Trace("t", "t", tuple("abcd"), CTX)
        self.assertLess(marginal_gain([trace], [], Macro("m", tuple("abcd"), CTX)), 0)

    def test_occurrence_expansion_not_shared_dag_size(self):
        row = power_macro_example(12)
        self.assertEqual(row["expanded_primitive_occurrences"], 8192)
        self.assertEqual(row["shared_dag_nodes"], 26)
        self.assertEqual(row["shared_dag_ordered_edges"], 48)
        self.assertEqual(row["max_depth"], 12)

    def test_cyclic_macro_expansion_refused(self):
        with self.assertRaises(ValueError):
            dag_metrics({"a": ["b"], "b": ["a"]}, ["a"])

    def test_duplicate_macro_ids_refused(self):
        macro = Macro("m", tuple("abcd"), CTX)
        with self.assertRaises(ValueError):
            encode(self.traces()[0], [macro, macro])


if __name__ == "__main__":
    unittest.main()
