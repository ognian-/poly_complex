"""Append corrected AC evidence; never overwrite earlier development receipts."""
from theory257_adjudication import install,json_data
from theory267_ac_experiment import build

if __name__=='__main__':
    packet=build()
    packet['schema']='Theory267ACNative-v3'
    packet['retained_predecessors']=['theory267-ac.json','theory267-ac-v2.json']
    packet['partial_record_revision']='Accepted moves, state and costs now stay coherent on failed caps; a paid rejected atom is separate. Named-quota interruptions retain checked acquisition steps. Successful certificates and frozen quotas are unchanged.'
    install('theory267-ac-v3.json',json_data(packet))
    print(packet['evaluation']['successes'])
