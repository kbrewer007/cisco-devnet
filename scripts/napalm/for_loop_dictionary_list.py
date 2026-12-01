#ex7-20_fpr_loop_dictionary_list.py
import napalm
from pprint import pprint

driver=napalm.get_network_driver('ios')

device=driver(
    hostname='192.168.100.10',
    username='cisco',
    password='cisco',
    optional_args={'secret':'cisco'}
)

device.open()

device_facts=device.get_facts()

print('\nKey-Value pairs in the get_facts() dictionary:')

for key, value in device_facts.items():
    if isinstance(value,list):
        print(f'{key}:')
        for item in value:
            print(f' -{item}')

    else:print(f'{key}:{value}')

device.close()

