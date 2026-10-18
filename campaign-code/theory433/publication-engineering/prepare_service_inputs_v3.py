"""Disabled Theory433 service adapter; exact432 baseline is a pinned reference."""
from campaign_config_v1 import require_calibrated

def prepare(version,analytic_contract_path=None,dependency_completion_path=None):
 require_calibrated()
 raise ValueError('Actual frozen Theory433 service schemas, dependencies, budgets and wrappers must be adapted and independently reviewed before preparation; the exact432 reference is not a433 contract.')

if __name__=='__main__':
 import argparse
 p=argparse.ArgumentParser();p.add_argument('--version',type=int,required=True);p.add_argument('--analytic-contracts');p.add_argument('--dependency-completion');a=p.parse_args()
 prepare(a.version,a.analytic_contracts,a.dependency_completion)
