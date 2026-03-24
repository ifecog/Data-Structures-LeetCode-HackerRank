"""A strobogrammatic number is a number that looks the same when rotated 180 degrees (looked at upside down).

Find all strobogrammatic numbers that are of length = n."""

def findStrobogrammatic(n):
    def build(n, total):
        if n == 0:
            return [""]
        
        if n == 1:
            return ["0", "1", "8"]
        
        middles = build(n - 2, total)
        res = []
        
        for middle in middles:
            if n != total:
                res.append("0" + middle + "0")
            
            res.append("1" + middle + "1")
            res.append("6" + middle + "9")
            res.append("8" + middle + "8")
            res.append("9" + middle + "6")
        
        return res
    
    return build(n, n)

print(findStrobogrammatic(3))