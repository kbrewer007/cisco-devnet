#ex7-22_for_loop_nested_dictionary.py
import napalm
from pprint import pprint

driver=napalm.get_network_driver('ios')

device=driver(
    hostname='192.168.100.13',
    username='cisco',
    password='cisco',
    optional_args={'secret':'cisco'}
)

device.open()

device_environment=device.get_environment()

print('\nOutput:pprint(device_environment)')

pprint(device_environment)

print('\nKey-Value pairs with nested dictionaires and lists:')

for first_level_key,first_level_value in device_environment.items():
    print('\nFirst-level key:')
    print(f'{first_level_key}:')

    if isinstance(first_level_value,list):
        for item in first_level_value:
            print(f'  -{item}')

    elif isinstance(first_level_value, dict):
        for second_level_key, second_level_value in first_level_value.items():
             print('\n  Second level key:')
             print(f'  {second_level_key}:')

             if isinstance(second_level_value, dict):
                 for third_level_key, third_level_value in \
                     second_level_value.items():
                     print('\n   Third_Level Key and value:')
                     print(f'   {third_level_key}:{third_level_value}')
             else:
               print('\nSecond-level Value:')
               print(f'    {second_level_value}')

        else:
          print(f'  {first_level_value}:')

device.close()
