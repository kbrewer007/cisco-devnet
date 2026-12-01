import napalm
from pprint import pprint

driver=napalm.get_network_driver('ios')

device=driver(
    hostname='192.168.100.10',
    username='admin',
    password='cisco',
    optional_args={'secret':'cisco'}
)

device.open()

print('\nOutput from:device.cli(["show ipv6 interface brief"]')
pprint(device.cli(['show ipv6 interface brief']))

output_v6=device.cli(['show ipv6 interface brief'])

print('\nOutput from: output_v6["show ipv6 interface brief"]')
print(output_v6['show ipv6 interface brief'])

device.close()
