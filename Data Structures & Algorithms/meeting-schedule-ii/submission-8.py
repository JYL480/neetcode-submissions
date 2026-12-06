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

"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        # sort() will not return 
        # sorted() will return something yah 
        # We can use some 2 pointer tech for this yah 

        # we will have to sort again yah 
        start = sorted(interval.start for interval in intervals)
        # Oh we are not osring ths list, but we have some values 

        end = sorted(interval.end for interval in intervals)

        # Now that we have 2 of them yah, then wad 
        count = 0 
        # THen we compare
        s, e = 0,0
        res = 0 
        while s < len(start):
            if start[s] < end[e]:
                count += 1
                s +=1 
                res = max(res, count)
                print(res)
            elif start[s] >= end[e]:
                count -=1
                e += 1
        
        
        return res












