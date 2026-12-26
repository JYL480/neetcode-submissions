
"""
0.ofc based on the intuition this will be a heap question yah 

complexity?
- O(N)
- O(N) as well when we heapify this list of thingy
- Oh not the value
- You now what toa yi will try to memorise the

- we will do thsi heap question ah 
- The difffetence with this is that if we want to ahavve top k wiwe will be using the min heap
- Beacause we when pop the root at the top which is the min will be poppoed away which is what we want
- Somehting like that


import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Lets do this stupid question yah, what do they want?  
        # Go overseas loh for fun uh LOL
        min_heap = []
        count = {}
        for num in nums: 
            count[num] = 1 + count.get(num, 0)

        
        # Now thatw ew have t
        for key, count in count.items():
            heapq.heappush(min_heap, (count, key))
        
            if len(min_heap) > k:
                heapq.heappop(min_heap)
        
        return [tu[1] for tu in min_heap]



- Can use some form of min heap for this yah 
- Try not to use their in build function for this!!
- Heapify if o(n) the rest is logn ....

26/12
- We can heapify this yah 
- Urm then we will see what to keep inside
- YOu can have better time complexities but yeah using bucket sort.....

"""

import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        # we will what? WE dont heapigy but we heappush or something
        min_heap = []

        # We need to have the count, and then we will push to min_heap and sort in the min heap based on the count
        count = {}
        for num in nums:
            count[num] = 1 + count.get(num,0) # Will get the num, if not by deafulat == 0 


        for ke, count in count.items():
            heapq.heappush(min_heap, (count, ke))
            
            if len(min_heap) > k: # then we got to heap pop
                heapq.heappop(min_heap)
        print(min_heap)
        return [ke for count, ke in min_heap]


























                                