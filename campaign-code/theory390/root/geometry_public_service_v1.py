"""Strict public JSON envelopes for the two reviewed geometric finite checkers.

The geometric existence arguments remain written receiver-local proofs. This
adapter supplies neither a geometric marking from integers nor a native port.
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT/'campaign-code/theory390/geometry'))


def need(condition, message):
    if not condition:
        raise ValueError(message)


def no_duplicates(pairs):
    result = {}
    for key, value in pairs:
        need(key not in result, 'Duplicate JSON key: '+key)
        result[key] = value
    return result


def execute(z):
    need(type(z) is dict, 'Object input required')
    schema = z.get('schema')
    if schema == 'PrimitivePolarizedOrbitInput-v1':
        need(set(z) == {'schema','n','q','a','primitive_factors'}, 'Exact primitive orbit fields required')
        need(all(type(z[k]) is int for k in ('n','q','a')), 'Exact integer parameters; no bool/float')
        need(3 <= z['n'] <= 128 and abs(z['q']) <= 10**6 and abs(z['a']) <= 10**6,
             'Finite cyclotomic budget n3..128 and exponents within1e6')
        need(type(z['primitive_factors']) is list and
             all(type(k) is int for k in z['primitive_factors']), 'Exact integer primitive-factor list')
        from primitive_orbit_service_v1 import check
        out = check(**{k:z[k] for k in ('n','q','a','primitive_factors')})
        out.update(schema='PrimitivePolarizedOrbitResult-v1', status='checked',
                   automatic_promotions=0, native_composable=False,
                   geometric_receiver_produced=False,
                   authority='Exact cyclotomic norm conditional on supplied whole-primitive action. Actual geometric realization requires its separately reviewed binding.')
        return out
    need(schema == 'K3ActualExtensionRequest-v1', 'Unknown exact input schema')
    required = {'schema','receiver','polarization_type','extension'}
    need(required <= set(z) <= required|{'claim_full_p'}, 'Exact K3 extension fields required')
    if 'claim_full_p' in z:
        need(type(z['claim_full_p']) is bool, 'claim_full_p must be boolean')
    ds = z['polarization_type']
    need(type(ds) is list and 1 <= len(ds) <= 512 and
         all(type(d) is int and 1 <= d <= 10000 for d in ds),
         'Finite positive integral polarization type: length1..512, entries1..10000')
    from k3_extension_service_v1 import check
    out = check(z)
    out.update(status='checked', public_input_guard='strict typed and bounded envelope',
               numeric_Cech_extension_produced=False,
               source_full_p_object_produced=False)
    return out


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--input', required=True)
    args = parser.parse_args()
    try:
        out = execute(json.loads(Path(args.input).read_text(), object_pairs_hook=no_duplicates))
    except (ValueError, TypeError, KeyError) as exc:
        out = dict(status='guard-rejected', reason=str(exc), automatic_promotions=0)
    print(json.dumps(out, sort_keys=True))
    raise SystemExit(0 if out['status']=='checked' else 2)


if __name__ == '__main__':
    main()
