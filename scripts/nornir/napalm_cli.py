#ex11-1_nornir_napalm_cli.py
from nornir import InitNornir
from nornir_napalm.plugins.tasks import napalm_cli

def run_cli_commands(task):
    commands_to_run=[
        "show version",
        "show ip interface brief"
    ]
    result=task.run(task=napalm_cli, commands=commands_to_run)
    return result[0].result

if __name__ == "__main__":
    nr=InitNornir(config_file="config.yaml")

    print("\n---Running CLI Commands on Device---")
    results=nr.run(task=run_cli_commands)

    for host_name, multi_result in results.items():
        print(f"\n==============================================")
        print(f"Processing results for:{host_name}")
        print(f"==============================================")

        if multi_result.failed:
            print(f"Task failed for {host_name}. Error:{multi_result[0].exception}")
        else:
            command_outputs=multi_result[0].result

            for command, output in command_outputs.items():
                print(f"\n--- Output for command: '{command}' ---")
                print(output)
