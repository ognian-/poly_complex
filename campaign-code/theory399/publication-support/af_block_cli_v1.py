"""Strict transport for the pinned Theory399 AF block checked instance.

Delegated arithmetic and receiver qualifiers are unchanged. This wrapper adds
bounded UTF-8 JSON transport and structured rejection, not mathematical proof.
"""
from pathlib import Path
from hashlib import sha256
import argparse, importlib.util, json, sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3]
PRIMARY='campaign-code/theory399/af-source/block_spectral_service_v1.py'
PRIMARY_SHA='2d7df05a65a141f05ccf9c4ad4de2e79333882e2a013d2a29cf4edea0a62a7d0'
MAX_BYTES=8192
OUTPUT_SCHEMA='Theory399BlockSpectrumCheckedValue-v1'
class Parser(argparse.ArgumentParser):
    def error(self,message): raise ValueError(message)
def pairs_hook(pairs):
    out={}
    for k,v in pairs:
        if k in out: raise ValueError('duplicate JSON key')
        out[k]=v
    return out
def parse(raw):
    if len(raw)>MAX_BYTES: raise ValueError('input byte budget exceeded')
    return json.loads(raw.decode('utf-8'),object_pairs_hook=pairs_hook,
        parse_constant=lambda _: (_ for _ in ()).throw(ValueError('nonfinite number')))
def execute(raw):
    request=parse(raw)
    path=ROOT/PRIMARY
    if sha256(path.read_bytes()).hexdigest()!=PRIMARY_SHA:
        raise ValueError('pinned primary implementation changed')
    spec=importlib.util.spec_from_file_location('theory399_pinned_af_block',path)
    primary=importlib.util.module_from_spec(spec);spec.loader.exec_module(primary)
    output=primary.evaluate(request)
    if output.get('schema')!=OUTPUT_SCHEMA or output.get('automatic_promotions')!=0:
        raise ValueError('unexpected primary output boundary')
    return output
def main(argv=None):
    try:
        parser=Parser(description=__doc__);parser.add_argument('--input',default='-')
        args=parser.parse_args(argv)
        if args.input=='-': raw=sys.stdin.buffer.read(MAX_BYTES+1)
        else:
            with Path(args.input).open('rb') as stream: raw=stream.read(MAX_BYTES+1)
        output=execute(raw)
        print(json.dumps(output,sort_keys=True));return 0
    except (OSError,ValueError,TypeError,KeyError,IndexError,UnicodeError,RecursionError,OverflowError) as error:
        print(json.dumps(dict(status='guard-rejected',reason=str(error),automatic_promotions=0),sort_keys=True));return 2
if __name__=='__main__': raise SystemExit(main())
