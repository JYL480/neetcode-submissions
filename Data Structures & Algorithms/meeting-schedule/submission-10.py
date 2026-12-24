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

24/12
- Yah we prob have to sort this loh
- If the end > start, the return false something like this

"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:

        # we will sort this first
        intervals.sort(key = lambda interval : interval.start)

        # OKay now we have sorted , i guess we will go through loh
        if len(intervals) == 0 :
            return True

        start = intervals[0].start
        end = intervals[0].end

        for i in range(1, len(intervals)):
            if end > intervals[i].start:
                return False
            # Then we update ig
            start =  intervals[i].start
            end = intervals[i].end

        return True













