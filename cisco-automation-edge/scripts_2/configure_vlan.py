# scripts/configure_vlan.py
import sys
sys.path.insert(0, ".")
from lib.inventory import load_inventory, load_profile
from lib.restconf_client import RestconfClient


def configure_vlans(dev, vlans):
    c = RestconfClient(**dev)
    payload = {
        "Cisco-IOS-XE-native:vlan": {
            "Cisco-IOS-XE-vlan:vlan-list": [
                {"id": v["id"], "name": v["name"]} for v in vlans
            ]
        }
    }
    status = c.patch("Cisco-IOS-XE-native:native/vlan", payload)
    print(f"[{dev['name']}] VLANs applied (HTTP {status})")


if __name__ == "__main__":
    for dev in load_inventory():
        profile = load_profile(dev["profile"])
        try:
            configure_vlans(dev, profile["vlans"])
        except Exception as e:
            print(f"[ERROR] {dev['name']}: {e}")
