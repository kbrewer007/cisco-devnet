#ex7-26_for_loop_dictionaries.py
import napalm
from pprint import pprint

driver=napalm.get_network_driver('ios')

device=driver(
    hostname='192.168.100.10',
    username='cisco',
    password='cisco',
    optional_args={'secret':'cisco'}
)

device.open()

device_interfaces=device.get_interfaces()

print('\nOutput: pprint(device_interfaces)')
pprint(device_interfaces)

print('\nKey_Value pairs with nested dictionaries and lists:')

for first_level_key,first_level_value in device_interfaces.items():
    print('First-level key:')
    print(f'{first_level_key}')

    if isinstance(first_level_key,list):
        for item in first_level_value:
            print(f'  -{item}')

    elif isinstance(first_level_value,dict):
        for second_level_key, second_level_value in first_level_value.items():
            print('\n  Second-level key:')
            print(f'  {second_level_key}:')

            if isinstance(second_level_value,dict):
                for third_level_key,third_level_value in \
                    second_level_value.items():
                    print('\n   Third-level key and value:')
                    print(f'   {third_level_key}:{third_level_value}')

            else:
                print('\n    Second-level Value:')
                print(f'    {second_level_value}:')

    else:
        print(f'    {first_level_value}')

device.close()
