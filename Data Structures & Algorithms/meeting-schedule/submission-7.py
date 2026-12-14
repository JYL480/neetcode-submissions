"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end


class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key = lambda interval: interval.start)
        # OKay now its sorted, we can just


        for i in range(1, len(intervals)):
            if intervals[i].start < intervals[i-1].end:
                return False

        return True


Okay these type of question we will have to sort first okay 
- With the use of lambda, take note of this yah!!!
- YEs with overlappign question, same with merge intervals as well
- You have yo sort it first yah

14/12
- anyways this should be simple quesion if you draw it out...l
- RMB THAT WE HAVE TO SORT THIS!!

"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        # Very simple, we just need to sort anc check wheter starting is more than end
        intervals.sort(key = lambda interval: interval.start)

        # okay anways,  ithink we sorted it aldy, then we will for llop

        for i in range(1,len(intervals)):
            if intervals[i-1].end > intervals[i].start:
                return False

        return True
            
