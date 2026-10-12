from pathlib import Path
import json,gzip,sys,runpy
from sage.all import matrix,vector,ZZ
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent;P=R/'campaign-code/theory392/integral-history';sys.path.insert(0,str(R/'apoly'));import theory348_integral as C
out={'schema':'Theory392IndependentHigherNativeReview-v1','automatic_promotions':0}
x=json.load(open(P/'degree7-integral-marked-comparison-v2.json'));K=matrix(ZZ,x['K7']);A=matrix(ZZ,x['A7']);prod=matrix(ZZ,x['products_in_K7']);assert A*K.transpose()==0
Dp=prod.smith_form()[0];assert len([d for d in Dp.diagonal()if d])==69 and all(abs(d)==1 for d in Dp.diagonal()if d)
Dk,U,V=K.smith_form();assert all(abs(d)==1 for d in Dk.diagonal());e=vector(ZZ,[1]+[0]*68);y=vector(ZZ,K.ncols());ue=U*e
for i in range(69):y[i]=ue[i]//Dk[i,i]
g=V*y;assert K*g==e
out['degree7']={'kernel_rank':69,'product_lattice_unit_factors':69,'integral_extension_of_first_basis_functional':list(map(int,g)),'chain_nullhomotopy':'h on F_rel is this integral functional times primitive target z; h inclusion equals the proposed chain map. Induced H3 is zero.'}
# Direct checking of the new six-term degree4 filler against every actual face.
s=(R/'campaign-code/theory386/integral-history/weight11_full_image_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('t0=time.monotonic()')],ns);sub,add,var,f3,sg,G3=[ns[k]for k in ['sub','add','var','f3','sg','G3']]
faces=[]
for k in range(5):
 m={}
 for i in range(4):
  for g0 in G3:m[f's{i}_{g0}']=sub(f3[k][g0],sg[i-1])if k<i else (var(g0) if k==i or k==i+1 else sub(f3[k-1][g0],sg[i]))
 faces.append(m)
h=json.load(gzip.open(P/'normalized-degree4-comparison-v1.json.gz','rt'));H={tuple(w):int(c)for w,c in h['filler']};target={tuple(w):int(c)for w,c in json.load(gzip.open(P/'two-independent-fillings-v1.json.gz','rt'))['difference']}
assert sub(H,faces[0])==target and all(not sub(H,faces[k])for k in range(1,5));bad=dict(H);word=next(iter(bad));bad[word]=-bad[word];assert sub(bad,faces[0])!=target or any(sub(bad,f)for f in faces[1:])
out['normalized_degree4']={'filler_terms':len(H),'boundary_terms':len(target),'d0_matches_complete_difference':True,'d1_through_d4_zero':True,'one_sign_flip_rejected':True,'not_a_spherical_map_assertion':True}
# Inspect every new stored native connector edge with the actual instruction table.
r=json.load(gzip.open(P/'native-three-connector-v1.json.gz','rt'));S=runpy.run_path(str(R/'campaign-code/theory390/integral-history/native_tag_service_v1.py'));EMPTY=S['EMPTY']
def decode(d):return ({int(i):tuple(v)for i,v in d['tape']},int(d['head']),d['control'])
counts=[]
for path in r['full_first_macro_paths']:
 for left,right in zip(path,path[1:]):
  tape,head,control=decode(left);rule,nc,w,delta=S['transition'](control,tape.get(head,EMPTY));tape[head]=w;tape={i:v for i,v in tape.items()if v!=EMPTY};assert (tape,head+delta,nc)==decode(right)
 counts.append(len(path)-1)
assert sum(counts)==r['connector']['edge_count']==1288 and counts[0]*counts[1]==r['two_cell']['square_count']==394000
out['native_connector']={'first_macro_edge_counts':counts,'all_actual_instruction_edges_checked':True,'connector_edges':sum(counts),'product_squares':counts[0]*counts[1],'primitive_one_machine_two_cell':False}
(D/'higher-native-independent-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v if k!='degree7' else {a:b for a,b in v.items()if a!='integral_extension_of_first_basis_functional'}for k,v in out.items()},indent=2))
