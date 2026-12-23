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

23/12
- WHa ti shtis, the want a combination sum for this!!
- So we are still doing backtracking yah

"""

class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        total = 0
        n = len(nums)
        def dfs(i, subset, total):
            # Stopping condition first 
            # WHich will be 
            if total == target:
                res.append(subset.copy()) 
                return 
            if total > target or i >= n:
                return 

            # Another if we are out of bounds
            # I dk wbnoaut htis one 

            # oay then we will for loop
            # Wwe adont have to for loop 
            subset.append(nums[i])
            dfs(i, subset, total+nums[i])
            subset.pop()
            dfs(i +1, subset, total)

        dfs(0, [] , 0)
        return res























