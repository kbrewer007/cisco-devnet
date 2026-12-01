#ex3-12_send_config_from_file_path.py
import netmiko
import os

my_directory=os.path.dirname(os.path.abspath('r1_ipv6_update.txt'))

config_file=os.path.join(my_directory, 'r1_ipv6_update.txt')

connection=netmiko.ConnectHandler(ip='172.23.188.30',
                                  device_type='cisco_ios',
                                  username='cisco',
                                  password='cisco',
                                  secret='cisco')

connection.enable()

print(connection.send_command('show running-config | section Ethernet'))

cli_output=connection.send_config_from_file(config_file)

print(cli_output)

print(connection.send_command('show running-config | section Ethernet'))

connection.disconnect()
