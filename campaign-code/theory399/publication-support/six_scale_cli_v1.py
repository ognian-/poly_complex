"""Guarded CLI for the pinned Theory399 rational moment-family certificate.

Only input transport and explicit output qualification are added. The immutable
primary certificate and its rational arithmetic are not altered or re-proved.
"""
from pathlib import Path
from hashlib import sha256
import argparse, importlib.util, json, sys
sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
PRIMARY = 'campaign-code/theory399/analytic/six_scale_service_v1.py'
PRIMARY_SHA = 'ae3b80be683c87e1da38eae67c5ec42b8378c9026f60e392564e92e1b23af163'
MAX_BYTES = 2048
class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise ValueError(message)
def execute(raw):
    source = ROOT / PRIMARY
    if sha256(source.read_bytes()).hexdigest() != PRIMARY_SHA:
        raise ValueError('pinned primary implementation changed')
    spec = importlib.util.spec_from_file_location('theory399_pinned_six_scale_primary', source)
    primary = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(primary)
    value = primary.execute(primary.parse(raw))
    if value['schema'] != 'Theory399SixScaleWitness-v1' or value['automatic_promotions'] != 0:
        raise ValueError('unexpected primary output boundary')
    value.update(schema='Theory399SixScaleWitness-v2',
        matched=['normalization', 'seven right Mellin residues',
                 'requested rational regular value at p=1/2',
                 'requested rational regular value at p=1',
                 'requested rational regular value at p=2'],
        regular_value_semantics={
            'requested_regular_values': value['parameters'],
            'request_identified_as_original_law_fibre': False,
            'explanation': 'This checked output instantiates the requested rational parameter fibre. The exact original-law moment triple is not supplied or identified by this request.'},
        whole_law_identity_claim=False,
        authority='Instantiation of the frozen interval existence certificate for the requested rational moment triple; no independent contraction rerun, exact point root, original-law parameter identity or whole-law equality.')
    return value
def main(argv=None):
    try:
        parser = Parser(description=__doc__)
        parser.add_argument('--input', default='-', help='JSON file, or - for stdin')
        args = parser.parse_args(argv)
        if args.input == '-':
            raw = sys.stdin.buffer.read(MAX_BYTES + 1)
        else:
            with Path(args.input).open('rb') as stream:
                raw = stream.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError('input exceeds2048 bytes')
        print(json.dumps(execute(raw), sort_keys=True))
        return 0
    except (OSError, ValueError, TypeError, KeyError, IndexError, UnicodeError, RecursionError, OverflowError) as error:
        print(json.dumps(dict(status='guard-rejected', reason=str(error), automatic_promotions=0), sort_keys=True))
        return 2
if __name__ == '__main__':
    raise SystemExit(main())
