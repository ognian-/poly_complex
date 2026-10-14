from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;root=Path('campaign-code/theory405/root/marking')
def read(p):return json.load(open(p))
def ref(p):
 b=Path(p).read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
p=read(root/'original-correspondence-period-bound-v1.json');q=read(root/'original-second-symmetry-v1.json');old=read('campaign-code/theory396/geometry/k3-vanishing-cycles-v1.json');claimed=read(root/'correspondence-integral-images-v1.json')
M=matrix(ZZ,p['C_original_four_by_sixteen']);D0=matrix(ZZ,p['C_transpose_original_sixteen_by_four']);T=matrix(ZZ,q['original16_transcendental_integral_basis']);K=matrix(ZZ,old['actual_complement_basis_in_Pham_cycles']);N=K*matrix(ZZ,old['intersection_Gram'])*K.T;S=matrix(ZZ,p['W_Gram'])
assert D0==N.inverse()*M.T*S and M*D0==12*identity_matrix(ZZ,4)
U=T.T.solve_right(D0);assert all(x in ZZ for x in U.list());U=matrix(ZZ,U);assert U==matrix(ZZ,p['C_transpose_image_T_coordinates'])
first=[int(abs(a))for a in M.smith_form()[0].diagonal()];second=[int(abs(a))for a in (M*T.T).smith_form()[0].diagonal()];third=[int(abs(a))for a in U.smith_form()[0].diagonal()]
assert first==claimed['C_from_originalK_Smith']==[1,3,3,3];assert second==claimed['C_from_primitiveT_Smith']==[4,12,12,12];assert third==claimed['C_transpose_image_in_T_Smith']==[1,1,1,3]
assert prod(first)==claimed['C_originalK_image_index']==27 and prod(second)==claimed['C_primitiveT_image_index']==6912 and prod(third)==claimed['C_transpose_image_in_T_index']==3
image=matrix(ZZ,claimed['C_originalK_image_basis']);assert image.column_module()==M.column_module()
out={'schema':'Theory405IndependentCorrespondenceIntegralImageReview-v1','status':'PASS','inputs':[ref(root/n)for n in['original-correspondence-period-bound-v1.json','original-second-symmetry-v1.json','correspondence-integral-images-v1.json']],'C_originalK_Smith':first,'C_originalK_index':27,'C_primitiveT_Smith':second,'C_primitiveT_index':6912,'Ct_in_T_Smith':third,'Ct_in_T_index':3,'adjoint_and_C_Ct_12_identity':True,'saved_image_basis_convention':'columns','guard':'Exact lattice consequences of the supplied M,D,T matrices. This check does not duplicate the separate geometric/period-basis adjudication or establish full compact NS gluing or ordered divisor equations.','automatic_promotions':0}
(D/'correspondence-image-review-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS Smith images 1,3,3,3 / 4,12,12,12 / 1,1,1,3; indices 27,6912,3')
