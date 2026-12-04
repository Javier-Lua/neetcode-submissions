class TreeNode:
    def __init__(self, char: str):
        self.val = char
        self.children = {} # char to node mapping

class WordDictionary:

    def __init__(self):
        self.root = TreeNode("")

    def addWord(self, word: str) -> None:
        curr = self.root

        for char in word:
            if char not in curr.children:
                curr.children[char] = TreeNode(char)
            curr = curr.children[char]

        if "/" not in curr.children:
            curr.children["/"] = TreeNode("/")

    # Relook
    def search(self, word: str, start_node=None, ind_range=None) -> bool:
        if start_node is None:
            start_node = self.root

        if ind_range is None:
            ind_range = (0, len(word))

        if ind_range[0] >= ind_range[1]:
            return "/" in start_node.children

        char = word[ind_range[0]]

        if char == ".":
            for key, child in start_node.children.items():
                if key == "/":
                    continue

                if self.search(word, child, (ind_range[0] + 1, ind_range[1])):
                    return True

            return False

        if char not in start_node.children:
            return False

        return self.search(
            word,
            start_node.children[char],
            (ind_range[0] + 1, ind_range[1])
        )