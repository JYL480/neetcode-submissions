"""
0. THis is another backtracaking question yah!! Very cool!!1
Prob will loop through all the numbers and we will have subset which contains what is aldy inside

Can have not in then you append 1?

The addition of num will happen in the for loop inside!!
        res = []
        n = len(nums)

        def dfs(subset): # subset will store the being used up thingy
            print(subset)
            if len(subset) == n:
                res.append(subset.copy()) # This takes a snapshot, we are pointing in a pointer ahh okay
                return 

            # Then here will be the thingy dfs thingy

            for num in nums:

                
                if num in subset:
                    continue

                subset.append(num)
                dfs(subset)
                subset.pop()
        
        
    
        subset = []
        dfs(subset)
    
        return res


"""

class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        # This is a common back tracking question ya 
        subset = []
        res = []
        n = len(nums)
        def dfs(subset):
            # Ending conditin
            if len(subset) == n:
                res.append(subset.copy())
                return 
            
            # Anythinge lse?
            for num in nums:
                if num in subset: # meaning not chosen yet can use
                    continue

                subset.append(num)
                dfs(subset)
                subset.pop()

            
        dfs([])
        return res










