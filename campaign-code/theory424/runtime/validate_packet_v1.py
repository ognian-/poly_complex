"""Validate frozen runtime publication inputs without rerunning mathematics."""
from common_v1 import *
from publication_validation_v1 import validate,runtime_publication_view,pin_tree
import argparse

def run():
    mapping=read(D/'publication-role-map-v1.json');pin_tree(mapping,pin)
    trajectory=validate(read(T/'evaluation-v1.json'),read,pin)
    runtime=runtime_publication_view(read,pin,mapping)
    coverage=read(D/'coverage-v1.json')
    expected=dict(literal_bindings=20,literal_variants=9,original_contexts=27,source_consumers=10,discovery_consumers=17,discussion_consumers=1)
    assert all(coverage[k]==v for k,v in expected.items())
    for name in ['runtime-literal-coverage-v1.json','literal-variant-passes-v1.json','source-consumer-passes-v1.json','discovery-consumer-passes-v1.json','discussion-consumer-passes-v1.json']:
        pin_tree(read(D/name),pin)
    return dict(schema='Theory424RuntimePacketValidation-v1',status='PASS',runtime=runtime,trajectory=trajectory,coverage=expected,root_adjudicated=False,automatic_promotions=0)
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output');args=parser.parse_args();result=run()
    if args.output:put(args.output,result)
    print(json.dumps(result,indent=2))
