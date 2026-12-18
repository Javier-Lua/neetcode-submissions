class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        
        # backtrack works on two partitions splitting s in two per call
        def backtrack(start, path):
            if start == len(s):
                res.append(path.copy())
            else:
                for end in range(start, len(s)):
                    if self.isPali(s[start:end + 1]):
                        path.append(s[start:end + 1])
                        backtrack(end + 1, path)
                        path.pop() 
                        # Remove after recursive call to not contaminate other calls

        backtrack(0, [])
        
        return res

    def isPali(self, string):
        p1, p2 = 0, len(string) - 1
        while p1 < p2:
            if string[p1] == string[p2]:
                p1 += 1
                p2 -= 1
            else:
                return False
        return True

    