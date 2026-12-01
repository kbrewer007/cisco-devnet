#ex4-11_connection_parameters_dictionaries.py
import netmiko

router01={
    'ip':'192.168.100.10',
    'device_type':'cisco_ios',
    'username':'cisco',
    'password':'cisco',
    'secret': 'cisco'
}

router02={
    'ip':'192.168.100.11',
    'device_type':'cisco_ios',
    'username':'cisco',
    'password':'cisco',
    'secret': 'cisco'
}

devices=[router01,router02,]

print('\n')

for device in devices:
    connection=netmiko.ConnectHandler(**device)

    print("Device IP Address:", device['ip'])

    print('-'*35)

    output=connection.send_command('show ip interface brief')

    print(output)

    print('\n')

    connection.disconnect()

