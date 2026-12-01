#ex4-9_for_loop_ipv6.py
import netmiko

r1_ipv6_addressing=[
    'ipv6 unicast-routing',
    'interface eth0/0',
    'ipv6 address 2001:db8:c0de:1::1/64',
    'ipv6 address fe80::1:1 link-local',
    'exit',

    'interface eth0/1',
    'ipv6 address 2001:db8:c0de:2::1/64',
    'ipv6 address fe80::1:2 link-local',
    'exit'
]

r2_ipv6_addressing=[
    'ipv6 unicast-routing',
    'interface eth0/0',
    'ipv6 address 2001:c0de:3::1/64',
    'ipv6 address fe80::2:1 link-local',
    'exit',

    'interface eth0/1',
    'ipv6 address 2001:c0de:2::2/64',
    'ipv6 address fe80::2:2 link-local',
    'exit'
]

device_list=['172.23.50.37', '172.23.58.164']

for device in device_list:
    connection=netmiko.ConnectHandler(
                                      ip=device,
                                      device_type='cisco_ios',
                                      username='cisco',
                                      password='cisco',
                                      secret='cisco'

)

    connection.enable()

    if device=='172.23.50.37':
        print("\Configuring device:",device)
        connection.send_config_set(r1_ipv6_addressing)
        print(connection.send_command('show ipv6 interface brief'))

    elif device=='172.23.58.164':
        print("\Configuring device:",device)
        connection.send_config_set(r2_ipv6_addressing)
        print(connection.send_command('show ipv6 interface brief'))

    connection.disconnect()
