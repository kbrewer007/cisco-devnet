#7-8_using_for_loop_keys.py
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

print('\nKeys in the dictionary:')
print(device_facts.keys())

print('\nKeys in the dictionary using a for loop:')
for key in device_facts.keys():
    print(f'key:{key}')

print('\nValues in the dictionary:')
print(device_facts.values())

print('\nValues in the dictionary using for loop:')
for value in device_facts.values():
    print(f'Value:{value}')

print('\nKey-Value pairs in the dictionary:')
print(device_facts.items())

print ('\nKey-Value pairs using for loop:')
for item in device_facts.items():
      print(f'{key}:{value}')

device.close()
