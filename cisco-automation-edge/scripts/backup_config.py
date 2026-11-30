# scripts/backup_config.py
import sys
from datetime import datetime
from pathlib import Path
sys.path.insert(0, ".")
from lib.inventory import load_inventory
from lib.netconf_client import NetconfClient

OUT = Path("backups")
OUT.mkdir(exist_ok=True)

if __name__ == "__main__":
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    for dev in load_inventory():
        try:
            with NetconfClient(**{**dev, "port": 830}) as nc:
                cfg = nc.get_config()
            f = OUT / f"{dev['name']}_{stamp}.xml"
            f.write_text(cfg)
            print(f"[OK] {dev['name']} -> {f}")
        except Exception as e:
            print(f"[ERROR] {dev['name']}: {e}")



small change 
