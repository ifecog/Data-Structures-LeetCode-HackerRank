"""Given a log string, extract all valid IPv4 addresses."""

import ipaddress

def extractValidIPv4s(text: str):
    tokens = text.replace(',', ' ').replace(';', ' ').split()
    valid_ips = []
    for token in tokens:
        try:
            ip = ipaddress.IPv4Address(token)
            print(ip)
            valid_ips.append(str(ip))
        except ipaddress.AddressValueError:
            continue
    
    return valid_ips


log = "Login from 192.168.1.1 success, 10.0.0.256 failed, retry 172.16.0.5"
print(extractValidIPv4s(log))
# Output: ['192.168.1.1', '172.16.0.5']
