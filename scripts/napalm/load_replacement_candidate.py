#ex8-8_load_replacement_candidate.py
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

full_replacement_config='''
#### CONFIG GOES HERE###
'''

device.load_replace_candidate(config=full_replacement_config)

print('\nStaged differences:')
print(device.compare_config())

user_input=input('\nDo you want to commit this full configuration replacement? (yes/no):')

if user_input.lower()=='yes':
    device.commit_config()
    print('\nNew configuration committed.')

else:
    device.discard_config()
    print('\nConfigurations changes discarded.')

device.close()

