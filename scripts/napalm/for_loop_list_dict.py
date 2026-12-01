#ex7-29_for_loop_list_dict.py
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

device_arp=device.get_arp_table()

print('\nOutput: pprint(device_arp)')
pprint(device_arp)

print('\nEntries in the ARP Table:')

for entry in device_arp:
    print('\nNew Arp Entry')

    for key,value in entry.items():
        print(f'  {key}:{value}')
device.close()
