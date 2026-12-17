# IMPORTANT: The algorithm partitions all valid combinations into two mutually exclusive categories: 
# 1. Combinations containing at least one copy of the current number. 
# 2. Combinations containing zero copies of the current number.

class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        
        def helper(candidates, target):
            if target == 0:
                return [[]]
            if not candidates or candidates[0] > target:
                return []
            
            # 1. Include candidates[0]
            include = helper(candidates[1:], target - candidates[0])
            
            # 2. Exclude candidates[0] and skip all identical values
            idx = 1
            while idx < len(candidates) and candidates[idx] == candidates[0]:
                idx += 1
            exclude = helper(candidates[idx:], target)
            
            return [comb + [candidates[0]] for comb in include] + exclude
            
        return helper(candidates, target)
