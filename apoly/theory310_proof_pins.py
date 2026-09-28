"""Freeze the transitive code closure of the two native proof producers."""
from theory295_native import dependency_pins
from theory257_adjudication import install,json_data
if __name__=='__main__':
    pins=dependency_pins(['apoly/theory310_residual.py','apoly/theory310_metric.py'])
    install('theory310-proof-dependencies.json',json_data({'schema':'Theory310ProofDependencies-v1','pins':pins,
      'scope':'exact helper-code dependencies of the committed proof producers; data pins remain in their packets',
      'automatic_promotions':0}))
    print('PASS proof helper closure',len(pins))
