"""Disabled adapter boundary; no Theory432 mathematical request schema is assumed."""
from campaign_config_v1 import require_calibrated

def prepare(version):
 require_calibrated()
 raise ValueError('Actual frozen Theory432 service schemas, budgets and wrappers must be adapted and independently reviewed before preparation.')
