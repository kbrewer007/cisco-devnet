# scripts/configure_access_port.py
import argparse
import sys
import urllib.parse
sys.path.insert(0, ".")
from lib.inventory import load_inventory, load_profile
from lib.restconf_client import RestconfClient


def configure_access_port(dev, intf_name, description, vlan, voice_vlan=None):
    c = RestconfClient(**dev)
    # GigabitEthernet1/0/5 -> GigabitEthernet=1%2F0%2F5
    type_, num = intf_name[:intf_name.index(next(ch for ch in intf_name if ch.isdigit()))], \
                 intf_name[intf_name.index(next(ch for ch in intf_name if ch.isdigit())):]
    path = f"Cisco-IOS-XE-native:native/interface/{type_}={urllib.parse.quote(num, safe='')}"

    switchport = {
        "Cisco-IOS-XE-switch:mode": {"access": {}},
        "Cisco-IOS-XE-switch:access": {"vlan": {"vlan": vlan}},
    }
    if voice_vlan:
        switchport["Cisco-IOS-XE-switch:voice"] = {"vlan": {"vlan": voice_vlan}}

    payload = {
        f"Cisco-IOS-XE-native:{type_}": {
            "name": num,
            "description": description,
            "switchport-conf": {"switchport": True},
            "switchport": switchport,
            "spanning-tree": {"portfast": {}, "bpduguard": {"enable": [None]}},
        }
    }
    status = c.patch(path, payload)
    print(f"[{dev['name']}] {intf_name} configured (HTTP {status})")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--device", required=True)
    p.add_argument("--interface", required=True, help="e.g. GigabitEthernet1/0/5")
    p.add_argument("--user", required=True, help="user/desk label")
    args = p.parse_args()

    dev = next(d for d in load_inventory() if d["name"] == args.device)
    tpl = load_profile(dev["profile"])["access_port_template"]
    configure_access_port(
        dev, args.interface,
        f"{tpl['description_prefix']}{args.user}",
        tpl["vlan"], tpl.get("voice_vlan"),
    )
