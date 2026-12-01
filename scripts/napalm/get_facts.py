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

print("\nPrint results from get_facts() using pprint(device.get_facts():")
print("-"*61)

pprint(device.get_facts())

device_facts=device.get_facts()

print("\nPrint key-value pairs individually using devices_facts['key']:")
print("-"*61)
print("fqdn:", device_facts['fqdn'])
print("hostname", device_facts['hostname'])
print("interface_list:", device_facts['interface_list'])
print("model:", device_facts['model'])
print("os_version:", device_facts['os_version'])
print("serial_number:", device_facts['serial_number'])
print("uptime:", device_facts['uptime'])
print("vendor:", device_facts['vendor'])

device.close()
