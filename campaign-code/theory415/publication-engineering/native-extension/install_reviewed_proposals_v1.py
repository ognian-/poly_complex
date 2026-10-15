#!/usr/bin/env python3
"""Root-only install of exact independently reviewed new helper revisions."""
from pathlib import Path
from hashlib import sha256
import argparse,json,re
D=Path(__file__).resolve().parent;R=D.parents[3]
MANIFEST=str((D/'installation-manifest-v1.json').relative_to(R))
def need(ok,msg):
 if not ok:raise ValueError(msg)
def pin(path):
 b=(R/path).read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def exact(ref):
 need(type(ref)is dict and set(ref)=={'path','bytes','sha256'},'Exact pin required')
 need(type(ref['path'])is str and not Path(ref['path']).is_absolute() and '..'not in Path(ref['path']).parts,'Contained literal path required')
 need(type(ref['bytes'])is int and ref['bytes']>0 and re.fullmatch('[0-9a-f]{64}',ref['sha256'])is not None,'Malformed pin')
 need(pin(ref['path'])==ref,'Changed input '+ref['path']);return ref
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--adoption',required=True);p.add_argument('--apply',action='store_true');a=p.parse_args()
 need(re.fullmatch(r'campaign-code/theory415/root/publication-native-adapter-adoption-v[1-9][0-9]*\.json',a.adoption)is not None,'Wrong explicit root adoption path')
 ad=json.loads((R/a.adoption).read_bytes())
 need(ad.get('schema')=='Theory415NativePublicationAdapterAdoption-v1' and ad.get('status')=='ADMITTED-PUBLICATION-ADAPTERS' and ad.get('root_adjudicated')is True and ad.get('adjudicated_by')=='root','Explicit root adapter adoption required')
 need(type(ad.get('automatic_promotions'))is int and ad['automatic_promotions']==0 and ad.get('mathematical_authority_changed')is False,'Adapter authority boundary differs')
 need(exact(ad['manifest'])==pin(MANIFEST),'Wrong exact proposal manifest')
 ref=exact(ad['independent_review']);need(re.fullmatch(r'campaign-code/theory415/(?:review-runtime/advisory-review|review-publication/native-adapter-review)-v[1-9][0-9]*\.json',ref['path'])is not None,'Wrong independent adapter review role')
 review=json.loads((R/ref['path']).read_bytes())
 need(review.get('status')=='PASS-ADVISORY' and review.get('root_adjudicated')is False and review.get('independent_of_primary')is True and type(review.get('automatic_promotions'))is int and review['automatic_promotions']==0,'Independent adapter review boundary differs')
 need(review.get('reviewed_adapter_manifest')==ad['manifest'],'Independent review did not inspect these exact adapters')
 manifest=json.loads((R/MANIFEST).read_bytes())
 need(manifest['schema']=='Theory415NativePublicationAdapterProposal-v1' and manifest['root_adjudicated']is False and manifest['automatic_promotions']==0,'Proposal authority boundary differs')
 for ref in manifest['frozen_predecessor_helpers']:exact(ref)
 targets=[]
 for row in manifest['copy_exact_bytes']:
  source=exact(row['source']);sp=Path(source['path']);target=row['target'];expected='campaign-code/theory415/'+sp.parent.name.removeprefix('proposed-')+'/'+sp.name
  need(target==expected and sp.parent.parent==D.relative_to(R) and sp.parent.name in ('proposed-publication-prep','proposed-publication-engineering'),'Unexpected proposal target')
  need(target not in targets,'Duplicate target');targets.append(target)
  need(not(R/target).is_symlink(),'Target symlink forbidden')
  need(not(R/target).exists()or(R/target).read_bytes()==(R/source['path']).read_bytes(),'Existing helper differs: '+target)
 # All source, review, frozen-parent and destination checks finish before copying.
 if a.apply:
  for row in manifest['copy_exact_bytes']:
   target=R/row['target']
   if not target.exists():
    with target.open('xb')as stream:stream.write((R/row['source']['path']).read_bytes())
 print(json.dumps(dict(status='INSTALLED-EXACT-NEW-REVISIONS'if a.apply else'PREVIEW-PASS',targets=targets,mathematical_admission_performed=False,automatic_promotions=0),indent=2))
if __name__=='__main__':main()
