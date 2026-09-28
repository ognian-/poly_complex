"""Advisory multi-input charts: supplied dependencies, gauge and kernel guards."""
from theory245_sketch_v3 import Seed, Rule, Constructor, port
from theory295_sketch import serial
from theory257_adjudication import install, json_data


def charts():
    def p(sort, coefficient='Q'):
        return port(sort, coefficient=coefficient, branch='specified',
                    obj='supplied-T298-incidence', realization='native')

    def seed(name, sort):
        return Seed(name, p(sort), 'theory298-rdic.md', 'explicit-conditional-premise')

    base = [seed('frame', 'NativeFrame'), seed('coefficients', 'LiteralCoefficients')]
    relative = [seed('dependencies', 'DependencyImage'), seed('gauge', 'SpecifiedCoefficientCommutant')]
    bistochastic = [seed('bistochastic', 'BistochasticMass')]
    mass = [seed('mass-commutant', 'AaStarInCoefficientCommutant')]
    chain = [seed('source', 'SourceChain'), seed('zero-final', 'FinalCurvatureZero'),
             seed('chain-map', 'CombinedChainMap')]
    rules = [
        Rule('RelativeGaugePresentation',
             (p('NativeFrame'), p('LiteralCoefficients'), p('DependencyImage'), p('SpecifiedCoefficientCommutant')),
             p('RelativeGaugeMomentPresentation'), 'guarded-multi-input-presentation',
             'theory298-rdic.md', 'written-theorem', ('K=1',)),
        Rule('FullMomentPreservation',
             (p('RelativeGaugeMomentPresentation'), p('BistochasticMass'), p('AaStarInCoefficientCommutant')),
             p('FullMomentPreservation'), 'fixed-algebra-criterion',
             'theory298-rdic.md', 'written-theorem', ('K=1',)),
        Rule('KernelCriterion',
             (p('SourceChain'), p('FinalCurvatureZero'), p('CombinedChainMap'), p('AcyclicDeletedKernel')),
             p('QuasiIsomorphism'), 'surjective-chain-map-kernel-criterion',
             'theory298-rdic.md', 'written-theorem', ('degreewise-coisometry',))]
    cases = [
        ('relative_missing_dependencies_and_gauge', base, p('RelativeGaugeMomentPresentation'), False),
        ('relative_with_explicit_dependencies_and_gauge', base + relative, p('RelativeGaugeMomentPresentation'), True),
        ('full_missing_mass_commutant', base + relative + bistochastic, p('FullMomentPreservation'), False),
        ('full_with_bistochastic_and_mass_commutant', base + relative + bistochastic + mass, p('FullMomentPreservation'), True),
        ('final_zero_without_kernel_acyclicity', chain, p('QuasiIsomorphism'), False),
        ('chain_after_explicit_acyclic_kernel', chain + [seed('acyclic', 'AcyclicDeletedKernel')], p('QuasiIsomorphism'), True),
        ('integral_coefficient_cast_rejected', base + relative, p('RelativeGaugeMomentPresentation', 'Z'), False),
        ('real_coefficient_cast_rejected', base + relative, p('RelativeGaugeMomentPresentation', 'R'), False)]
    results = {}
    for key, seeds, target, expected in cases:
        constructor = Constructor(seeds, rules, ('K=1', 'degreewise-coisometry'))
        rows = constructor.solve(target, depth=5)
        complete = any(not row['holes'] and not row['debt'] for row in rows)
        assert complete == expected, (key, rows)
        results[key] = {'rows': rows, 'rejections': constructor.rejections,
                        'calls': constructor.calls, 'complete_typed_plan': complete}
    return results


def build():
    install('theory298-sketch.json', json_data({
        'schema': 'Theory298MultiInputSketch-v1', 'results': serial(charts()),
        'origin': 'authored after local proofs; not autonomous or independent discovery',
        'authority': 'typed advisory plans, not executable services or kernel-checked proofs',
        'actual_masked_chain_kernel_is_not_acyclic': True,
        'explicit_acyclic_kernel_chart_is_conditional_not_the_hostile_example': True,
        'full_moment_preservation_not_full_gauge_presentation_equivalence': True,
        'no_path_scope': 'frozen eight-chart rational grammar, supplied seeds, depth5',
        'reopening': 'supply missing receiver-local premises or independently prove a new guarded coefficient extension',
        'source_record_binding': False, 'automatic_promotions': 0}))
    print('PASS eight proof charts with explicit dependency, gauge, mass and kernel guards')


if __name__ == '__main__':
    build()
