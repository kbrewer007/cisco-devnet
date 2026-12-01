#ex3-7_send_config_set_variable.py
import netmiko

connection = netmiko.ConnectHandler(ip='172.23.188.30',
                                       device_type='cisco_ios',
                                       username='cisco',
                                       password='cisco',
                                       secret='cisco')
ipv6_configuration_list=[
    'ipv6 unicast-routing',

    'interface ethernet 0/2',
    'ipv6 address 2001:db8:cafe:1::1/64',
    'ipv6 address fe80::1:1 link-local',
    'exit',

    'interface ethernet 0/3',
    'ipv6 address 2001:db8:cafe:2::1/64',
    'ipv6 address fe80::2:1 link-local',
    'exit'
]
connection.enable()

cli_output=connection.send_config_set(ipv6_configuration_list)

print(cli_output)

print(connection.send_command('show ipv6 interface brief'))

cmd_output=connection.send_command('show ipv6 interface brief')

print(connection.find_prompt(),cmd_output)

connection.disconnect()


