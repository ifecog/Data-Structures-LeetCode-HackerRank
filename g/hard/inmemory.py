from typing import List

# ------------------- 1️⃣ TrieNode -------------------
class TrieNode:
    def __init__(self):
        self.children = {}          # name -> TrieNode
        self.is_file = False
        self.content = []           # list of strings (efficient append)


# ------------------- 2️⃣ Trie -------------------
class Trie:
    def __init__(self):
        self.root = TrieNode()

    def _traverse(self, path: str, create=False, is_file=False) -> TrieNode:
        """
        Traverses the path and returns the final node.
        If create=True, missing nodes will be created.
        """
        node = self.root
        if path == "/":
            return node

        parts = path.split('/')[1:]

        for part in parts:
            if part not in node.children:
                if not create:
                    return None
                node.children[part] = TrieNode()

            node = node.children[part]

        if create and is_file:
            node.is_file = True

        return node

    # mkdir helper
    def insert_dir(self, path: str):
        self._traverse(path, create=True, is_file=False)

    # file helper
    def insert_file(self, path: str) -> TrieNode:
        return self._traverse(path, create=True, is_file=True)

    # search helper
    def search(self, path: str) -> TrieNode:
        return self._traverse(path, create=False)


# ------------------- 3️⃣ FileSystem -------------------
class FileSystem:
    def __init__(self):
        self.trie = Trie()

    def ls(self, path: str) -> List[str]:
        node = self.trie.search(path)

        # If path is file → return only filename
        if node.is_file:
            return [path.split("/")[-1]]

        # If directory → return sorted children
        return sorted(node.children.keys())

    def mkdir(self, path: str) -> None:
        self.trie.insert_dir(path)

    def addContentToFile(self, filePath: str, content: str) -> None:
        node = self.trie.insert_file(filePath)
        node.content.append(content)

    def readContentFromFile(self, filePath: str) -> str:
        node = self.trie.search(filePath)
        return "".join(node.content)


# ------------------- 4️⃣ Example Usage -------------------
if __name__ == "__main__":
    fs = FileSystem()
    
    # Create directories
    fs.mkdir("/a")
    fs.mkdir("/a/b")
    fs.mkdir("/a/b/c")
    
    # Create file and add content
    fs.addContentToFile("/a/b/c/file.txt", "Hello")
    fs.addContentToFile("/a/b/c/file.txt", " World")
    
    # List directory contents
    print(fs.ls("/"))           # ['a']
    print(fs.ls("/a/b/c"))      # ['file.txt']
    print(fs.ls("/a/b/c/file.txt"))  # ['file.txt'] (file returns itself)
    
    # Read file content
    print(fs.readContentFromFile("/a/b/c/file.txt"))  # Hello World