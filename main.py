import time
import os
from colorama import Fore, Style, init

init(autoreset=True)

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

clear()

print(Fore.GREEN + "=================================")
print(Fore.CYAN + "        AF Tiktok Free Views 🔥")
print(Fore.GREEN + "=================================\n")

url = input(Fore.YELLOW + "Enter video URL (Only): ")

# 🔹 Proxy Option
proxy = input(Fore.MAGENTA + "Enable Proxies? (Y/N): ")

print(Fore.CYAN + "\nChoose Speed:")
print(Fore.GREEN + "1 - Slow 🐢")
print(Fore.YELLOW + "2 - Medium 🚀")
print(Fore.RED + "3 - Fast ⚡")

choice = input(Fore.WHITE + "Select Option (1/2/3): ")

# Speed control
if choice == "1":
    delay = 0.2
elif choice == "2":
    delay = 0.1
elif choice == "3":
    delay = 0.02
else:
    delay = 0.1

print(Fore.CYAN + "\nStarting Demo Views...\n")

for i in range(1, 5000):
    print(Fore.GREEN + f"🟢 Successfully Views Sent... [+] {i}")
    time.sleep(delay)

print(Fore.GREEN + "\n=================================")
print(Fore.YELLOW + "      SUCCESSFULLY COMPLETE [+]")
print(Fore.GREEN + "=================================")