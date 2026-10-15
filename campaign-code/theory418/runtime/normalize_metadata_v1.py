"""Metadata-only path projection. Never rewrites evidence or changes its digest."""
from pathlib import Path
from hashlib import sha256
import json,gzip,argparse
ROOT=Path(__file__).resolve().parents[3]

def normalize(value,changes=None,pointer=''):
 if changes is None:changes=[]
 if type(value)is list:return [normalize(v,changes,pointer+'/'+str(i))for i,v in enumerate(value)]
 if type(value)is not dict:return value
 out={k:normalize(v,changes,pointer+'/'+k)for k,v in value.items()}
 if {'path','bytes','sha256'}<=value.keys()and type(value['path'])is str:
  rawpath=Path(value['path']);p=(rawpath if rawpath.is_absolute()else ROOT/rawpath).resolve()
  raw=p.read_bytes()
  if len(raw)!=value['bytes']or sha256(raw).hexdigest()!=value['sha256']:raise ValueError('changed pinned metadata dependency '+value['path'])
  if p.is_relative_to(ROOT):
   spelling=str(p.relative_to(ROOT));out['path']=spelling
   if spelling!=value['path']:changes.append(dict(pointer=pointer+'/path',before=value['path'],after=spelling,bytes_unchanged=True,sha256_unchanged=True))
  # External pinned source/mirror paths retain their original provenance spelling.
 return out

def main():
 ap=argparse.ArgumentParser();ap.add_argument('input');ap.add_argument('output');a=ap.parse_args();p=Path(a.input);raw=p.read_bytes();obj=json.loads(gzip.decompress(raw)if p.suffix=='.gz'else raw);changes=[];out=normalize(obj,changes);q=Path(a.output).resolve()
 if not q.is_relative_to(ROOT/'campaign-code/theory418/runtime'):raise ValueError('projection output must remain under owned runtime directory')
 q.parent.mkdir(parents=True,exist_ok=True);q.write_text(json.dumps(dict(schema='Theory418MetadataProjection-v1',original=dict(path=str(p.resolve().relative_to(ROOT)),bytes=len(raw),sha256=sha256(raw).hexdigest()),projection=out,changes=changes,mathematics_changed=False,sealed_source_rewritten=False,automatic_promotions=0),indent=2)+'\n')
 if p.read_bytes()!=raw:raise ValueError('source changed during projection')
 print(json.dumps(dict(status='PASS',normalized_paths=len(changes),output=str(q.relative_to(ROOT)))))
if __name__=='__main__':main()
