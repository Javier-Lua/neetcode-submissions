from collections import deque

class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        queue = deque()
        visited = set()
        for word in wordDict:
            if s.startswith(word):
                queue.append(len(word)) # starting index
        while queue:
            start_ind = queue.popleft()
            curr = s[start_ind:]
            if start_ind == len(s):
                return True
            for word in wordDict:
                if curr.startswith(word) and not (start_ind, word) in visited:
                    queue.append(start_ind + len(word))
                    # To prevent visiting the same letter FOR THE SAME STATE
                    # the word can still be used more than once
                    visited.add((start_ind, word))
        return False