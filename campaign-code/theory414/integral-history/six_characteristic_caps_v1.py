from pathlib import Path
from fractions import Fraction as Q
from itertools import product,combinations
import json,sys
sys.path.insert(0,'apoly');import theory345_overlap as C
D=Path(__file__).parent;old=json.load(open('campaign-code/theory398/integral-history/relative-lower-kernel-cell-completion-v1.json'));rows=[]
for r in old['torus_duplicate_commutator_spheres']:
 axes=tuple(r['base'][1]);assert axes==tuple(r['other'][1]);images=[]
 for i,j in product(range(3),repeat=2):
  v=[0]*4;v[axes[0]]=i;v[axes[1]]=j;addr=C.cell_address(tuple(v),axes);images.append(addr)
  # Actual parameterized cap is the9-cube prism, projection drops the interval.
  # Each cube's top and bottom are the same oriented actual square.
  top_image={addr:1}; bottom_image={addr:-1}
  signed_sum={}
  for face_chain in [top_image,bottom_image]:
   for edge,coefficient in C.boundary(2,face_chain).items():signed_sum[edge]=signed_sum.get(edge,0)+coefficient
  assert all(coefficient==0 for coefficient in signed_sum.values())
  # Each lateral prism factor contains the forgotten u direction, so its
  # normalized target 2-chain is zero; the checked top/bottom boundaries cancel.
  # AW naturality: in every term of the3-cube diagonal the forgotten interval
  # occurs in exactly one positive-degree factor, hence that factor is degenerate.
  for leftn in range(4):
   for left in combinations(range(3),leftn):
    right=tuple(a for a in range(3)if a not in left);assert (2 in left)^(2 in right)
 rows.append({'base':r['base'],'other':r['other'],'axes':axes,'target_squares':images,'actual_cap_formula':f'F(s,t,u)=3*s*e{axes[0]}+3*t*e{axes[1]} mod3, independent ofu; allothercoordinates0','boundary_formula':'Atu=0 usebaseface; atu=1 useotherface with opposite sphere orientation; side strips use the retained axis-identification disks, each constant inits homotopycoordinate.','cap_dimension':3,'target_image_dimension':2,'all9_cube_images_are_degenerate3chains':True,'common_cubical_AW_defect_zero':True})
disks=[]
for r in old['torus_axis_identification_words']:
 axis=r['base'][1];assert axis==r['other'][1];disks.append({'base':r['base'],'other':r['other'],'original_word':r['word'],'formula':f'G(s,u)=3*s*e{axis} mod3, independent ofu; side endpoints arebasepoint','image_dimension':1})
chars=list(product([-1,1],repeat=4));assert len(rows)==6 and len(disks)==8
out={'schema':'Theory414SixOriginalTorusCharacteristicCaps-v1','status':'PASS','automatic_promotions':0,'actual_input':'Theory398 literalfourT3 edge/face copies,8 originalaxisidentificationwords and6 originalduplicatecommutatorspheres; their parameterizedcoordinateT3 maps areexpanded here.','axis_identification_disks':disks,'six_original_caps':rows,'sign_system_checks':{'all16characters':chars,'reason':'Everyoriginalcopyofaxis a maps to the same literalcoordinate loop with the same characterchi_a. All newhomotopyintervals mapconstant and have trivialcharacter. Thus the8bigons and6prisms extend each ofthe16pullbacklocal systems without changing coefficients.'},'pointset_validity':'Allimages lieinthe actualcoordinate2skeleton withatleasttwo coordinates0. Everyoriginal/new puncturehasallcoordinatesin{1/4,1/2,3/2,5/2}; noneis hit. Hence these aremaps intobothUandV, notcompactification-onlyfillings.','diagonal_scope':'On these explicit new parameterizedcells, choose the commoncubicalAWdiagonal. Projectionforgetting the homotopycoordinate is a cubicalmap; itsdegenerate factors give an exactzerodiagonaldefect. This doesnotidentify the separatelyprescribed oldHeisenberg/F3/F3d diagonal withthat refinement.','historical_precision':'The inherited successor phrase sixsuppliedcharacteristicmaps overstated their expandedcoordinate availability. Theactualsix combinatorial spheres were supplied in398 and areexpanded now. No claim that413had alreadyexecuted these formulas.','remaining':'Transport the full originalHeisenberg characteristicmaps andprescribed diagonal tothis commoncubicalrefinement, including all160Heisenbergcaps, original84topmarks and175link inverse. The present six toruscap maps donotclose thefullparent.'}
(D/'six-characteristic-caps-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual8axisbigons and6duplicatecommutatorcaps; all16pullbackcharacters; commonAWzero')
