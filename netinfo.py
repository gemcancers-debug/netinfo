#!/usr/bin/env python3
"""
NetInfo - Advanced Network Information Tool
Developed by Hamed Farifteh

Shows: Public IP, ISP, Location, Connection Info
"""

import requests
import socket
import json

def get_public_ip():
    """Get public IP address"""
    try:
        r = requests.get('https://api.ipify.org?format=json', timeout=8)
        return r.json().get('ip')
    except:
        return None

def get_detailed_info(ip):
    """Get detailed info from ipinfo.io"""
    try:
        url = f"https://ipinfo.io/{ip}/json"
        r = requests.get(url, timeout=8)
        data = r.json()
        return {
            'ip': data.get('ip', 'N/A'),
            'hostname': data.get('hostname', 'N/A'),
            'city': data.get('city', 'N/A'),
            'region': data.get('region', 'N/A'),
            'country': data.get('country', 'N/A'),
            'org': data.get('org', 'N/A'),
            'postal': data.get('postal', 'N/A'),
            'timezone': data.get('timezone', 'N/A')
        }
    except:
        return None

def get_local_ip():
    """Get local IP address"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.settimeout(0)
        s.connect(('8.8.8.8', 1))
        return s.getsockname()[0]
    except:
        return 'Unable to detect'

def get_dns_servers():
    """Try to get DNS servers (limited without root)"""
    try:
        import subprocess
        result = subprocess.run(['getprop', 'net.dns1'], capture_output=True, text=True)
        dns1 = result.stdout.strip()
        result = subprocess.run(['getprop', 'net.dns2'], capture_output=True, text=True)
        dns2 = result.stdout.strip()
        if dns1 or dns2:
            return f"{dns1} {dns2}".strip()
    except:
        pass
    return 'Not available (requires Termux or root)'

def main():
    print("\n" + "=" * 55)
    print("           NetInfo - Network Information Tool")
    print("              Developed by Hamed Farifteh")
    print("=" * 55 + "\n")

    print("⏳ Fetching network information...\n")

    public_ip = get_public_ip()
    local_ip = get_local_ip()

    print(f"Local IP Address   : {local_ip}")
    print(f"Public IP Address  : {public_ip or 'Unable to fetch'}")

    if public_ip:
        info = get_detailed_info(public_ip)
        if info:
            print("\n" + "-" * 40)
            print("📡 INTERNET PROVIDER INFORMATION")
            print("-" * 40)
            print(f"ISP / Organization : {info['org']}")
            print(f"Location           : {info['city']}, {info['region']}")
            print(f"Country            : {info['country']}")
            print(f"Postal Code        : {info['postal']}")
            print(f"Timezone           : {info['timezone']}")
            print(f"Hostname           : {info['hostname']}")

    # DNS (mainly for Termux/Android)
    dns = get_dns_servers()
    if dns != 'Not available (requires Termux or root)':
        print("\n" + "-" * 40)
        print("🔧 DNS SERVERS")
        print("-" * 40)
        print(f"Active DNS         : {dns}")

    print("\n" + "=" * 55)
    print("✅ Information retrieved successfully.")
    print("=" * 55 + "\n")

if __name__ == "__main__":
    main()