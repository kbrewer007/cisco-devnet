# scripts/get_interfaces.py
import sys
sys.path.insert(0, ".")
from lib.inventory import load_inventory
from lib.restconf_client import RestconfClient


def get_interfaces(dev):
    c = RestconfClient(**dev)
    data = c.get("ietf-interfaces:interfaces-state")
    rows = []
    for i in data["ietf-interfaces:interfaces-state"]["interface"]:
        rows.append((i["name"], i.get("admin-status"), i.get("oper-status"), i.get("speed")))
    return rows


if __name__ == "__main__":
    for dev in load_inventory():
        print(f"\n=== {dev['name']} ({dev['host']}) ===")
        print(f"{'Interface':<28}{'Admin':<8}{'Oper':<10}{'Speed'}")
        for name, admin, oper, speed in get_interfaces(dev):
            print(f"{name:<28}{admin:<8}{oper:<10}{speed}")
