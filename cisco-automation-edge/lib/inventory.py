# lib/inventory.py
import os
import yaml
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent


def load_yaml(path):
    with open(path) as f:
        return yaml.safe_load(f)


def load_inventory(path=BASE / "inventory" / "devices.yaml"):
    data = load_yaml(path)
    defaults = data.get("defaults", {})
    devices = []
    for dev in data["devices"]:
        merged = {**defaults, **dev}
        pw_env = merged.pop("password_env", None)
        merged["password"] = os.environ.get(pw_env) if pw_env else merged.get("password")
        if not merged["password"]:
            raise ValueError(f"No password found for {merged['name']} (env: {pw_env})")
        devices.append(merged)
    return devices


def load_profile(name):
    return load_yaml(BASE / "profiles" / f"{name}.yaml")
