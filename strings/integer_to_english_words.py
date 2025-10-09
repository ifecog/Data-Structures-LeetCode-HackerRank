"""Convert a non-negative integer num to its English words representation."""

def numberToWords(num):
    if num == 0:
        return 'Zero'
    
    below_20 = ['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six', 'Seven', 'Eight', 'Nine', 'Ten', 'Eleven', 'Twelve', 'Thirteen', 'Fourteen', 'Fifteen', 'Sixteen', 'Seventeen', 'Eighteen', 'Nineteen']
    
    tens = ["", "Ten", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]

    thousands = ['', 'Thousand', 'Million', 'Billion']
    
    # Function to convert a number n < 1000 to english
    def helper(n):
        if n == 0:
            return ''
        elif n < 20:
            return below_20[n] + ' '
        elif n < 100:
            return tens[n // 10] + ' ' + helper(n % 10)
        else:
            return below_20[n // 100] + ' Hundred ' + helper(n % 100)
    
    res = ''
    i = 0
    
    while num > 0:
        # Process the last 3 digits and convert to english
        if num % 1000 != 0:
            res = helper(num % 1000) + thousands[i] + ' ' + res
        
        # Move to the next 3 digits and increase the index
        num //= 1000
        i += 1
    
    return res.strip()

print(numberToWords(123))
