"""
      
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

1. return a combination not permuation yah 
- This is a backtracking question yah!! 

4. Left and right will determine whether you can add to tleft or right yah
- WHihc is cool!
- So we will do what now?
some recusrive dfs

"""

class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        n = len(nums)
        res = []
        # Okay we need to pass in 3 things, the index, [] list of the subset and the total value, some top down thingy 
        def dfs(i, subset, total):

            # ending condition!
            if total == target:
                res.append(subset.copy()) 
                return

            if total > target or i >= n:
                return



            # Anyways now waht we will do the thingy 
            # We will backtrack this shit
            subset.append(nums[i])
            dfs(i , subset, total + nums[i])

            subset.pop()
            dfs(i + 1, subset, total)


        dfs(0,[],0)
        return res    




