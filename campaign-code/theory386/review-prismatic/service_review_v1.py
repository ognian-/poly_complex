"""Fresh changed-input and hostile audit through the actual draft dispatcher."""
from pathlib import Path
import importlib.util
import json

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('dispatch', ROOT/'apoly/checked_source_service.py')
dispatch = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dispatch)


def save(name, data):
    p = HERE/name
    assert not p.exists(), p
    p.write_text(json.dumps(data, indent=2)+'\n')


def main():
    contracts = json.loads((ROOT/'campaign-code/theory386/root/prismatic/candidate-services-v2.json').read_text())['services']
    witt = dict(schema='CMWitt2SourceInput-v1', depth=3, r=3, cyclotomic_power=8, coordinates='standard-Witt')
    cm = dict(schema='CM11SignedCurveProjectorInput-v1', zeta_power=8, curve_coefficients=[11,-6], receiver='special-fibre-F243')
    cases = []
    for contract in contracts:
        name = 'witt' if contract['id'].endswith('witt2') else 'cm'
        base = witt if name == 'witt' else cm
        for pin in [contract['implementation'], *contract['dependencies'], *contract['evidence']]:
            dispatch.read_pin(pin)
        variants = [('fresh', base, 'checked')]
        if name == 'witt':
            variants += [('fresh2', dict(base, depth=2, r=1, cyclotomic_power=4), 'checked'),
                         ('omega-chart', dict(base, coordinates='omega_n'), 'guard-rejected'),
                         ('nonunit-power', dict(base, cyclotomic_power=3), 'guard-rejected'),
                         ('depth-bound', dict(base, depth=7), 'guard-rejected'),
                         ('bool', dict(base, r=True), 'guard-rejected')]
        else:
            variants += [('fresh2', dict(base, zeta_power=10, curve_coefficients=[-16,9], receiver='characteristic-zero-Qzeta11'), 'checked'),
                         ('F3-label', dict(base, receiver='special-fibre-F3'), 'guard-rejected'),
                         ('nonunit-pairing', dict(base, curve_coefficients=[1,0]), 'guard-rejected'),
                         ('zero-zeta', dict(base, zeta_power=0), 'guard-rejected'),
                         ('bool', dict(base, zeta_power=True), 'guard-rejected')]
        variants += [('extra-key', dict(base, arbitrary_claim=True), 'guard-rejected')]
        for tag, inp, expected in variants:
            save(name+'-'+tag+'-input-v1.json', inp)
            result, code = dispatch.execute(contract, inp)
            save(name+'-'+tag+'-output-v1.json', result)
            assert result['status'] == expected, result
            assert code == (0 if expected == 'checked' else 2), (tag, code)
            cases.append(dict(service=contract['id'], case=tag, status=result['status'], exit_code=code))
    out = dict(schema='Theory386PrismaticIndependentServiceReview-v1', status='PASS', cases=cases,
               automatic_promotions=0, admission_mutated=False, native_ports=0,
               interface='actual pinned unadmitted dispatcher primitive',
               qualification='Public CLI admission remains a root publication check; this audit creates no admission.')
    save('service-checks-v1.json', out)
    print(json.dumps({'status':'PASS', 'cases':len(cases)}))


if __name__ == '__main__':
    main()
