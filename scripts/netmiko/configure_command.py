#ex3-3_send_command_configure.py
import netmiko

connection = netmiko.ConnectHandler(ip='172.23.188.30',
                                       device_type='cisco_ios',
                                       username='cisco',
                                       password='cisco',
                                       secret='cisco')

connection.enable()

connection.config_mode()

connection.send_command('ip route 0.0.0.0 0.0.0.0 172.23.180.234')

connection.exit_config_mode()

print(connection.send_command('show running-config | inc ip route'))

print(connection.send_command('show ip route | beg gateway'))

cmd_output=connection.send_command('show running-config | inc ip route') 

print(connection.find_prompt(), cmd_output) 

connection.disconnect()
                                       
                                      
