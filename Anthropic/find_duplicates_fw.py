import hashlib
from collections import defaultdict

def findDuplicate(paths: list[str]) -> list[list[str]]:
    # Phase 1: Group files by size (cheap metadata check)
    size_map = defaultdict(list)
    
    for path in paths:
        parts = path.split(' ')
        root = parts[0]
        
        for file_info in parts[1:]:
            name, content = file_info.split('(')
            content = content[:-1]
            full_path = f"{root}{name}"
            
            # Get file size (os.path.getsize(full_path))
            file_size = len(content)
            size_map[file_size].append((full_path, content))
    
    # Phase 2: Only hash files with duplicate sizes
    content_map = defaultdict(list)
    
    for file_group in size_map.values():
        if len(file_group) > 1:
            for full_path, content in file_group:
                # file_hash = hash_file(full_path)
                file_hash = hashlib.sha256(content.encode()).hexdigest()
                content_map[file_hash].append(full_path)
    
    verified_duplicates = []
    for group in content_map.values():
        if len(group) > 1:
            if verify_duplicates(group):
                verified_duplicates.append(group)
    
    return verified_duplicates


def hash_file(filePath: str):
    hasher = hashlib.sha256()
    with open(filePath, 'rb') as f:
        while chunk := f.read(8192):
            hasher.update(chunk)
    return hasher.hexdigest()


def verify_duplicates(fileList):
    for i in range(1, len(fileList)):
        if not files_identical(fileList[i-1], fileList[i]):
            return False
    return True
    
    
def files_identical(path1, path2):
    with open(path1, 'rb') as f1, open(path2, 'rb') as f2:
        while True:
            chunk1, chunk2 = f1.read(8192), f2.read(8192)
            if chunk1 != chunk2:
                return False
            if not chunk1:
                return True