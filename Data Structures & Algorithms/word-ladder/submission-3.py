# Did myself!

from collections import deque

class Node:
    def __init__(self, word):
        self.word = word
        self.neighbours = []

    def connect(self, node):
        self.neighbours.append(node)

class Solution:
    def canConnect(self, w1, w2):
        # differ by position, not num of unique characters
        pos, differ = 0, 0
        while pos < len(w1):
            c1, c2 = w1[pos], w2[pos]
            if c1 != c2:
                differ += 1
            pos += 1
        return differ == 1

    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        # endWord is in the wordList, beginWord is not in the wordList
        # Form a graph where a directed edge (frm, to) is from starting word to transformed word
        # Run visited BFS from beginWord and return length of path upon first termination
        nodes = {}
        wordList.append(beginWord)
        wordList = list(set(wordList))
        for word in wordList:
            nodes[word] = Node(word)
        for i, word in enumerate(wordList):
            j = 0
            while j < len(wordList):
                if j != i:
                    if self.canConnect(word, wordList[j]):
                        n1, n2 = nodes[word], nodes[wordList[j]]
                        n1.connect(n2)
                        n2.connect(n1) # Undirected as we don't know which direction reaches the endWord faster
                j += 1
        parent = nodes[beginWord]
        queue = deque([(parent, 1)]) # (node, path_length)
        visited = set([parent])
        while queue:
            curr, path_length = queue.popleft()
            if curr.word == endWord:
                return path_length
            for nd in curr.neighbours:
                if not nd in visited:
                    queue.append((nd, path_length + 1))
                    visited.add(nd)
        return 0
                 
