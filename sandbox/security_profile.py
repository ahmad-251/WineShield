import os


class SecurityProfile:
    def __init__(self, app_name="default"):
        self.app_name = app_name
        self.memory_limit = "512m"
        self.cpu_limit = 1
        self.filesystem_isolation = True
        self.pids_limit = 100
        self.limit_virtual_memory = False
        self.network_disabled = True
        self.private_home = os.path.expanduser(f"~/wineshield/apps/{app_name}")
        self.wine_prefix = ".wine"
        self.x11_isolation = True
        self.seccomp = True
