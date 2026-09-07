"""Given an array of characters chars, compress it using the following algorithm:

Begin with an empty string s. For each group of consecutive repeating characters in chars:

If the group's length is 1, append the character to s.
Otherwise, append the character followed by the group's length.
The compressed string s should not be returned separately, but instead, be stored in the input character array chars. Note that group lengths that are 10 or longer will be split into multiple characters in chars.

After you are done modifying the input array, return the new length of the array.

You must write an algorithm that uses only constant extra space."""

def compress(chars):
    if not chars:
        return []
    
    write = 0
    read = 0
    
    while read < len(chars):
        start = read
        current_char = chars[read]
        
        # Move read pointer to the end of the group
        while read < len(chars) and chars[read] == current_char:
            read += 1
            
        count = read - start
        
        # Write char
        chars[write] = current_char
        write += 1
        
        # Write count if > 1
        if count > 1:
            for digit in str(count):
                chars[write] = digit
                write += 1
                
    return chars[:write]
    # return write

# Example usage
chars = ["a","a","b","b","c","c","c"]
print(compress(chars))
        