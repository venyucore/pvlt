import json
import os
import stat
from sys import exit as terminate
from subprocess import run as run_cmd
from settings import *


class LockManager:
    def __init__(self, parser):
        self.parser = parser

    # Lock an element (assign the specified layer)
    def lock(self, path, layer):
        data = self.load_data()

        if path in data:
            self.unlock(path, False)

        old = self.get_permissions(path)
        info = self.get_info(path, layer, old, "000")

        data[path] = info
        self.save_data(data)
        
        run_cmd(["chflags", "hidden", path], check=True)
        if layer == "2":
            self.lock_permissions(path)

        self.finish(DONE_LOCK + layer)
        

    # Unlock a locked element (remove it's layer)
    def unlock(self, path, end=True):
        data = self.load_data()

        if not path in data:
            self.finish(DONE_NONE)

        info = data[path]

        run_cmd(["chflags", "nohidden", path], check=True)
        
        for item, permissions in info["old_permissions"].items():
            run_cmd(["chmod", permissions.removeprefix("0o"), item], check=True)

        del data[path]
        self.save_data(data)

        if end:
            self.finish(DONE_UNLOCK)

    # Restore all original permissions and reveal elements from json data
    def unlock_all(self):
        data = self.load_data()

        for item in data.values():
            if not os.path.exists(item["path"]):
                continue
            run_cmd(["chflags", "nohidden", item["path"]], check=True)
            for el, permissions in item["old_permissions"].items():
                run_cmd(["chmod", permissions.removeprefix("0o"), el], check=True)
        
        self.save_data({})

        self.finish(DONE_CLEAR)

    # Overwrite the current json data
    def save_data(self, data):
        with open(DATA_PATH, "w") as f:
            json.dump(data, f, indent=4)

    # Read the data from json
    def load_data(self):
        if not os.path.exists(DATA_PATH):
            return {}    
        with open(DATA_PATH) as f:
            return json.load(f)

    # Get a formatted json element
    def get_info(self, path, layer, old, new):
        return {
            "path": path,
            "layer": layer,
            "old_permissions": old,
            "new_permissions": new
        }

    # Get element's original permissions
    def get_permissions(self, path):
        old_permissions = {}

        for root, dirs, files in os.walk(path):
            for item in [root] + [os.path.join(root, name) for name in dirs + files]:
                old_permissions[item] = oct(stat.S_IMODE(os.stat(item).st_mode))

        if not os.path.isdir(path):
            old_permissions[path] = oct(stat.S_IMODE(os.stat(path).st_mode))

        return old_permissions


    # Lock the permissions for the element
    def lock_permissions(self, path):
        if os.path.isdir(path):
            for root, dirs, files in os.walk(path, topdown=False):
                for name in files + dirs:
                    os.chmod(os.path.join(root, name), 0o000)

            os.chmod(path, 0o000)
        else:
            os.chmod(path, 0o000)
    

    # Quit the program with success
    def finish(self, message):
        print("DONE: " + message)
        terminate(0)