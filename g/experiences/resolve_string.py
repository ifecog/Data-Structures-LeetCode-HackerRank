"""Design a function that resolves a string by replacing variables with their values. Variables are enclosed in a delimiter character #. Variable values can themselves contain other variables, which must also be resolved recursively.
Return the fully resolved string.

Input:
  variables = { "b": "#a#src", "a": "data#c#", "c": "base" }
  s = "hello#b#"

Resolution trace:
  hello#b#
  → hello + resolve(b) = hello + resolve("#a#src")
  → hello + resolve(a) + src = hello + resolve("data#c#") + src
  → hello + data + resolve(c) + src = hello + data + base + src
  → hellodatabasesrc
"""

def resolveNested(s: str, variables: dict[str, str], delimiter: str = "#") -> str:
    memo = {}
    
    def resolve_variable(variable, visiting):
        if variable in memo:
            return memo[variables]
        if variable in visiting:
            raise ValueError(f"Circular dependency detected: {variable}")
        
        visiting.add(variable)
        
        if variable in variables:
            res = expand(variables[variable], visiting)
        else:
            res = delimiter + variable + delimiter
        
        visiting.remove(variable)
        
        memo[variable] = res
        return res
    
    def expand(text, visiting):
        n = len(text)
        result = []
        
        i = 0
        while i < n:
            if text[i] == delimiter:
                j = i + 1
                
                while j < n and text[j] != delimiter:
                    j += 1
                
                if j < n:
                    variable = text[i+1:j]
                    result.append(resolve_variable(variable, visiting))
                    i = j + 1
                
                else:
                    result.append(text[i])
                    i += 1
            
            else:
                result.append(text[i])
                i += 1
        
        return "".join(result)
    
    return expand(s, set())
    
    
def resolve(s: str, variables: dict[str, str], delimiter: str = "#") -> str:
    n = len(s)
    res = []
    
    i = 0
    while i < n:
        if s[i] == delimiter:
            j = i + 1
            
            while j < n and s[j] != delimiter:
                j += 1
            
            if j < n:
                var_name = s[i+1:j]
                if var_name in variables:
                    res.append(variables[var_name])
                else:
                    res.append(delimiter + var_name + delimiter)
                i = j + 1
            
            else:
                res.append(s[i])
                i += 1
        
        else:
            res.append(s[i])
            i += 1
    
    return "".join(res)


variables = { "b": "#a#src", "a": "data#c#", "c": "base" }
s = "hello#b#"
print(resolveNested(s, variables))