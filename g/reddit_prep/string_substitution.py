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

    def resolve_key(key, visiting):

        if key in memo:
            return memo[key]

        if key in visiting:
            raise ValueError(f"Cycle detected: {key}")

        visiting.add(key)

        if key not in values:
            result = "%" + key + "%"
        else:
            result = expand(values[key], visiting)

        visiting.remove(key)

        memo[key] = result

        return result

    def expand(text, visiting):

        res = []
        i = 0

        while i < len(text):

            if text[i] == "%":

                j = i + 1

                while j < len(text) and text[j] != "%":
                    j += 1

                if j < len(text):
                    key = text[i + 1:j]
                    res.append(resolve_key(key, visiting))
                    i = j + 1
                else:
                    res.append(text[i])
                    i += 1

            else:
                res.append(text[i])
                i += 1

        return "".join(res)

    return expand(template, set())

template = "%GREETING%"
values = {
    "USER": "Ife",
    "LOCATION": "Lagos",
    "GREETING": "Hello %USER%, welcome to %LOCATION%!"
}
print(render_template_nested(template, values))
