#This is the ping_host.py functions with subprocess() and platform() libraries installed.

import subprocess
import platform
# Writing the ping_host function
def ping_host(host):
    flag = "-n" if platform.system().lower() == "windows" else "-c"
    cmd = ["ping", flag, "1", host] #ping command
    result = subprocess.run(
        cmd,
        stdout=subprocess.DEVNULL, #Ouput throws out ping results/do not show in command
        stderr=subprocess.DEVNULL
    )
    return result.returncode == 0 #Returns True (Online) or False (Offline)

