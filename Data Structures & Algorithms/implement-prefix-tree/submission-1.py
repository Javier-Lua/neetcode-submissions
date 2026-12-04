# done myself!

class TreeNode:
    def __init__(self, char: str):
        self.char = char
        self.children = {} # character to node mapping

class PrefixTree:

    def __init__(self):
        dummy = TreeNode("")
        self.root = dummy

    def insert(self, word: str) -> None:
        curr = self.root
        for char in word:
            if char not in curr.children:
                curr.children[char] = TreeNode(char)
            curr = curr.children[char]
        curr.children["/"] = TreeNode("/") # Terminate

    def search(self, word: str) -> bool:
        curr = self.root
        for char in word:
            if char in curr.children:
                curr = curr.children[char]
            else:
                return False
        return True if "/" in curr.children else False

    def startsWith(self, prefix: str) -> bool:
        curr = self.root
        for char in prefix:
            if char in curr.children:
                curr = curr.children[char]
            else:
                return False
        return True
        