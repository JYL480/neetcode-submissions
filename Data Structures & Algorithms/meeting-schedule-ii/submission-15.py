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

24/12
- Now what do we do?
- We will have to sort, ad we have 2 list and we put them tgt then we will play with the start list 
- If start < end list then we count +=1 else -=1 , we will get the max of this
- tbere will be a 2 pointer fo rhtis 
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        rooms = 0 

        start = sorted([interval.start for interval in intervals])

        end = sorted([interval.end for interval in intervals])
        
        # We will only ply woth te start
        max_room = 0 

        s = 0 
        e = 0

        for i in range(len(start)):

            if start[s] < end[e]:
                rooms += 1
                s += 1
            else:
                rooms -= 1
                e += 1
            max_room = max(max_room, rooms)

        return max_room













