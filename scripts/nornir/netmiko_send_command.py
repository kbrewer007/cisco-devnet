#ex10-1_nornir_netmiko_send_command.py
from nornir import InitNornir
from nornir_netmiko.tasks import netmiko_send_command

nr=InitNornir(config_file='config.yaml')

result=nr.run(
    task=netmiko_send_command,
    command_string='show ip interface brief'
)
for host, multi_result in result.items():
    print(f'\n\n------{host}------')
    print(multi_result[0].result)
