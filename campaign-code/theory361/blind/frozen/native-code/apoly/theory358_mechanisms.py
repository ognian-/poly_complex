"""Prospective EML/Fold recipes over actual, pinned receiver occurrences.

This extends the established common-state interface without changing its
matcher, bounded checkers, source admission or mathematical authority. The new
rows remain research recipes; caller supplied local probes decide their actual
receiver consequences. Native outputs and requests are distinct occurrences.
"""
from __future__ import annotations

from pathlib import Path
from theory357_mechanisms import ReviewedMechanismService as _PreviousService

ROOT=Path(__file__).resolve().parents[1]
DEFAULT_LIBRARIES=(
    'theory257-techniques-v2.json',
    'campaign-code/theory357/mechanisms/reviewed-contracts.json',
    'campaign-code/theory358/search/reviewed-contracts.json',
)
SCHEMA='Theory358ReviewedMechanismService-v1'

class ReviewedMechanismService(_PreviousService):
    def __init__(self, root: Path=ROOT, libraries=DEFAULT_LIBRARIES):
        super().__init__(root, libraries)

    def run(self,state:dict,**kwargs)->dict:
        result=super().run(state,**kwargs)
        result['schema']=SCHEMA
        result['role_boundary']='actual pinned native operands and literal requests; no missing producer is supplied by naming its role'
        return result

    def feedback(self,first:dict,event:dict,**kwargs)->dict:
        result=super().feedback(first,event,**kwargs)
        result['schema']=SCHEMA
        return result

def main(argv=None):
    import argparse,json
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=ROOT)
    parser.add_argument('--library',action='append')
    sub=parser.add_subparsers(dest='command',required=True)
    sub.add_parser('audit')
    for command in ('pin','retrieve','run'):
        p=sub.add_parser(command);p.add_argument('--state',type=Path,required=True)
        if command!='pin':
            p.add_argument('--abductive',action='store_true');p.add_argument('--limit',type=int,default=3)
        if command=='run':p.add_argument('--round-id',required=True)
    p=sub.add_parser('feedback');p.add_argument('--first',type=Path,required=True);p.add_argument('--event',type=Path,required=True);p.add_argument('--round-id',required=True)
    args=parser.parse_args(argv);service=ReviewedMechanismService(args.root,args.library or DEFAULT_LIBRARIES)
    if args.command=='audit':result={'schema':SCHEMA,'audit':service.audit,'pins':service.pins,'library_digest':service.library_digest,'automatic_promotions':0}
    elif args.command=='feedback':result=service.feedback(json.loads(args.first.read_text()),json.loads(args.event.read_text()),round_id=args.round_id)
    else:
        state=json.loads(args.state.read_text())
        if args.command=='pin':result=service.pin_question(state)
        elif args.command=='retrieve':result=service.retrieve(state,allow_missing=args.abductive,limit=args.limit)
        else:result=service.run(state,round_id=args.round_id,allow_missing=args.abductive,limit=args.limit)
    print(json.dumps(result,sort_keys=True,indent=2))
    return 0

if __name__=='__main__':raise SystemExit(main())
