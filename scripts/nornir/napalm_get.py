#ex11-7_nornir_napalm_get.py
from nornir import InitNornir
from nornir_napalm.plugins.tasks import napalm_get

def get_device_facts(task):
    print(f"---Attempting to get facts for {task.host.name}---")
    try:
        result=task.run(task=napalm_get, getters=["facts"])

        if result.failed:
           print(f"!!! Task FAILED for {task.host.name}:{result.exception} !!!")
           return
        facts=result[0].result['facts']

        print(f"  Hostname:{facts.get('hostname', 'N/A')}")
        print(f"  Vendor:{facts.get('os version', 'N/A')}")
        print(f"  OS Version:{facts.get('os_version', 'N/A')}")
        print(f"  Uptime:{facts.get('uptime', 'N/A')} seconds")
        print("-"*40)

    except Exceptions as e:
        print(f"!!! An eunexpected error occurred for {task.host.name}:{e} !!!")

if __name__=="__main__":
    nr=InitNornir(config_file="config.yaml")
    results=nr.run(task=get_device_facts)
    print("\n--- Script finished ---")
