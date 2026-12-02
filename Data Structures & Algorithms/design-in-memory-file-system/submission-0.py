class FileSystem:
    class Dir:
        def __init__(self):
            self.files = {}
            self.directories = {}

    def __init__(self):
        self.root = self.Dir()        

    def ls(self, path: str) -> list[str]:
        cur = self.root
        if path != "/":
            parts = path.split("/")[1:]
            for i, part in enumerate(parts):
                if i == len(parts)-1 and part in cur.files:
                    return [part]
                else:
                    cur = cur.directories[part]
        return sorted(list(cur.directories.keys()) + list(cur.files.keys()))
    
    def mkdir(self, path: str) -> None:
        # if path is the root we are already done
        cur = self.root
        if path != "/":
            parts = path.split("/")[1:]
            for i, part in enumerate(parts):
                if part not in cur.directories:
                    cur.directories[part] = self.Dir()
                cur = cur.directories[part]

    def addContentToFile(self, filePath: str, content: str) -> None:
        cur = self.root
        if filePath != "/":
            parts = filePath.split("/")[1:]
            for i, part in enumerate(parts):
                if i == len(parts) - 1:
                    # part = fileName, however fileName not guaranteed to exist, create if there is not
                    cur.files[part] = cur.files.get(part, "") + content
                else:
                    # part = directory, guaranteed to exist
                    cur = cur.directories[part]

    def readContentFromFile(self, filePath: str) -> str:
        cur = self.root
        if filePath != "/":
            parts = filePath.split("/")[1:]
            for i, part in enumerate(parts):
                if i == len(parts) - 1:
                    # part = fileName, however fileName not guaranteed to exist, create if there is not
                    return cur.files[part]
                else:
                    # part = directory, guaranteed to exist
                    cur = cur.directories[part]      


# Your FileSystem object will be instantiated and called as such:
# obj = FileSystem()
# param_1 = obj.ls(path)
# obj.mkdir(path)
# obj.addContentToFile(filePath,content)
# param_4 = obj.readContentFromFile(filePath)