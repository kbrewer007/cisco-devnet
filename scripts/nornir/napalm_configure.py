#ex11-10_nornir_napalm_configure.py
from nornir import InitNornir
from nornir_napalm.plugins.tasks import napalm_configure
def configure_interface(task):
    print(f"***Running configure_interface on {task.host.name}***")

    config_snippet="""
interface loopback 100
 description Configured by Nornir+NAPALM
"""
    result=task.run(
        task=napalm_configure,
        configuration=config_snippet,
        replace=False,
        dry_run=False
)

    cfg_result=result[0]

    if cfg_result.failed:
        print(f"!!! Configuration FAILED on {task.host.name}:{cfg_result.exception} !!!")
        return

    print(f"Configuration applied successfully on{task.host.name}")

if __name__== "__main__":
    nr=InitNornir(config_file="config.yaml")
    results=nr.run(task=configure_interface)

    print("Any failures overall?:", results.failed)
    print("--- Script Finished ---")

