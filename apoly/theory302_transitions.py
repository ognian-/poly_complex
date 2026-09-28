from theory257_adjudication import ROOT,install,json_data,file_sha
def build():
 rows=[]
 for name,before,after,left,path in [
 ('joined cycles','native fixed cycles','global affine Hilbert chart and Chow-equivalent representatives','compactification and explicit projectors/Gram','theory302-hodge.md'),
 ('metric recovery','exact separated response inverse','conditional interval error transfer','native noisy pole extraction and experimental design','theory302-metric.md'),
 ('conditioning','identifiability only','weak-probe nonuniform inverse bound','strong-data and optimal-probe stability','theory302-metric.md'),
 ('native completion','strict finite word filtration','closed completed F-word subalgebra','filtered K section and solid comparison','theory302-native.md'),
 ('integral and absolute cycles','half-cycle and graph calibration debts','unchanged','native integral or absolute-period producers','theory302-main-integration.md'),
 ('other compatibility lanes','raw staircase and RDIC/continuous higher comparison','unchanged without new native producer','coherent moving comparison and literal chain-family lift','theory302-main-integration.md'),
 ('search','137/143/54 supplied boundary','140/146/54 three guarded services','no automatic binding or learned-gain claim','theory302-search.md')]:
  rows.append({'obligation':name,'before':before,'after':after,'remaining':left,'argument':{'path':path,'sha256':file_sha(ROOT/path)}})
 install('theory302-obligation-transitions.json',json_data({'rows':rows,'global_hard_obligations_discharged':0,'automatic_promotions':0}))
if __name__=='__main__':build()
