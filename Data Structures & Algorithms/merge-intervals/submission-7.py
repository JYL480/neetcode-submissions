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

23/12
- Whats this question, we have to return the overall interval for this!
- We prob would have to draw a number linue to make it clear?
- We will see....

"""

class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        res = []
        # right i have to sort thme out
        intervals.sort(key = lambda interval : interval[0])

        l = intervals[0][0]
        r = intervals[0][1]

        for i in range(1, len(intervals)):
            nl = intervals[i][0]
            nr = intervals[i][1]
            
            if nl <= r:
                r = max(r, nr)
                
                
            elif nl > r:
                res.append([l,r])
                l = nl
                r = nr
                # Then we will put the previous one in side
            
        # Then add the last one
        res.append([l,r])
        return res







