"""
0. Lets do this first, I was not able to think this question in my head 
- ofc for a 2 sum question we need to have a hs_map for this yah

4. And eccrythign will be done in a single pass
- If the comp is not in the thing then you will add to the hash map
        hs = {}

        
        for i, num in enumerate(nums):
            comp = target - num

            if num not in hs:
                hs[num] = i
            
            # print(num, )
            if comp in hs and i != hs[comp]:
                return [hs[comp], i]

1. What they want?
- return the indices i and j that usm to the target
and i and j not the same

14/12
- give the index that is equal to target, no repeats.....

"""
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mapping = {num: i for i, num in enumerate(nums)}
        
        res = []
        for i, num in enumerate(nums):
            comp = target - num
            if comp in mapping and mapping[comp] != i:
                return [i, mapping[comp]]

        