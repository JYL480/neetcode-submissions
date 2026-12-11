"""
class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        n = len(nums)
        res = []
        subset = []

        # Will pass the total, so can add up 
        def dfs(i, subset, total): # Will prob pass in teh index for this yah 

            # Ending condition 
            if total == target:
                res.append(subset.copy())
                return 

            # Right the ending 
            if total > target or i >= n:
                return

            subset.append(nums[i])
            dfs(i, subset, total+ nums[i])
            subset.pop()
            dfs(i+1, subset, total) # Something like thso 

        dfs(0,[],0)
        return res



1. return a combination not permuation yah 
- This is a backtracking question yah!! 

4. Left and right will determine whether you can add to tleft or right yah
- WHihc is cool!
- So we will do what now?
some recusrive dfs

RIGHT add new things 
LEFT add teh same index item yah!!


Will be left firts mah
then right 

"""

class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        subset = []
        n = len(nums)
        res = []

        def dfs(i, subset, total_sum):
            # ending condition 
            if i >= n or total_sum > target:
                return
            
            if total_sum == target:
                res.append(subset.copy()) # It is a reference pointer to this yah we are taking a snapshot
                return 
        
            # urm what now?
            subset.append(nums[i])
            dfs(i, subset, total_sum + nums[i] ) # 

            # back track, we are adding the next index
            subset.pop()
            dfs(i + 1, subset, total_sum)


        dfs(0, [], 0 )

        return res








