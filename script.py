import datetime
import time 
from os import system
import socket
import os
if os.name == "nt":
    print("you are in windows welcome to you windows tools")



if  os.name == "posix":
    print("welcome to linux are this are you network tools build from this script:")

    while True:

        
        try:    
            ask = int(input("what do you want to do mate? 1 = ping, 2 = nmap: "))

            if ask == 1:
                target = input("what's you target mate: ")
                system(f"ping {target}")
            if ask == 2:
                target = input("what the target mate: ")
                system(f"nmap {target} ")

        except KeyboardInterrupt:
            print("you exit the program mate")
            quit()


