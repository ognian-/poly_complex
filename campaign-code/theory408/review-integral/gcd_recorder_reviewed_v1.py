"""Reviewed pinned, separately callable literal seven-rule selected-GCD recorder."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,os,sys
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
MANIFEST_SHA='ff6f1795bc6dfbf973865e187c18f190b0f3d79dc0f7b8d3c4821275882a6b5f'
def checked_dependencies():
    raw=(HERE/'gcd-dependencies-v1.json').read_bytes()
    if hashlib.sha256(raw).hexdigest()!=MANIFEST_SHA:
        raise ValueError('dependency manifest digest mismatch')
    data=json.loads(raw)
    for row in data['files']:
        blob=(ROOT/row['path']).read_bytes()
        if len(blob)!=row['bytes'] or hashlib.sha256(blob).hexdigest()!=row['sha256']:
            raise ValueError('dependency digest mismatch: '+row['path'])
    return data

def load_receiver():
    checked_dependencies()
    folder=ROOT/'campaign-code/theory408/integral-history'
    sys.path.insert(0,str(folder))
    spec=importlib.util.spec_from_file_location('theory408_reviewed_gcd_recorder',folder/'gcd_recorder_v1.py')
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--input',required=True);args=parser.parse_args()
    try:
        raw=Path(args.input).resolve().read_bytes()
        if len(raw)>16384:raise ValueError('input too large')
        def pairs(items):
            value={}
            for key,item in items:
                if key in value:raise ValueError('duplicate JSON key')
                value[key]=item
            return value
        def reject_constant(value):raise ValueError('nonfinite JSON number')
        request=json.loads(raw,object_pairs_hook=pairs,parse_constant=reject_constant)
        os.chdir(ROOT);module=load_receiver()
        result=module.execute(request)
        result['reviewed_dependency_manifest_sha256']=MANIFEST_SHA
        result['review_qualification']='Pinned current source and transitive metric; one selected positive-denominator pair is normalized on the actual tape; physical force/clock and native composition are not supplied.'
        print(json.dumps(result,sort_keys=True));return 0
    except (ValueError,TypeError,KeyError,OSError) as error:
        print(json.dumps({'status':'GUARD_REJECTED','reason':str(error),'automatic_promotions':0}));return 2
if __name__=='__main__':raise SystemExit(main())
