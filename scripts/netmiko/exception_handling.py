#ex4-18_exceptions.py
import netmiko

device_list=['192.168.100.10', '192.168.100.110', '192.168.100.12']

for device in device_list:
    try:
        connection=netmiko.ConnectHandler(
                   ip=device,
                   device_type='cisco_ios',
                   username='cisco',
                   password='cisco',
                   secret='cisco'
        )

        print("\nInterface information for:", device,"\n")
        print(connection.send_command('show ip interface brief'))

        connection.disconnect()



    except netmiko.exceptions.NetmikoTimeoutException:
        print('\nTimeout occurred to',device)
        print('''Common causes of this problem are:
        1. Incorrect hostname of IP address.
        2. Wrong TCP port.
        3.Intermidiate firewall blocking access.''')
        print('\n')

    except netmiko.exceptions.NetmikoAuthenticationException:
        print('\nAuthentication error', device)
        print('''Common causes of this problem are:
        1. Invalid usernam and password
        2. Incorrect SSH-key file
        3. Connecting to the wrong device''')

    except netmiko.exceptions.ReadTimeout:
        print('\nread timeout. Pattern not detecte', device)
        print('''Common causes of this problem are:
        1. Missing or incorrect secret password in ConnectHandler()
        2. Adjust the reges pattern ito better identify the terminating
        string. Note, in many situations the pattern is
        automatically based on the network device's prompt.
        3. Increase the read_timeout to a larger value.''')
        print('\n')

    except Exception as e:
        print("An Errot occurred:", str(e))







