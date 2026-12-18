# More doable out of the other backtracking problems

class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        digit_map = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }
        if not digits:
            return []
        elif len(digits) == 1:
            res = []
            letters = digit_map[digits[0]]
            for letter in letters:
                res.append(letter)
            return res
        else:
            smaller = self.letterCombinations(digits[1:])
            res = []
            for comb in smaller:
                letters = digit_map[digits[0]]
                for letter in letters:
                    res.append(letter + comb)
            return res