"""Semantic qualifications over frozen analytic services; no global installation."""
from pathlib import Path
import sys,runpy,json,argparse
P=Path(__file__).resolve().parent;SRC=P.parent/'analytic';sys.path.insert(0,str(SRC))
MODULES={'correlated':'correlated_source_v1.py','contact':'contact_window_v1.py','interval':'interval_lowering_v1.py'}
def run(service,d):
 if service not in MODULES:raise ValueError('unknown qualified service')
 o=runpy.run_path(str(SRC/MODULES[service]))['run'](d)
 if service=='correlated':
  o.pop('independent_Gamma_stationary_state_rejected',None)
  o.update(density_authority='normalized pullback volume and local symmetrizing density on stopped-open-chart',stopped_chart_stationary_probability_claim=False,reflecting_stationarity='conditional on a supplied conservative reflecting realization/domain',independent_Gamma_local_reversible_density_rejected=True,original_global_state_or_Psi_port_constructed=False)
 elif service=='contact':
  o.pop('original_fixed_spectral_set_mass',None);old=o.pop('Robin_identity_domain_accepted',None)
  o.update(original_fixed_spectral_set_mass_limit=0,finite_delta_fixed_set_mass_claim=False,Robin_constant_unit_obstruction_absent=old,Robin_identity_domain_map_proved=False)
 elif service=='interval':
  engine=o['local_typed_engine'];o.update(checker_budget_scope='local_typed_engine search only',direct_comparison_budget_scope='separate full prepare/Beta/reciprocal evaluation and historical comparator, outside engine checker_budget',engine_success_only=engine.get('status')=='constructed',direct_comparison_counts_as_engine_success=False,arithmetic_budget_scope='request budget checks actual final arithmetic-node count; prospective guard20*n+100',global_native_rule_mutations=0)
 o.update(qualification_adapter='Theory388ReviewedServiceSemantics-v1',automatic_promotions=0,native_ports=0);return o
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--service',required=True,choices=MODULES);p.add_argument('--input',required=True);a=p.parse_args()
 try:o=run(a.service,json.load(open(a.input)));code=0
 except (ValueError,TypeError,KeyError,ZeroDivisionError)as e:o={'status':'rejected','reason':str(e),'automatic_promotions':0};code=2
 print(json.dumps(o,indent=2));sys.exit(code)
