#ex9-1_nornir_inventory_check.py
from nornir import InitNornir

nr=InitNornir(config_file='config.yaml')

for name, host in nr.inventory.hosts.items():
    print(f'Host: {name}')
    print(f'  Hostname (IP/DNS): {host.hostname}')
    print(f'  Platform: {host.platform}')
    print(f'  Username: {host.username}')
    print('-' * 40)
