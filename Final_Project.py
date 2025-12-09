# This is my STEM 103 Final Project for Network Scanning (P.S It works in PyCharm but crashes/doesn't work in codespace)
from ping_host import*

# Welcomes the user to the Network Scanner Program
print(""
      "Welcome to the Network Scanner Program!"
      "\nThis is a Python-based program that checks if the websites are available or unavailable"
      "\nYou may enter up to five websites to check for their availability!")
print()
# Adds the lists of hosts website up to five and use for loops to maximize the number of websites to five
hosts = []
for i in range(5):
    website = input(f"Enter website #{i + 1} (or press 'Enter' to terminate): ")

    # If user presses Enter with no input -> stop early
    if website.strip() == "":
        break
    hosts.append(website)

# Loop through all the hosts and print results
reachable_count = 0
for host in hosts:
    if ping_host(host):
        print(f"{host} is ONLINE")
        reachable_count += 1
    else:
        print(f"{host} is OFFLINE")
print(f"\nScan complete. Reachable hosts: {reachable_count}/{len(hosts)}")


# Algorithm
"""
1. Welcomes the user to the Network Scanner program and tells a short description about the website.
2. Prompts the user to enter a website URL they wish to check (e.g. google.com, 192.16.1.1, etc.)
3. The ping_host function is created to build the ping command from OS (which is Windows)
4. Runs the subprocess function inside ping_host function to and checks if the ping command works.
5. Will loop through the typed websites to check if they are ONLINE or OFFLINE.
6. Ends the program with the print statement 'Scan complete. Reachable hosts: x/5' x = number of 

"""




