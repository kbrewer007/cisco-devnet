# lib/netconf_client.py
from ncclient import manager


class NetconfClient:
    def __init__(self, host, username, password, port=830, **kwargs):
        self.params = dict(
            host=host, port=port, username=username, password=password,
            hostkey_verify=False, device_params={"name": "iosxe"},
            timeout=60,
        )

    def __enter__(self):
        self.m = manager.connect(**self.params)
        return self

    def __exit__(self, *args):
        self.m.close_session()

    def get_config(self, source="running", filter_xml=None):
        f = ("subtree", filter_xml) if filter_xml else None
        return self.m.get_config(source=source, filter=f).data_xml

    def edit_config(self, config_xml, target="running"):
        return self.m.edit_config(target=target, config=config_xml)
