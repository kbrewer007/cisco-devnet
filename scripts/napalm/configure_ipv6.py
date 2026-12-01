#ex8-1_configure_ipv6.py
import napalm
from pprint import pprint

driver=napalm.get_network_driver('ios')

device=driver(
    hostname='192.168.100.13',
    username='admin',
    password='cisco',
    optional_args={'secret':'cisco'}
)

device.open()

print('\nBefore Changes')
pprint(device.get_interfaces_ip())

ipv6_config='''

ipv6 unicast-routing

interface GigabitEthernet1
ipv6 address 2001:db8:c0de:1::1/64
ipv6 address fe80::1 link-local
exit

interface GigabitEthernet2
ipv6 address 2001:db8:c0de:2::1/64
ipv6 address fe80::1 link-local
exit

'''

device.load_merge_candidate(config=ipv6_config)

print('\nStaged changes:')
print(device.compare_config())

user_input=input("\nDo you want to commit these changes?(yes/no):")

if user_input.lower()=='yes':
    device.commit_config()
    print('\nChanges committed.')
else:
    device.discard_config()
    print('n\nChanges discarded')

print('\nAfter changes:')
pprint(device.get_interfaces_ip())

print('\nSaving running-config to starup-config.')

try:
    device.save_config()
    print('\nUsing Napalm save.config()')
    print('\nConfiguration saved to startup-config')
except AttributeError:
    print('\nUsing IOS copy running-config startup-config')
    output=device.cli(['copy running-config startup-config'])
    print(output['copy running-config startup-config'])
    print('\nConfiguration saved to startup-config.')

device.close()
