#ex8-11_get_config.py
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

configs=device.get_config()

print("\nRunning Config:")
print(configs["running"])

if "startup" in configs:
    print("\nStartup Config:")
    print(configs["startup"])
else:
    print("\nStartup config not available on this platform")

device.close()
