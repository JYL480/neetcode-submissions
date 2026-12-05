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
        n = len(nums)
        subset = []
        res = []

        # Do some DFS shit here
        def dfs(i, subset, total):
            # Ending condition!
            if total == target:
                res.append(subset.copy()) # snapshot if not pointer 
                return 
            # More than conditoin 

            if total > target or i >= n: # reached the end
                return

            # backstep stuff yah 
            subset.append(nums[i])
            dfs(i, subset, total + nums[i])
            
            # WE back step move to next right side and next index, dont add furst
            subset.pop()
            dfs(i + 1, subset, total)


        dfs(0,[],0)
        return res









