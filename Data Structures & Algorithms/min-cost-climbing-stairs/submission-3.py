class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        a=0
        b=0
        s=0
        for i in range(2,len(cost)+1):
            s=min(a+cost[i-2],b+cost[i-1])
            a=b
            b=s
        return s