"""Exact beta moments on declared independent, common-rate Gamma primitives.

This wrapper preserves the sealed primary checker and supplies the top-level
contract required by the common checked-source dispatcher. It constructs an
abstract law witness, not a physical random-variable realizer.
"""
from pathlib import Path
import argparse
import importlib.util
import json
import sys

ROOT=Path(__file__).resolve().parents[3]
spec=importlib.util.spec_from_file_location('theory395_beta_primary',ROOT/'campaign-code/theory395/analytic/beta_ratio_service_v1.py')
primary=importlib.util.module_from_spec(spec)
spec.loader.exec_module(primary)

def strict(data):
    if len(data)>4096:
        raise ValueError('Input byte budget 4096')
    def bad_constant(value):
        raise ValueError('Non-JSON numeric constant: '+value)
    return json.loads(data,object_pairs_hook=primary.hook,parse_constant=bad_constant)

def checked(payload):
    result=primary.checked(payload)
    result['source_hypotheses']={
        'primitive_laws':'A~Gamma(a,rate), B~Gamma(b,rate)',
        'rate':'One common positive rate; rate=1 is the standard representative.',
        'independence':'A and B are assumed independent in this abstract source law.',
        'ratio':'U=A/(A+B)',
        'total':'T=A+B; U and T are independent under precisely these hypotheses.',
        'physical_realizer_supplied':False,
        'labels_prove_independence':False,
        'unequal_rates_covered':False,
    }
    result['authority']='Exact rational moments and Stein/size-bias identities for the declared abstract source family.'
    result['source_to_original_receiver_map']=False
    return result

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input',required=True)
    args=parser.parse_args()
    try:
        output=checked(strict(Path(args.input).read_bytes()))
        code=0
    except (OSError,ValueError,TypeError,KeyError,RecursionError) as error:
        output=dict(status='guard-rejected',reason=str(error),automatic_promotions=0)
        code=2
    print(json.dumps(output,indent=2,sort_keys=True,allow_nan=False))
    return code

if __name__=='__main__':
    raise SystemExit(main())
