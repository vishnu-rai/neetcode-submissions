class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        
        s=intervals[0][0]
        e=intervals[0][1]
        print(intervals)
        ans=0

        for i in range(1,len(intervals)):
            if intervals[i][0]<e:
                ans+=1
                if e>intervals[i][1]:
                    e=intervals[i][1]
                    s=intervals[i][0]
            else:
                s=intervals[i][0]
                e=intervals[i][1]
        return ans