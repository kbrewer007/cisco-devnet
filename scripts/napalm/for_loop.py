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

print("interface_list:")
for interface in device_facts['interface_list']:
    print("-",interface)
