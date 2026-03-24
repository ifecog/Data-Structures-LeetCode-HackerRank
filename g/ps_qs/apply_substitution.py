"""You are given a replacements mapping and a text string that may contain placeholders formatted as %var%, where each var corresponds to a key in the replacements mapping. Each replacement value may itself contain one or more such placeholders. Each placeholder is replaced by the value associated with its corresponding replacement key.

Return the fully substituted text string which does not contain any placeholders.
"""

def substitute_safe(replacements, text):
    mapping = {k: v for k, v in replacements}
    memo = {}
    
    def resolve(s, seen=None):
        if seen is None:
            seen = set()
        
        i = 0
        n = len(s)
        result = []
        
        while i < n:
            if s[i] == '%':
                j = i + 1
                while j < n and s[j] != '%':
                    j += 1
                
                if j < n and s[j] == '%':
                    key = s[i+1:j]
                    
                    if key in mapping:
                        # Check for circular dependency
                        if key in seen:
                            raise ValueError(f"Circular dependency detected for key: {key}")
                        
                        seen.add(key)
                        resolved_value = resolve(mapping[key], seen)
                        seen.remove(key)
                        
                        memo[key] = resolved_value
                        result.append(resolved_value)
                    else:
                        result.append(s[i:j+1])
                    
                    i = j + 1
                else:
                    result.append(s[i])
                    i += 1
            else:
                result.append(s[i])
                i += 1
        
        return ''.join(result)
    
    try:
        return resolve(text)
    except ValueError as e:
        return f"Error: {e}"

replacements = [["A","abc"],["B","def"]]
text = "%A%_%B%"
print(substitute_safe(replacements, text))
# Output: "abc_def"

# Explanation:

# The mapping associates "A" with "abc" and "B" with "def".
# Replace %A% with "abc" and %B% with "def" in the text.
# The final text becomes "abc_def".