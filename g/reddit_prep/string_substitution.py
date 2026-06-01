"""You are given a template string and a dictionary (map) of values. You need to replace placeholders in the template with their corresponding values from the map.

Example:

Template: "Hello %USER%, welcome to %LOCATION%!"

Map: {"USER": "Ife", "LOCATION": "Lagos"}

Output: "Hello Ife, welcome to Lagos!"""

def render_template(template, values):
    n = len(template)
    res = []
    i = 0
    
    while i < n:
        # Start of the placeholder
        if template[i] == "%":
            j = i + 1
            
            # Find closing %
            while j < n and template[j] != "%":
                j += 1
            
            if j < n:
                key = template[i+1:j]
                
                if key in values:
                    res.append(values[key])
                else:
                    res.append("%" + key + "%")

                i = j + 1
            
            else:
                res.append(template[i])
                i += 1
        
        else:
            res.append(template[i])
            i += 1
    
    return "".join(res)
    
        
template = "Hello %USER%, welcome to %LOCATION%!"
values = {
    "USER": "Ife",
    "LOCATION": "Lagos"
}

print(render_template(template, values))

# Follow-up: Nested Replacements

def render_template_nested(template, values):
    memo = {}
    
    def resolve_key(key, visited):
        if key in memo:
            return memo[key]
        
        # Cycle detection
        if key in visited:
            raise ValueError(f"Cyclic reference detected: {key}")
        
        visited.add(key)
        
        # Missing key
        if key not in values:
            res = "%" + key + "%"
        else:
            res = expand(values[key], visited)
        
        visited.remove(key)
        memo[key] = res
        
        return res
    
    def expand(text, visited):
        res = []
        n = len(text)
        i = 0
        
        while i < n:
            if text[i] == "%":
                j = i + 1
                
                while j < n and text[j] != "%":
                    j += 1
                
                if j < n:
                    key = text[i + 1:j]
                    resolved = resolve_key(key, visited)
                    res.append(resolved)
                    i = j + 1
                else:
                    res.append(text[i])
                    i += 1
            
            else:
                res.append(text[i])
                i += 1