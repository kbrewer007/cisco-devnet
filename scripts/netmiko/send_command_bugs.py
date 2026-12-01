#ex2-18_send_command_expect_bug.py
import netmiko

connection = netmiko.ConnectHandler(ip='172.23.188.30',
                                       device_type='cisco_ios',
                                       username='cisco',
                                       password='cisco',
                                       session_log='mysessionlog.txt')
                                      
                                      

connection.enable()


print(connection.send_command_expect('copy running-config startup-config',
                                     expect_string='Destination filename'))

print('Success!')

connection.disconnect()
