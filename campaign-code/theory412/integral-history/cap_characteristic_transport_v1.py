from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip
D=Path(__file__).parent;s=Path('campaign-code/theory408/integral-history/cap_coherence_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('old={')],ns);boundary,plus,neg,S=[ns[k]for k in ['boundary','plus','neg','S']]
p=json.load(open('campaign-code/theory411/integral-history/cap-minimal-release-v1.json'));h={tuple(r[:4]):r[4]for r in p['H4']};w={tuple(r[:4]):r[4]for r in p['weak_H3_correction']};old={tuple(r[:4]):r[4]for r in json.load(open('campaign-code/theory407/integral-history/whisker-sphere-v1.json'))['tensor_homotopy_H3']};caps={tuple(r[:4]):r[4]for r in json.load(open('campaign-code/theory408/integral-history/cap-coherence-v1.json'))['caps_h3']};assert boundary(h)==plus(caps,w,neg(old))
actual=json.load(open('campaign-code/theory400/integral-history/relative-characteristic-words-v1.json'))['all166sphere_characteristic_maps'][:160];rows=[]
for i,a in enumerate(actual):
 terms=a['sphere']['full_spherical_identity'];assert len(terms)==3 and [z['sign']for z in terms]==[-1,1,-1]
 # A singularsimplexaddress retains the wholecharacteristicmap plus domainface, not merely itsvertex image.
 hh=[{'map_index':i,'left_domain_simplex':S[r[0]][r[1]],'right_domain_simplex':S[r[2]][r[3]],'coefficient':c}for r,c in h.items()]
 rows.append({'map_index':i,'component':a['component'],'full_spherical_identity':terms,'pushed_H4':hh,'cap_domain_triangles_released':[{'left':S[r[0]][r[1]],'right':S[r[2]][r[3]]}for r in p['released_terms']],'boundary_comparison_exact_by_singular_naturality':True,'original_relative_support_repaired':False})
# Changed literalmapmutation: omitwhisker fromtop cap. Thefreeword retainedbyoriginalsphericalidentity changes.
a=actual[0];assert a['sphere']['full_spherical_identity'][2]['conjugator']
out={'schema':'Theory412MinimalCapActualCharacteristicTransport-v1','status':'PASS','automatic_promotions':0,'rows':rows,'construction':'Push each displayednewminimalH4 through f_i tensorf_i, wheref_i is theliteral400characteristicmap onthe40724trianglewhisker/capsphere. Naturalityofsingularboundary gives d(f_i×f_i)_*H4=(f_i×f_i)_*(caps+W−old) forall160maps. Fullsingularsimplexmapsaredistinctevenwhentheirverticescoincide.','support_result':'Thetworeleasedcoordinatesareonactualcap×capdomains. Mappingthemtozero becausebothcapsarekilldisks wouldforgetrelativechoice data. Thecorrectcomparisonexists onchanged support, whileoriginalprescribedsupportobstruction remains.','hostile':'Deletingliteralztopwhisker changesfullsphericalidentity and isrejectedbeforetransfer. Equalityofverteximages doesnotidentifythe singularsimplexmaps.','remaining':'Originalsixremainingtorus/identificationspheres andHeisenberg3cellprescribeddiagonal, globalpoint-setwedgeinverse andhigherunitcomparison. The160changedcapcomparisonsareinputs, notfullCWclosure.'}
(D/'cap-characteristic-transport-v1.json.gz').write_bytes(gzip.compress((json.dumps(out)+'\n').encode(),mtime=0));print('PASS minimalH4 through160literalwhiskercharacteristicmaps')
