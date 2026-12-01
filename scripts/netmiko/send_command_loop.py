#ex4-7_send_command_loop.py
import netmiko

device_list=['172.23.188.30', '172.23.182.195']

for device in device_list:
    connection=netmiko.ConnectHandler(
                                  ip=device,
                                  device_type='cisco_ios',
                                  username='cisco',
                                  password='cisco',
                                  secret='cisco'
)

    print("\nIPv4 routing table for router with the IP address:", device,"\n")

    print(connection.send_command('show ip route'))

    connection.disconnect()

print('all devices processed')




