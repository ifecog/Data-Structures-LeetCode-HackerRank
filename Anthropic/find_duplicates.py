from collections import defaultdict
import hashlib


def hash_file(filePath: str):
    hasher = hashlib.sha256()
    with open(filePath, "rb") as f:
        while chunk := f.read(8192):
            hasher.update(chunk)
    hasher.hexdigest()


def findDuplicate(paths: list[str]) -> list[list[str]]:
    content_map = defaultdict(list)
    
    for path in paths:
        parts = path.split(' ')
        root = parts[0]
        for file_info in parts[1:]:
            name, content = file_info.split('(')
            content = content[:-1]
            
            full_path = f"{root}/{name}"
            content_map[content].append(full_path)
    
    return [group for group in content_map.values() if len(group) > 1]


def findDuplicate1(paths: list[str]) -> list[list[str]]:
    content_map = defaultdict(list)
    
    for path in paths:
        parts = path.split(' ')
        root = parts[0]
        for file_content in parts[1:]:
            name, content = file_content.split('(')
            content = content[:-1]
            full_path = f"{root}/{name}"
            
            # file_hash = hash_file(full_path)
            file_hash = hashlib.sha256(content.encode()).hexdigest()
            content_map[file_hash].append(full_path)

    return [group for group in content_map.values() if len(group) > 1]