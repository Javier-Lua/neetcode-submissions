class TreeNode:
    def __init__(self, val):
        self.val = val
        self.children = {}

# Relook
class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TreeNode("")

        # Step 1: Build Trie
        for word in words:
            curr = root

            for char in word:
                if char not in curr.children:
                    curr.children[char] = TreeNode(char)
                curr = curr.children[char]

            curr.children["/"] = TreeNode("/")

        ROWS, COLS = len(board), len(board[0])
        result = set()
        visited = set()

        def dfs(r, c, node, path):
            # Check board boundaries and visited cells
            if (
                r < 0 or r >= ROWS or
                c < 0 or c >= COLS or
                (r, c) in visited
            ):
                return

            char = board[r][c]

            # Stop if the current path isn't in Trie
            if char not in node.children:
                return

            node = node.children[char]
            path += char

            # Found a complete word
            if "/" in node.children:
                result.add(path)

            visited.add((r, c))

            # Explore all four directions
            dfs(r + 1, c, node, path)
            dfs(r - 1, c, node, path)
            dfs(r, c + 1, node, path)
            dfs(r, c - 1, node, path)

            # Backtrack
            visited.remove((r, c))

        # Step 2: Start DFS from every cell
        for r in range(ROWS):
            for c in range(COLS):
                dfs(r, c, root, "")

        return list(result)