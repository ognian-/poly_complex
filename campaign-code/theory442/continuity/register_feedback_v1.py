#!/usr/bin/env python3
"""Root-only installation of the exact reviewed opening feedback refinement.

Default is read-only. Root must inspect the staging manifest/gate and explicitly
pass --install. This does not adjudicate any mathematical claim or execute a
research attempt. Historical canonical bytes are never rewritten.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
sys.path.insert(0,str(HERE))
from detour_gate_v2 import check, read_pin, all_pins, load_canonical, need
from segmented_ledger_v1 import LedgerSnapshot, prepare_append, root_lock, install, decode, encode

BASE='campaign-code/theory442/continuity/opening-registration-v1/'
def pin(name):
 raw=(ROOT/name).read_bytes();return dict(path=name,bytes=len(raw),sha256=sha256(raw).hexdigest())

def run(do_install=False):
 stage_path=BASE+'staging-manifest.json'
 stage_pin=pin(stage_path)
 stage=decode((ROOT/stage_path).read_bytes())
 need(stage['status']=='STAGED-OPENING-GATE-PASS' and stage['schema']=='Theory442FeedbackOpeningStaging-v1','Wrong opening stage')
 for k,v in dict(events_before=6077,events_after=6078,new_parent_registrations=0,new_mathematical_attempts=0,
                 commitments=492,closed=214,pending=278,active=3,deferred=275,facets=19,
                 feedback_subquestions=35,installed_events=0,automatic_promotions=0).items():
  need(type(stage[k]) is int and stage[k]==v,'Wrong exact opening '+k)
 prefix=stage['staged_publication_directory']+'/'
 overlay={ref['path'][len(prefix):]:read_pin(ROOT,ref) for ref in stage['artifacts']}
 need(all(ref['path'].startswith(prefix) for ref in stage['artifacts']),'Wrong staged path')
 all_pins(ROOT,stage,overlay)
 raw=(ROOT/(BASE+'events.jsonl')).read_bytes()
 event=decode(read_pin(ROOT,stage['event']))
 need(raw==encode(event),'Opening event and suffix disagree')
 need(event['sequence']==6078 and event['event']=='change' and event['mathematical_execution_claimed'] is False,
      'Opening change must remain a question-set refinement')
 canonical,cache,before=load_canonical()
 with root_lock(ROOT) as lock:
  current=LedgerSnapshot(ROOT)
  need(current.manifest_ref==stage['baseline_manifest'],'Opening already installed or canonical prefix changed')
  proposed=prepare_append(current,raw)
  need(proposed.manifest_ref==stage['proposed_manifest'],'Reconstructed opening append differs')
  need(proposed.outputs==overlay,'Staged opening outputs differ')
  receipt=check(ROOT,decode(read_pin(ROOT,stage['scope'])),proposed.snapshot,'opening',canonical=canonical)
  need(receipt['status']=='PASS' and cache.trail(cache.CHECKER)==before,'Opening gate or immutable checker failed')
  need(pin(stage_path)==stage_pin,'Stage changed during review')
  if not do_install:
   proposed.snapshot.finish()
   return dict(status='ROOT-OPENING-INSTALLATION-READY',events=6078,feedback_subquestions=35,
               new_parent_registrations=0,new_mathematical_attempts=0,installed_events=0,automatic_promotions=0)
  result=install(proposed,lock)
 output=dict(schema='Theory442FeedbackOpeningInstallation-v1',status=result['status'],adjudicated_by='root',
             stage=stage_pin,scope=stage['scope'],installation=result,events=6078,
             feedback_subquestions=35,new_parent_registrations=0,new_mathematical_attempts=0,
             automatic_promotions=0)
 target=ROOT/(BASE+'root-installation-v1.json')
 with target.open('xb') as stream:stream.write(encode(output))
 return output

if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--install',action='store_true',help='Root only, after reviewing exact staged opening')
 args=parser.parse_args()
 try:print(json.dumps(run(args.install),indent=2))
 except (ValueError,KeyError,TypeError,OSError) as error:parser.exit(2,str(error)+'\n')
