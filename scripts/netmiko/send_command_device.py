#ex4-1_send_command_device.py
import netmiko

device='<device ip>'

connection=netmiko.ConnectHandler(ip=device,
                                  device_type='cisco_ios',
                                  username='cisco',
                                  password='cisco',
                                  secret='cisco')

print(connection.send_command('show ip interface brief'))

connection.disconnect()
