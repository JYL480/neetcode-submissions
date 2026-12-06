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

"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key = lambda interval : interval.start)
        # rmb yess!! I know .sort do not return anythin yah 

        # Then we will loop this
        for i in range(1, len(intervals)): # Stargin from 1 yah 
            if intervals[i].start < intervals[i - 1].end:
                return False

        return True
        