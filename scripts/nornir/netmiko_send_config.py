#ex10-7_nornir_netmiko_send_config.py
from nornir import InitNornir
from nornir_netmiko.tasks import netmiko_send_config

nr=InitNornir(config_file='config.yaml')

commands_list=[
    'ipv6 unicast-routing',
    'ipv6 cef'
]

result=nr.run(task=netmiko_send_config, config_commands=commands_list)

for host, multi_result in result.items():
    print(f' \n\n------{host}------')
    print(multi_result[0].result)

