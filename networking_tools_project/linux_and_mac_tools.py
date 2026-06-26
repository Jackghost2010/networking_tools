import datetime
import time
from os import system
import os



def network_tools_for_unix():
    print("welcome to linux are this are you network tools build from this script:")

    while True:


        try:
            ask = int(input("""what do you want to do mate?
                            1 = ping,

                            2 = nmap:

                            3 = wireshark

                            """))

            if ask == 1:
                target = input("what's you target mate: ")
                system(f"ping {target}")
            if ask == 2:
                target = input("what the target mate: ")
                system(f"nmap {target} ")
            if ask == 3:
                system("sudo wireshark")
        except ValueError:
            print("what is a not a tool you can use (pls follow the tools that are lists it.)")
            continue
        except KeyboardInterrupt:
            print("you exit the program mate")
            quit()
