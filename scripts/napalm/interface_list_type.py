#ex7-14_interface_list_type.py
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

if type(device_facts['interface_list'])==list:
        print('interface_list is a list')
elif type(device_facts['interface_list'])==dict:
        print('interface_list is a dictionary')
elif type(device_facts['interface_list'])==float:
    print('interface_list is a float')
elif type(device_facts['interface_list'])==int:
    print('interface_list is an interger')
elif type(device_facts['interface_list'])==bool:
    print('interface_list is a boolean')
elif type(device_facts['interface_list'])==str:
    print('interface_list is a string')
else:
    print('Unknown data type')

device.close()
