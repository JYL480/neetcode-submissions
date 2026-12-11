"""
0. what 

1. return list of list of overlapping 
- Hmm Array and soritn huh


def merge(self, intervals: List[List[int]]) -> List[List[int]]:
    res = []



    intervals.sort(key=lambda x: x[0])

    l = intervals[0][0]
    r = intervals[0][1]


    for newl, newr in intervals[1:]: # huh okay I was wondering how to do this
        if newl <= r:
            r = max(r, newr)
            # l still teh same
        else:
            res.append([l, r])
        
            l = newl
            r = newr
            
    # That means you are the lest one aldy
    res.append([l,r])
    return res

4. okay this will be some 2pointer sthickc thingy yah 
- We will see wha thappens
- we l, r equals the fist index first, oh also thery didnt say that it is sorted so we hav edo thta yah using lambda kuku bird

"""

class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        # WE must fockin sort this first
        intervals.sort(key = lambda interval: interval[0])
        res = []

        n = len(intervals)

        minS, minE  = intervals[0]

        for i in range(1, n):
            if intervals[i][0] <= minE: # that means we are overlapping
                minE = max(minE, intervals[i][1] )
            else:
                res.append([minS, minE])
                
                minS = intervals[i][0]
                minE = intervals[i][1] # Yeah i think its like that...
        res.append([minS, minE])
        return res
        







