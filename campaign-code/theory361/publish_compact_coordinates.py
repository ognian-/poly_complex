"""Typed append-only exact compact geometry coordinates, with marking guards."""
import json
from pathlib import Path
from hashlib import sha256
from atlas_delta_adapter import canonical,digest_value
R=Path(__file__).resolve().parents[2]
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
def write(p,d):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists();q.write_text(json.dumps(d,sort_keys=True,indent=2)+'\n')
parent='theory361-coordinate-delta.json';pc=read(parent);proof='theory361-compact-adjudication.md';rows=[]
for slug,carrier,values,labels in [('cm-resolution','actualE3resolvedFermatMorph',[9,27,54,3],['genericdegree','ellipticbasecurves','doublepoints','orderedblowuprounds']),('cone-pairing','actualrank2compactCylinderChosenH1Basis',[[0,-2],[2,0]],['alpha','beta']),('cone-saturation','actualsingleConeImage',[30,-3,-2,2,4,1,2],['conefamilies','exceptionalsectiondegree','normalfibredegree','imagerank','Gramdet','possibleindex1','possibleindex2'])]:
 typed=dict(carrier=carrier,coefficient='Z',coordinate_type='exactcompact-'+slug,values=values,axes=[dict(labels=labels)] if not isinstance(values[0],list) else [dict(labels=labels),dict(labels=labels)],receiver_scope='Actual declared compact geometry with complex orientation; not native marked10/84coordinate matrix, not all-cone span or affine lift.')
 shape=[len(values)]+([len(values[0])]if isinstance(values[0],list) else []);row=dict(schema='Theory361Coordinate-v1',id='coord-t361-'+slug,**typed,shape=shape,exact=True,observer=typed['coordinate_type'],guards=['standardprojective/Gysin/blowup/PDpremises explicit','actualFermatcompacttarget notcubic329/KS','individual3-saturation only, notintegralprimitive orsum','chosenH1basisorientation; nativeGL10marking remainsmissing'],authority='root-adjudicated written receiver-local exact coordinate under explicit foundational premises',provenance={**pin(proof),'adjudication':pin(proof)},automatic_promotions=0,raw_value_hash=digest_value(values),shape_hash=digest_value(shape),typed_value_hash=digest_value(typed));row['semantic_hash']=digest_value(row);rows.append(row)
p='theory361-compact-coordinate-delta.jsonl';q=R/p;assert not q.exists();raw=''.join(canonical(r)+'\n'for r in rows).encode();q.write_bytes(raw);m=dict(schema='Theory361CoordinateDelta-v2',parent_manifest=pin(parent),parent_delta=pc['jsonl'],parent_delta_sha256=pin(pc['jsonl'])['sha256'],parent_count=pc['target_count'],new_count=3,target_count=pc['target_count']+3,jsonl=p,jsonl_sha256=sha256(raw).hexdigest(),records=rows,main_adjudicated=True,automatic_promotions=0);m['digest']=digest_value(m);write('theory361-compact-coordinate-delta.json',m);print('PASS3typedcompactcoordinates',m['target_count'])
