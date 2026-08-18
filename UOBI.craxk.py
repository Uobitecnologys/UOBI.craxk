import socket
import urllib.request
from datetime import datetime

RESET = "\033[0m"
blue = "\033[94m"
cyan = "\033[36m"
red = "\033[91m"
yellow = "\033[93m"
magenta = "\033[95m"
green = "\033[92m"
white = "\033[97m"

import socket
import time
import os
import sys
import subprocess
import json
import urllib.parse
import urllib.request

# Configuration file for permanent storage
CONFIG_FILE = "config.json"

DEFAULT_CONFIG = {
    "password": "uobi",
    "theme": "Default"
}

# Function to load config permanently
def load_config():
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r") as f:
                return json.load(f)
        except Exception:
            return DEFAULT_CONFIG.copy()
    else:
        save_config(DEFAULT_CONFIG)
        return DEFAULT_CONFIG.copy()

# Function to save config permanently
def save_config(config_data):
    try:
        with open(CONFIG_FILE, "w") as f:
            json.dump(config_data, f, indent=4)
    except Exception as e:
        print(f"Error saving config: {e}")

CONFIG = load_config()

RESET = "\033[0m"
blue = "\033[94m"
cyan = "\033[36m"
red = "\033[91m"
yellow = "\033[93m"
magenta = "\033[95m"
green = "\033[92m"
white = "\033[97m"

def apply_theme():
    global blue, cyan, red, yellow, magenta, green, white
    if CONFIG.get("theme") == "Hacker Green":
        blue = green = cyan = yellow = magenta = white = "\033[92m"
        red = "\033[90m"
    elif CONFIG.get("theme") == "Matrix Red":
        blue = green = cyan = yellow = magenta = white = "\033[91m"
        red = "\033[93m"
    else: 
        blue = "\033[94m"
        cyan = "\033[36m"
        red = "\033[91m"
        yellow = "\033[93m"
        magenta = "\033[95m"
        green = "\033[92m"
        white = "\033[97m"

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def play_intro():
    clear_screen()
    try:
        columns = os.get_terminal_size().columns
    except:
        columns = 40
    
    title = "UOBI TECHNOLOGY"
    subtitle = "PRESENTS"
    
    print("\n" * 3)
    padding = " " * max(0, (columns - len(title)) // 2)
    sys.stdout.write(padding + blue)
    for char in title:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.08)
    sys.stdout.write(RESET + "\n\n")
    
    time.sleep(1)
    sub_padding = " " * max(0, (columns - len(subtitle)) // 2)
    print(sub_padding + yellow + subtitle + RESET)
    time.sleep(1)

# Execution of Intro Animation & Loading Screen
apply_theme()
play_intro()
clear_screen()

print("System Starting...")

for i in range(1, 101):
    time.sleep(0.04) 
    filled_len = int(30 * i // 100)
    bar = "█" * filled_len + "-" * (30 - filled_len)
    sys.stdout.write(f"\r[{bar}] {i}% ")
    sys.stdout.flush()

print("\n\nEntering...")
time.sleep(1)
clear_screen()


def log_message(text):
    time_stamp = datetime.now().strftime("%H:%M:%S")
    print(f"[{time_stamp}] {text}")

def scan_vulnerabilities_and_solutions(target):
    if not target:
        return
    
    url = target if target.startswith("http") else f"https://{target}"
    log_message(f"[+] Launching live server architecture audit for: {url}")
    
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 Security Scanner'})
        with urllib.request.urlopen(req, timeout=5) as response:
            headers = response.info()
            log_message("[SUCCESS] Connection established. Processing HTTP Headers configuration...\n")
            
            bugs_found = 0
            
            # BUG 1: Clickjacking / Missing X-Frame-Options
            if 'X-Frame-Options' not in headers:
                bugs_found += 1
                log_message(f"{yellow} [BUG DISCOVERED]: Missing X-Frame-Options Header")
                log_message(f"{red}  -> POSSIBLE ATTACK: Clickjacking. Attackers can wrap your site in an iframe to hijack user clicks.")
                log_message(f"{green}  -> SOLUTION CODE: Add this rule inside your .htaccess or server settings:{RESET}")
                log_message("     Header always set X-Frame-Options \"SAMEORIGIN\"\n")
            
            # BUG 2: XSS / Missing Content-Security-Policy
            if 'Content-Security-Policy' not in headers:
                bugs_found += 1
                log_message(" [BUG DISCOVERED]: Missing Content-Security-Policy (CSP)")
                log_message("  -> POSSIBLE ATTACK: Cross-Site Scripting (XSS) & Data Injection vectors.")
                log_message("  -> SOLUTION CODE: Configure secure whitelist headers inside code:")
                log_message("     Content-Security-Policy: default-src 'self';\n")
                
            # BUG 3: Information Disclosure / Public Server Banner
            if 'Server' in headers:
                server_name = headers['Server']
                bugs_found += 1
                log_message(" [BUG DISCOVERED]: Information Disclosure (Server Header Leaked: {server_name})")
                log_message("  -> POSSIBLE ATTACK: Version Enumeration. Exploit finders can target known CVE vulnerabilities for this backend.")
                log_message("  -> SOLUTION CODE: Hide server tokens inside apache2.conf / nginx.conf:")
                log_message("     ServerTokens Prod\n     ServerSignature Off\n")

            if bugs_found == 0:
                log_message("[✔] Security Review Complete: No low-hanging header gaps discovered on this node.")
            else:
                log_message(f"[+] Audit Finished: {bugs_found} server-side bugs categorized with remediations compiled above.")
                
    except Exception as e:
        log_message(f"[ERROR] Could not parse network packets safely: {str(e)}")

def get_real_local_ip():
    log_message("[LOCAL] Mapping internal gateway sockets...")
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
        log_message(f"[SUCCESS] Device Local Network IP: {local_ip}")
    except Exception as e:
        log_message(f"[ERROR] Network mapping failed: {str(e)}")

def scan_real_target_ports(target):
    if not target:
        return
    clean_target = target.replace("https://", "").replace("http://", "").split('/')[0]
    log_message(f"[PORT SCAN] Probing listening entries for {clean_target}...")
    ports = [80, 443]
    try:
        target_ip = socket.gethostbyname(clean_target)
        for port in ports:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(1.5)
            result = s.connect_ex((target_ip, port))
            if result == 0:
                log_message(f" -> [PORT {port}]: OPEN (Accepting Connections)")
            else:
                log_message(f" -> [PORT {port}]: CLOSED / FILTERED")
            s.close()
    except Exception as e:
        log_message(f"[!] Scan aborted: {str(e)}")

def main():
    while True:
        print("\n" + "="*50)
        print(f"{blue} UOBI TECHNOLOGY")
        print(f"{RESET}="*50)
        print("1. Scan Bugs & Fixes")
        print("2. Get My Local IP")
        print("3. Web Ports Scan")
        print("4. Exit")
        
        choice = input("\nSelect an option (1-4): ").strip()
        
        if choice == '1':
            target = input("Enter website domain/URL: ").strip()
            scan_vulnerabilities_and_solutions(target)
        elif choice == '2':
            get_real_local_ip()
        elif choice == '3':
            target = input("Enter website domain/URL: ").strip()
            scan_real_target_ports(target)
        elif choice == '4':
            print("Exiting tool...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == '__main__':
    main()
