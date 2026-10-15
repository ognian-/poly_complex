#!/usr/bin/env python3
"""Root-only exact policy repair installation; no native mathematical admission."""
from pathlib import Path
from hashlib import sha256
import argparse,json,re
D=Path(__file__).resolve().parent;R=D.parents[4]
PROPOSAL=str((D/'policy-installation-proposal-v1.json').relative_to(R))
def need(ok,msg):
 if not ok:raise ValueError(msg)
def pin(path):
 raw=(R/path).read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def exact(ref):
 need(type(ref)is dict and set(ref)=={'path','bytes','sha256'},'Exact pin required')
 need(type(ref['path'])is str and not Path(ref['path']).is_absolute() and '..'not in Path(ref['path']).parts,'Contained literal path required')
 need(type(ref['bytes'])is int and ref['bytes']>0 and type(ref['sha256'])is str and re.fullmatch('[0-9a-f]{64}',ref['sha256'])is not None,'Malformed pin')
 need(pin(ref['path'])==ref,'Changed input '+ref['path']);return ref

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--adoption',required=True);p.add_argument('--apply',action='store_true');a=p.parse_args()
 need(re.fullmatch(r'campaign-code/theory415/root/native-policy-repair-admission-v[1-9][0-9]*\.json',a.adoption)is not None,'Explicit root repair-admission path required')
 ad=json.loads((R/a.adoption).read_bytes())
 need(ad.get('schema')=='Theory415NativePolicyRepairAdmission-v1'and ad.get('status')=='ADMITTED-NATIVE-POLICY-REPAIR'and ad.get('root_adjudicated')is True and ad.get('adjudicated_by')=='root','Explicit root repair admission required')
 need(type(ad.get('automatic_promotions'))is int and ad['automatic_promotions']==0 and ad.get('native_mathematical_admission_performed')is False,'Repair authority differs')
 need(exact(ad['proposal'])==pin(PROPOSAL),'Wrong exact policy repair proposal')
 reviewref=exact(ad['independent_review']);need(re.fullmatch(r'campaign-code/theory415/review-runtime/advisory-review-v[1-9][0-9]*\.json',reviewref['path'])is not None,'Fresh independent runtime review required')
 review=json.loads((R/reviewref['path']).read_bytes())
 need(review.get('status')=='PASS-ADVISORY'and review.get('root_adjudicated')is False and review.get('independent_of_primary')is True and review.get('automatic_promotions')==0,'Independent review boundary differs')
 need(review.get('reviewed_policy_repair_proposal')==ad['proposal'],'Review does not bind exact policy repair')
 proposal=json.loads((R/PROPOSAL).read_bytes());exact(proposal['previous_installed_path_proposal']);exact(proposal['sealed_predecessor_policy'])
 need(proposal['engine_contract_digest']=='c2d0112a1080a068fec16f567806e445751bebd6209b1c0e2127b45595b2efa3','Fixed engine identity changed')
 targets=[]
 for row in proposal['copy_exact_bytes']:
  exact(row['source']);target=row['target'];need(target in ('apoly/current_atlas_search_415.py','apoly/policy_bound_search_415.py')and target not in targets,'Unexpected target');targets.append(target)
  need(not(R/target).is_symlink(),'Target symlink forbidden')
  if(R/target).exists():need((R/target).read_bytes()==(R/row['source']['path']).read_bytes(),'Existing target differs; separately review replacement before installation')
 if a.apply:
  for row in proposal['copy_exact_bytes']:
   target=R/row['target']
   if not target.exists():
    with target.open('xb')as f:f.write((R/row['source']['path']).read_bytes())
 print(json.dumps(dict(status='INSTALLED-EXACT-POLICY-REPAIR'if a.apply else'PREVIEW-PASS',targets=targets,native_mathematical_admission_performed=False,automatic_promotions=0),indent=2))
if __name__=='__main__':main()
