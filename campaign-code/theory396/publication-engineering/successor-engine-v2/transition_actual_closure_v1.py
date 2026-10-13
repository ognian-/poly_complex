#!/usr/bin/env python3
"""Narrow Theory397 capture adapter for the actual reviewed Theory396 closure.

No campaign opens here. The existing namespace-aware engine and every clean,
remote, goal, conservation and installation predicate remain unchanged.
"""
from pathlib import Path
from hashlib import sha256
import argparse,importlib.util,json
ROOT=Path(__file__).resolve().parents[4];HERE=Path(__file__).resolve().parent
def need(ok,message):
 if not ok:raise ValueError(message)
def pin(path):
 target=ROOT/path;need(target.resolve()==target and not target.is_symlink(),'Literal contained dependency required')
 raw=target.read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def read(path):return json.loads((ROOT/path).read_bytes())
manifest=read(str((HERE/'actual-closure-sources-v1.json').relative_to(ROOT)))
for ref in [manifest['previous_transition'],manifest['actual_closure'],manifest['receipt_adapter'],manifest['receipt_adapter_base']]:need(pin(ref['path'])==ref,'Changed reviewed transition dependency: '+ref['path'])
spec=importlib.util.spec_from_file_location('prior_namespace_transition',ROOT/manifest['previous_transition']['path']);prior=importlib.util.module_from_spec(spec);spec.loader.exec_module(prior)
base=prior.configured_base();legacy_verifier=base.predecessor_verifier

def campaign(n):need(type(n)is int and n==397,'This exact predecessor adapter supports only unopened Theory397')

def declared_verifier(n,validation,actual_closure,actual_adapter):
 campaign(n)
 need(validation['closure_implementation']==actual_closure==manifest['actual_closure'],'Validation does not pin the exact reviewed Theory396 closure')
 need(validation['closure_receipt_adapter']==actual_adapter==manifest['receipt_adapter'],'Validation does not pin the exact current receipt adapter')
 need(validation['closure_receipt_adapter_base']==manifest['receipt_adapter_base'],'Validation does not pin the unchanged receipt adapter base')
 return actual_closure['path']

def predecessor_verifier(n,pointer):
 campaign(n)
 receipt=base.read(pointer['actual_clean_closure']);validation=base.read(receipt['validation'])
 implementation=validation['closure_implementation'];adapter=validation['closure_receipt_adapter']
 return declared_verifier(n,validation,pin(implementation['path']),pin(adapter['path']))

def configured_base():
 # Base capture still invokes the actual verifier subprocess and every original
 # actual-clean/remote/goal/state predicate. Only its permitted exact location differs.
 current=prior.configured_base();current.predecessor_verifier=predecessor_verifier
 return current

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('stage',choices=['plan','capture','preview'],nargs='?',default='plan');ap.add_argument('--campaign',type=int,required=True);ap.add_argument('--request');args=ap.parse_args();campaign(args.campaign)
 if args.stage=='plan':
  outputs=prior.engine(args.campaign)
  result=dict(schema='Theory397ActualClosureTransitionPlan-v1',status='ENGINE-PLAN-ONLY',campaign=397,generated_files=[dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())for path,raw in outputs.items()],actual_predecessor_closure=manifest['actual_closure'],actual_receipt_adapter=manifest['receipt_adapter'],engine_roles_unchanged=True,future_blind_namespace_separately_required=True,actual_campaign_opened=False,repository_writes=0,automatic_promotions=0)
 elif args.stage=='capture':result=configured_base().capture(args.campaign)
 else:need(args.request,'Explicit root opening request required');result=configured_base().preview(args.campaign,args.request)
 print(json.dumps(result,sort_keys=True,indent=2))
if __name__=='__main__':main()
