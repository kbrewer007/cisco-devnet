#ex7-17_isinstance_fucntion.py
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

if device_facts['interface_list'] is None:
    print('interface_list has no data(None)')
if isinstance(device_facts['interface_list'],list):
    print('interface_list is a list')
elif isinstance(device_facts['interface_list'],dict):
    print('interface_list is a dictionary')
elif isinstance(device_facts['interface_list'] is float):
    print('interface_list is a float')
elif isinstance(device_facts['interface_list'] is int):
    print('interface_list is an interger')
elif isinstance(device_facts['interface_list'] is bool):
    print('interface_list is a boolean')
elif isinstance(device_facts['interface_list'] is str):
    print('interface_list is a string')
else:
    print('Unknown data type')

device.close()
