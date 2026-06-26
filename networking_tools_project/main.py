import os
from linux_and_mac_tools import network_tools_for_unix
from windows_tools import windows_networking_tools


def main():

    if  os.name == "posix":
        network_tools_for_unix()


    elif os.name == "nt":
        windows_networking_tools()

main()
