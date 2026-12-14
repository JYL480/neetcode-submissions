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



"""

from collections import deque
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        l, r = 0,0
        # meanign wad?
        q = deque()
        res = []
        while r < len(nums):

            # We will pop' when we dont have decreasemonotic queue
            while q and nums[q[-1]] < nums[r]:
                q.pop()

            q.append(r) 

            # Okay then we will have 

            # if outside of range when moving 
            # Because when we use that data, we gonna move up l+= 1, so if this is true, we will popleft()
            if l > q[0]:
                q.popleft()

            # now then we take the asnwer 
            if r +1 >= k:
                # Then we will 
                res.append(nums[q[0]])
                l += 1
            r +=1 
        return res
