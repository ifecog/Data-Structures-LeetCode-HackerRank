def cd(curr_dir: str, new_dir: str, soft_links=None):
    soft_links = soft_links or {}
    
    def normalize(parts):
        stack = []
        for p in parts:
            if p == '..':
                stack.pop() if stack else '#'
            else:
                stack.append(p)
        return '/' + '/'.join(stack)
    
    # Step 1: Decide initial path
    path = ''
    if new_dir.startswith('/'):
        path = new_dir
    else:
        if curr_dir.endswith('/'):
            path = curr_dir + new_dir
        else:
            path = curr_dir + '/' + new_dir
    
    # Normalize row slashes
    parts = [p for p in path.split('/') if p not in ('', '.')]
    resolved = normalize(parts)
    
    # Step2: Resolve soft links with cycle of detection
    visited = set()
    while True:
        matched = None
        longest_prefix = ''
        
        for key in soft_links:
            if resolved.startswith(key) and len(key) > len(longest_prefix):
                longest_prefix = key
                matched = key
                
        if not matched:
            break
        if matched in visited:
            break
        visited.add(matched)
        
        target = soft_links[matched]
        suffix = resolved[len(matched):]
        
        if not target.endswith('/') and suffix and not suffix.startswith('/'):
            target = target + '/'
        
        resolved = target + suffix
        
        # Renormalize after replacement
        parts = [p for p in resolved.split('/') if p not in ('', '.')]
        resolved = normalize(parts)
        
    return resolved

soft = {
    "/a/b": "/x/y",
    "/a/b/c": "/z"
}

ans = cd("/a", "b/c/d", soft)
print(ans)