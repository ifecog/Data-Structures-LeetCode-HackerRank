"""Given a string queryIP, return "IPv4" if IP is a valid IPv4 address, "IPv6" if IP is a valid IPv6 address or "Neither" if IP is not a correct IP of any type.

A valid IPv4 address is an IP in the form "x1.x2.x3.x4" where 0 <= xi <= 255 and xi cannot contain leading zeros. For example, "192.168.1.1" and "192.168.1.0" are valid IPv4 addresses while "192.168.01.1", "192.168.1.00", and "192.168@1.1" are invalid IPv4 addresses.

A valid IPv6 address is an IP in the form "x1:x2:x3:x4:x5:x6:x7:x8" where:

1 <= xi.length <= 4
xi is a hexadecimal string which may contain digits, lowercase English letter ('a' to 'f') and upper-case English letters ('A' to 'F').
Leading zeros are allowed in xi.
For example, "2001:0db8:85a3:0000:0000:8a2e:0370:7334" and "2001:db8:85a3:0:0:8A2E:0370:7334" are valid IPv6 addresses, while "2001:0db8:85a3::8A2E:037j:7334" and "02001:0db8:85a3:0000:0000:8a2e:0370:7334" are invalid IPv6 addresses.

 """
 
def validIPAddress(queryIP):
    def isIPv4(ip):
        parts = ip.split('.')
        if len(parts) != 4:
            return False
        
        for part in parts:
            if not (1 <= len(part) <= 3):
                return False
            if not part.isdigit():
                return False
            if (part[0] == '0' and len(part) > 1) or not (0 <= int(part) <= 255):
                return False
        
        return True
    
    def isIPv6(ip):
        parts = ip.split(':')
        if len(parts) != 8:
            return False
        
        hex_digits = '0123456789abcdefABCDEF'
        for part in parts:
            if not (1 <= len(part) <= 4):
                return False
            if not all(c in hex_digits for c in part):
                return False
        
        return True
    
    if queryIP.count('.') == 3 and isIPv4(queryIP):
        return 'IPv4'
    elif queryIP.count(':') == 7 and isIPv6(queryIP):
        return 'IPv6'
    return 'Neither'


# Example usage
print(validIPAddress("172.16.254.1"))       # IPv4
print(validIPAddress("2001:0db8:85a3:0:0:8A2E:0370:7334"))  # IPv6
print(validIPAddress("256.256.256.256"))    # Neither
print(val)