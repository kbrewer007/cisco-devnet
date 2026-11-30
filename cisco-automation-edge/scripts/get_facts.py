# scripts/get_facts.py
import sys
sys.path.insert(0, ".")
from lib.inventory import load_inventory
from lib.restconf_client import RestconfClient


def get_facts(dev):
    c = RestconfClient(**dev)
    native = c.get("Cisco-IOS-XE-native:native")["Cisco-IOS-XE-native:native"]
    return {
        "name": dev["name"],
        "hostname": native.get("hostname"),
        "version": native.get("version"),
    }


if __name__ == "__main__":
    for dev in load_inventory():
        try:
            print(get_facts(dev))
        except Exception as e:
            print(f"[ERROR] {dev['name']}: {e}")
