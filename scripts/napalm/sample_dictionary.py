import napalm
from pprint import pprint

driver=napalm.get_network_driver('ios')

device=driver(
    hostname='192.168.100.10',
    username='cisco',
    password='cisco',
    optional_args={'secret':'cisco'})

device.open()

print('\nSingle Dictionary:')

print('\nget_facts()')
print('-'*11)
pprint(device.get_facts())

print('\nget_environment()')
print('-'*17)
#pprint(device.get_environment()) #does not work  


print('\nDictionary of Dictionaries')

print('\nget_interfaces()')
print('-'*16)
pprint(device.get_interfaces())

print('\nget_interfaces_ip()')
print('-'*19)
pprint(device.get_interfaces_ip())

print('\nList of Dictionaries')

print('\nget_arp_table()')
print('-'*15)
pprint(device.get_arp_table())

device.close()
