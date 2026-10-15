from pathlib import Path
import json,sys,re
D=Path(__file__).parent;namespace={'__file__':str(D/'corrected_noninteger_mellin_v2.py')};source=(D/'corrected_noninteger_mellin_v2.py').read_text();exec(source[:source.index('rows=[]')],namespace)
def unique(xs):
 d={}
 for k,v in xs:
  if k in d:raise ValueError('duplicate key')
  d[k]=v
 return d
def rational(x):
 if type(x)is not str or len(x)>80 or re.fullmatch(r'(0|[1-9][0-9]*)(/[1-9][0-9]*)?',x)is None:raise ValueError('canonical positive rational string required')
 q=namespace['QQ'](x)
 if str(q)!=x:raise ValueError('canonical reduced rational required')
 return q
try:
 if len(sys.argv)!=2:raise ValueError('one requestfile required')
 p=Path(sys.argv[1])
 if p.stat().st_size>4096:raise ValueError('oversized request')
 z=json.loads(p.read_text(),object_pairs_hook=unique)
 if type(z)is not dict or set(z)!={'schema','receiver','u','shape','offset','absolute_error'}or z['schema']!='Theory418NonintegerMellinRequest-v1'or z['receiver']!='original-k1-r2-Gamma-selected-law':raise ValueError('strict originalreceiver andschema required')
 values=[rational(z[k])for k in ['u','shape','offset','absolute_error']];r=namespace['evaluate'](*values)
 print(json.dumps({'schema':'Theory418NonintegerMellinResponse-v1','status':'PASS','request':z,'result':r,'native_composable':False,'automatic_promotions':0},indent=2))
except (ValueError,TypeError,KeyError,AssertionError)as e:
 print(json.dumps({'status':'REJECT','reason':str(e),'automatic_promotions':0}));sys.exit(2)
