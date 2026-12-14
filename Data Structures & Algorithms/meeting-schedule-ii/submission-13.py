"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end


class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # sort() will not return 
        # sorted() will return something yah 
        # We can use some 2 pointer tech for this yah 

        start = sorted([interval.start for interval in intervals])
        end = sorted([interval.end for interval in intervals])
        
        n = len(start)

        l = 0
        r = 0
        count = 0
        res = 0 
        
        while l < n:
            
            if start[l] < end[r]:
                count += 1
                l +=1

            else:
                count -=1
                r += 1

            res = max(res, count)

        return res
        


0. Sort first htne if have conflict then plus a new room?
- We will have 2 differnet array for ths yah 
- If Not more than end, then we keep increasing hte roomm....
- Oh some 2 pointer shirt 

"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start = sorted([interval.start for interval in intervals])
        end = sorted([interval.end for interval in intervals])


        l = 0
        r = 0
        rooms = 0
        count = 0
        while l < len(start):
            if start[l] < end[r]:
                rooms +=1
                count = max(count, rooms)

                l += 1

            else:
                rooms -=1
                r+=1


        return count





