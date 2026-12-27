"""
0.  Okay, I each window or wa want to get what?
- So if it was a non sorted array, we want to get the max as the thing is gettingbigger
- THen we can use a monotonic stack for this 
- But we have to remove from the leeft
- So a stack and you can also remmove from the left is deque :)
- What is the deque, is a double sided queue which you can appenedleft and popleft

skip

4. Pattern?
- Using deque
- Somthing liek tha t
from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l = 0 
        r = 0 
        res = []
        q = deque()

        # So we will have the q thingy here?
        while r < len(nums): # As we wlong we alesser
            while q and nums[q[-1]] < nums[r]:
                q.pop()

            q.append(r)
            
            # Okay if we are oustife of the range of the window
            if l > q[0]:
                q.popleft()

            if r + 1 >= k: # We are in a valid window, meaning we dont do 0, 1 if k = 3, after here form now on it will be valud after r = 2  
                m_v = nums[q[0]]
                res.append(m_v)

                l += 1
            r += 1

        return res


- We are creating a monotonic decreasing stack, such the left will always be the bieggest index!!
- WE are placing indices within the q = deque yah
- THen we will move and append when we hav the right window size etc

27/12
- We will use monotonic decreasing q , we only want to store large things
- in this q will store the index, so that we can adhere to the window size
- if the left index most is < l, then past the window size then we pop left that is why we use this 
- 




"""

from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        q = deque()

        l, r = 0,0 
        res = []

        while r < len(nums):
            
            # if not the thing that we want
            while q and nums[q[-1]] < nums[r]:
                q.pop()

            q.append(r)

            # now if q left most is moving past the range
            if q[0] < l : #meaing the window movinf right
                q.popleft()

            # now if we have valid size
            if ( r + 1) >= k: # valid window , then we tale the max is the most left
                res.append(nums[q[0]])

                # Then we move left up 
                l += 1 # used aldy so we just moev up 
            
            r += 1 # This wil lhave to keep moving up 

        return res






