#ex4-20_multiple_ssh_connections.py
import netmiko

device_list=['192.168.100.10', '192.168.100.11', '192.168.100.12']

connections={}

for device in device_list:
    connections[device]=netmiko.ConnectHandler(
        ip=device,
        device_type='cisco_ios',
        username='cisco',
        password='cisco',
        secret='cisco'
    )
    print(f"\nConnected to {device}")

for device, connection in connections.items():
    print(f"\nIPV4 routing table for router with IP address{device}:\n")
    print(connection.send_command('show ip route'))

for device, connection in connections.items():
    connection.disconnect()
    print(f"nDisconnected from {device}")

print("nAll devices processed.")

