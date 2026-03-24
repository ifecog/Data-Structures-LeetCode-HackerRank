"""Given a range of IP Addresses and Country associated with it. Input will be an IP address and return the Country to which it belongs to based on the ranges ?

Eg.
Range of IP address - Country
{ 1.1.0.1 - 1.1.0.10 } - IND
{ 1.1.0.20 - 1.1.0.30 } - FR etc.

Input(IP address) - 1.1.0.5

Output(Country) - IND"""

class IPRangeLookup:
    def __init__(self, ranges=None):
        self.ranges = ranges if ranges is not None else []
        self.processed_ranges = []
        
        for start, end, country in ranges:
            start_int = self._ip_to_int(start)
            end_int = self._ip_to_int(end)
            self.processed_ranges.append((start_int, end_int, country))
        
        self.processed_ranges.sort()            
        
    def _ip_to_int(self, ip):
        parts = ip.split('.')
        a = int(parts[0]) 
        b = int(parts[1]) 
        c = int(parts[2]) 
        d = int(parts[3]) 
        
        return (a * 256 * 256 * 256) + \
                (b * 256 * 256) + \
                (c * 256) + d
    
    def find_country(self, ip):
        ip_int = self._ip_to_int(ip)
        
        left, right = 0, len(self.processed_ranges) - 1
        
        while left <= right:
            mid = (left + right) // 2
            start, end, country = self.processed_ranges[mid]
            
            if start <= ip_int <= end:
                return country
            elif ip_int < start:
                right = mid - 1
            else:
                left = mid + 1
        
        return None
    
ranges = [
    ("1.1.0.1", "1.1.0.10", "IND"),
    ("1.1.0.20", "1.1.0.30", "FR")
]
lookup = IPRangeLookup(ranges)
print(lookup.find_country("1.1.0.5"))