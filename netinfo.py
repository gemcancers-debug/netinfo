#!/usr/bin/env python3
"""
NetInfo - Network Information Tool
Developed by Hamed Farifteh
"""

import requests
import socket
import json

def get_public_ip():
    try:
        response = requests.get('https://api.ipify.org?format=json', timeout=10)
        return response.json().get('ip', 'Not available')
    except:
        return 'Unable to fetch'

def get_ip_details(ip):
    try:
        url = f"https://ipinfo.io/{ip}/json"
        response = requests.get(url, timeout=10)
        data = response.json()
        
        return {
            'ip': data.get('ip', 'N/A'),
            'city': data.get('city', 'N/A'),
            'region': data.get('region', 'N/A'),
            'country': data.get('country', 'N/A'),
            'org': data.get('org', 'N/A'),
            'hostname': data.get('hostname', 'N/A')
        }
    except:
        return None

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
        return local_ip
    except:
        return 'Unable to detect'

def main():
    print("\n" + "="*50)
    print("NetInfo - Network Information Tool")
    print("Developed by Hamed Farifteh")
    print("="*50 + "\n")

    print("Fetching your network information...\n")

    public_ip = get_public_ip()
    local_ip = get_local_ip()

    print(f"Local IP Address   : {local_ip}")
    print(f"Public IP Address  : {public_ip}")

    if public_ip != 'Unable to fetch':
        details = get_ip_details(public_ip)
        if details:
            print(f"\n--- Internet Provider Info ---")
            print(f"ISP / Organization : {details['org']}")
            print(f"Location           : {details['city']}, {details['region']}, {details['country']}")
            print(f"Hostname           : {details['hostname']}")

    print("\n" + "="*50)
    print("Information retrieved successfully.")
    print("="*50 + "\n")

if __name__ == "__main__":
    main()