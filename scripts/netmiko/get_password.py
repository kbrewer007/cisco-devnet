#ex4-16_get_pa
import netmiko
from getpass import getpass

username_entered=input('enter username:')
password_entered=getpass('enter password:')
secret_entered=getpass('enter secret:')

device_list=['192.168.100.10', '192.168.100.11', '192.168.100.12']

for device in device_list:
    connection=netmiko.ConnectHandler(
        ip=device,
        device_type='cisco_ios',
        username=username_entered,
        password=password_entered,
        secret=secret_entered
)

    print("\n'show ip interface brief' for:", device, "\n")

    print(connection.send_command('show ip interface brief'))

    connection.disconnect()
