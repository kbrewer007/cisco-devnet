#ex3-1_send_command_show.py
import netmiko

connection = netmiko.ConnectHandler(ip='172.23.188.30',
                                       device_type='cisco_ios',
                                       username='cisco',
                                       password='cisco',)

print(connection.send_command('show ip interface brief'))

connection.disconnect
