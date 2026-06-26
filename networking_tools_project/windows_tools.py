import datetime
import time
from os import system
import os

def windows_networking_tools():
    print("you are in windows welcome to you windows tools")
    while True:
        try:
            ask = int(input("""

                            what do you want to do mate?
                            ping = 1 (this is to check someone connecting from the other end)


                            nmap = 2


                            wireshark = 3



                            """))

            if ask == 1:
                target = input("what's you target mate: ")
                system(f"ping {target}")
            if ask == 2:
                target = input("what the target mate: ")
                system(f"nmap {target} ")
            if ask == 3:
                system("wireshark")
        except ValueError:

            print("what is a not a tool you can use (pls follow the tools that are lists it.)")
        except KeyboardInterrupt:

            print("you have exit the program.")
            quit()
