class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        res = []

        def dfs(i, cur, total):
            if total == target:
                res.append(cur.copy())
                return

            if i >= len(nums) or total > target:
                return 

            # Then we will append dfs pop dfs which is the standard backtracking

            cur.append(nums[i])    
            dfs(i, cur, total + nums[i])
            # not inlucding on the right side, total wil remain the same because we never add
            cur.pop()
            dfs(i+1, cur, total)


        dfs(0,[],0)
        return res