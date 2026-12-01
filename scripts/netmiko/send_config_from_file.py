#ex3-10_send_config_from_file.py
import netmiko

connection=netmiko.ConnectHandler(ip= '172.23.188.30',
                                  device_type='cisco_ios',
                                  username='cisco',
                                  password='cisco',
                                  secret='cisco')
config_file=('r1_ipv6_update.txt')

connection.enable()

print(connection.send_command('show running-config | begin Ethernet0/2'))

cli_output=connection.send_config_from_file(config_file)


print(cli_output)

print(connection.send_command('show running-config | begin Ethernet0/2'))


connection.disconnect()







