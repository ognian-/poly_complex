"""One original initialization; exact declaration equality and hostile isolation."""
from copy import deepcopy
from pathlib import Path
import sys
import tempfile
import time
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'apoly'))
import theory317_runtime as runtime
import theory316_services as services
from theory261_search import Rule, InterfaceSpec, step, slot, digest
from theory258_constructors import GuardError


def echo(values):
    return {'status': 'constructed', 'value': deepcopy(values[0])}


def inputs():
    return [{'id': 'input', 'type': 'IntegralSchurInput',
             'value': {'coefficient': 'Z', 'receiver': 'native-first-coordinate-integral-Schur',
                       'retained': [1, 0]}}]


REQUEST = {'interface': 'integral-Schur-minimum', 'inputs': ['input']}


class RuntimeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        from theory316_interfaces import engine as original
        started = time.perf_counter()
        # Deliberately only one original full engine, shared read-only by tests.
        cls.original = original([])
        cls.original_seconds = time.perf_counter() - started
        started = time.perf_counter()
        cls.fast = runtime.engine([])
        cls.fast_seconds = time.perf_counter() - started
        print('T317 equivalence initialization seconds: original=%0.6f one_pass=%0.6f'
              % (cls.original_seconds, cls.fast_seconds), flush=True)

    def test_complete_declarations_and_raw_sort_equality(self):
        self.assertEqual(list(self.original._rules), list(self.fast._rules))
        self.assertEqual(self.original._rules, self.fast._rules)
        self.assertEqual(list(self.original._interfaces), list(self.fast._interfaces))
        self.assertEqual(self.original._interfaces, self.fast._interfaces)
        self.assertEqual(self.original._rules_digest, self.fast._rules_digest)
        self.assertEqual(self.original.registry.snapshot(), self.fast.registry.snapshot())
        self.assertEqual((len(self.fast._rules), len(self.fast._interfaces)), (212, 224))

    def test_complete_old_pin_boundary_retained(self):
        self.assertEqual(self.original._pins, runtime._baseline()['source_pins'])
        for path, value in self.original._pins.items():
            self.assertEqual(self.fast._pins[path], value)
        self.assertEqual(set(self.fast._pins) - set(self.original._pins),
                         {runtime.BASELINE_PATH, runtime.RUNTIME_PATH})

    def test_catalogue_unchanged_and_isolated(self):
        from theory269_live_search import catalogue
        given = catalogue()
        self.assertEqual(len(given), 54)
        expected = deepcopy(given)
        first, second = runtime.engine(given), runtime.engine(given)
        self.assertEqual(first.registry.snapshot(), second.registry.snapshot())
        given[0]['value'] = {'caller_changed': True}
        self.assertEqual(catalogue(), expected)
        self.assertEqual(first.registry.get(expected[0]['id'])['value'], expected[0]['value'])

    def test_declaration_templates_are_deeply_detached(self):
        _, interfaces, _ = runtime.declarations()
        interfaces[-1].templates[0]['rule'] = 'caller-poison'
        fresh = runtime.engine([])
        self.assertEqual(fresh._rules_digest, self.original._rules_digest)
        target = fresh._interfaces['integral-Schur-minimum'].templates[0]
        target['rule'] = 'instance-poison'
        with self.assertRaisesRegex(GuardError, 'contract changed'):
            fresh._verify()
        other = runtime.engine([])
        self.assertEqual(other._rules_digest, self.original._rules_digest)
        self.original._verify()

    def test_caller_registry_and_internal_mutation_isolation(self):
        given = inputs()
        first, second = runtime.engine(given), runtime.engine(given)
        given[0]['value']['retained'][0] = 99
        self.assertEqual(first.registry.get('input')['value']['retained'], [1, 0])
        copy = first.registry.get('input')
        copy['value']['retained'][0] = 77
        first._verify()
        first.registry._records['input']['value']['retained'][0] = 66
        with self.assertRaisesRegex(GuardError, 'registry state changed'):
            first._verify()
        second._verify()
        self.assertEqual(second.registry.get('input')['value']['retained'], [1, 0])

    def test_changed_inherited_source_rejected_after_warm_cache(self):
        runtime.engine([])
        real = runtime.file_sha
        with patch.object(runtime, 'file_sha', side_effect=lambda p:
                          '0'*64 if str(p).endswith('theory316_interfaces.py') else real(p)):
            with self.assertRaisesRegex(ValueError, 'changed inherited runtime dependency'):
                runtime.engine([])

    def test_changed_baseline_rejected_after_warm_cache(self):
        runtime.engine([])
        with patch.object(runtime, 'BASELINE_SHA', '0'*64):
            with self.assertRaisesRegex(ValueError, 'changed Theory317 runtime baseline'):
                runtime.engine([])

    def test_actual_changed_extension_file_rejected_at_execution(self):
        # This is a task-owned temporary fixture, never a historical source edit.
        with tempfile.TemporaryDirectory(prefix='t317-pin-hostile-') as directory:
            path = Path(directory) / 'source.txt'
            path.write_text('frozen extension evidence\n')
            runner = runtime.engine(inputs(), extra_pins={str(path): runtime.file_sha(path)})
            goal = runner.translate(REQUEST)['goal']
            plan = runner.plan(goal)
            path.write_text('changed extension evidence\n')
            with self.assertRaisesRegex(GuardError, 'pinned receiver source changed'):
                runner.execute(plan, goal=goal, reviewer='runtime test', evidence='owned fixture', checker_budget=1)

    def test_source_pins_cannot_be_overridden(self):
        with self.assertRaisesRegex(ValueError, 'conflicts with inherited source pin'):
            runtime.engine([], extra_pins={'apoly/theory316_interfaces.py': '0'*64})

    def test_derived_inputs_and_supplied_digest_forgery_rejected(self):
        for sort in ('NativeDiffuseLawSpectrum', 'NativePrimitiveIntegralFamily',
                     'NativeOctonionicTraceModule', 'NativeGraphSquareWitness', 'NativeThomCapGraphSquare'):
            with self.subTest(sort=sort):
                with self.assertRaisesRegex(GuardError, 'raw input sort not registered'):
                    runtime.engine([{'id': 'forged', 'type': sort, 'value': {}}])
        forged = inputs()
        forged[0]['digest'] = '0'*64
        with self.assertRaisesRegex(GuardError, 'stale supplied payload digest'):
            runtime.engine(forged)

    def test_forged_plan_and_external_goal_guard(self):
        runner = runtime.engine(inputs())
        goal = runner.translate(REQUEST)['goal']
        plan = runner.plan(goal)
        forged = deepcopy(plan)
        forged['candidates'][0]['steps'][0]['rule'] = 'diffuse-law-spectrum'
        forged['digest'] = digest({k: v for k, v in forged.items() if k != 'digest'})
        with self.assertRaisesRegex(GuardError, 'not the current object-bound derivation'):
            runner.execute(forged, goal=goal, reviewer='runtime test', evidence='hostile', checker_budget=1)
        changed_goal = deepcopy(goal)
        changed_goal['label'] = 'other independently supplied goal'
        with self.assertRaisesRegex(GuardError, 'separately requested goal'):
            runner.execute(plan, goal=changed_goal, reviewer='runtime test', evidence='hostile', checker_budget=1)

    def test_checker_budget_native_verification_and_result_isolation(self):
        runner = runtime.engine(inputs())
        goal = runner.translate(REQUEST)['goal']
        plan = runner.plan(goal)
        arguments = dict(goal=goal, reviewer='runtime test', evidence='reviewed literal Schur input')
        stopped = runner.execute(plan, checker_budget=0, **arguments)
        self.assertEqual(stopped['status'], 'budget-stop')
        self.assertEqual(stopped['checker_calls'], 0)
        with patch.object(services, 'DEPENDENCY_SHA', 'PENDING'):
            rejected = runner.execute(plan, checker_budget=1, **arguments)
        self.assertEqual(rejected['status'], 'no-certificate')
        first = runner.execute(plan, checker_budget=1, **arguments)
        self.assertEqual(first['status'], 'constructed')
        self.assertEqual(first['result']['arithmetic_correction'], '16/3')
        first['result']['arithmetic_correction'] = 'forged'
        second = runner.execute(plan, checker_budget=1, **arguments)
        self.assertEqual(second['result']['arithmetic_correction'], '16/3')

    def test_extensible_fresh_builder_without_shadowing(self):
        rule = Rule('runtime-test-echo', ('RuntimeTestInput',), 'RuntimeTestOutput', echo, 'T317-test-only')
        spec = InterfaceSpec(rule.name, rule.inputs, rule.output, (step(rule.name, slot(0)),))
        given = [{'id': 'sample', 'type': 'RuntimeTestInput', 'value': {'literal': [1]}}]
        runner = runtime.engine(given, extra_rules=(rule,), extra_interfaces=(spec,),
                                extra_raw_types=('RuntimeTestInput',))
        spec.templates[0]['rule'] = 'caller-forgery'
        goal = runner.translate({'interface': rule.name, 'inputs': ['sample']})['goal']
        result = runner.search(goal, reviewer='runtime test', evidence='test-only echo', checker_budget=1)
        self.assertEqual(result['result'], {'literal': [1]})
        self.assertNotIn(rule.name, runtime.engine([])._rules)
        with self.assertRaisesRegex(GuardError, 'shadow receiver rules'):
            runtime.engine([], extra_rules=(next(iter(self.fast._rules.values())),))


if __name__ == '__main__':
    unittest.main(verbosity=2)
