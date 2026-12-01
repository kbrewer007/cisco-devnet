#ex2-18_send_command_expect_bug2.py
import netmiko
import time

connection = netmiko.ConnectHandler(ip='172.23.188.30',
                                       device_type='cisco_ios',
                                       username='cisco',
                                       password='cisco',
                                       secret='cisco',
                                       session_log='my_session_log.txt')
                                      
                                      

connection.enable()


print(connection.send_command_expect('copy running-config startup-config',
                                     expect_string='Destination filename',
                                     strip_command=False))

print('Success!')

connection.disconnect()

time.sleep(1)

if connection.session_log:
    connection.session_log.close()
