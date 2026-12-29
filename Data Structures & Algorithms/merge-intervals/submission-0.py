class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        ans=[]

        ans.append(intervals[0])
        c=1
        
        for i in range(1,len(intervals)):
            if intervals[i][0]<=ans[c-1][1]:
                ans[c-1][1]=max(intervals[i][1],ans[c-1][1])
            else:
                ans.append(intervals[i])
                c+=1
        return ans