"""Explicit frontier transitions, including lanes intentionally not advanced."""
from theory257_adjudication import ROOT,install,json_data,file_sha
def build():
 rows=[]
 for name,before,after,left,path in [
 ('Fermat rational Hodge','partially covered specific fibre','all5881 primitive rational Hodge dimensions have actual cycle producers','all-fibre/global Hodge; numerical divisor coordinates','theory300-hodge.md'),
 ('integral halves and graph calibration','integral cohomology half-cosets; graph normalization debt','unchanged; actual symmetry widened rational cycle receiver','native integral halves and absolute columns','theory300-hodge.md'),
 ('singular metric chart','q0 rejected by regular inverse','complete consistency/sphere classification zero one two native lifts','global source constructibility','theory300-metric.md'),
 ('metric response','one-apex addressed inverse','complete known-model moment fibres and nonisometric isoresponse example','new controlled probes for repeated-height ambiguity','theory300-metric.md'),
 ('native integral product','different-boundary moved graphs','actual boundary correction plus cancellation-safe raw-adapter obstruction','coherent normalized/moved comparison','theory300-native.md'),
 ('higher ideal words','one-parameter second-layer family','all-degree native free submodules and actual free F-subalgebra','whole gr spanning and full right-H action','theory300-native.md'),
 ('right coefficients','first-layer right-K localization','all-layer right-K localization with parity/action formulas','middle denominators and analytic/solid realization','theory300-native.md'),
 ('compatible gauge and Heisenberg comparison','moving projection and continuous finite DGA','unchanged; scope concentrated on new native triggers','literal simplicial/chain/gauge compatibility','theory300-main-integration.md'),
 ('search','131/137/54 literal native counts','134/140/54;3 actual probes,12 hostile rejections,10 guarded charts','no autonomous source binding or learned improvement','theory300-search.md')]:
  rows.append({'obligation':name,'before':before,'after':after,'remaining':left,
   'argument':{'path':path,'sha256':file_sha(ROOT/path)}})
 install('theory300-obligation-transitions.json',json_data({'rows':rows,'global_hard_obligations_discharged':0,'automatic_promotions':0}))
if __name__=='__main__':build()
