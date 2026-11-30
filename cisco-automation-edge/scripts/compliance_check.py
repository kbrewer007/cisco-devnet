# scripts/compliance_check.py
import sys
sys.path.insert(0, ".")
from lib.inventory import load_inventory, load_profile
from lib.restconf_client import RestconfClient


def check(dev, profile):
    c = RestconfClient(**dev)
    results = []

    # VLAN check
    data = c.get("Cisco-IOS-XE-native:native/vlan")
    present = set()
    if data:
        vlist = data["Cisco-IOS-XE-native:vlan"].get("Cisco-IOS-XE-vlan:vlan-list", [])
        present = {v["id"] for v in vlist}
    missing = set(profile["compliance"]["required_vlans"]) - present
    results.append(("VLANs", not missing, f"missing: {sorted(missing)}" if missing else "OK"))

    # NTP check
    data = c.get("Cisco-IOS-XE-native:native/ntp")
    configured = set()
    if data:
        servers = data["Cisco-IOS-XE-native:ntp"].get("Cisco-IOS-XE-ntp:server", {}).get("server-list", [])
        configured = {s["ip-address"] for s in servers}
    missing_ntp = set(profile["compliance"]["ntp_servers"]) - configured
    results.append(("NTP", not missing_ntp, f"missing: {sorted(missing_ntp)}" if missing_ntp else "OK"))

    return results


if __name__ == "__main__":
    for dev in load_inventory():
        profile = load_profile(dev["profile"])
        print(f"\n=== {dev['name']} ===")
        try:
            for item, ok, detail in check(dev, profile):
                print(f"  [{'PASS' if ok else 'FAIL'}] {item}: {detail}")
        except Exception as e:
            print(f"  [ERROR] {e}")
