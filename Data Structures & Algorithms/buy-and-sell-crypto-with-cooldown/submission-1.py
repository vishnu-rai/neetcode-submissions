class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        data={}
        n=len(prices)
        if n==1:
            return 0
        if n==2:
            return max(0,prices[1]-prices[0])
        
        def fun(idx,flag):
            if idx>=n:
                return 0
            key=(idx,flag)
            if key in data:
                return data[key]
            
            if flag:
                sell=prices[idx]+fun(idx+2,False)
                hold=fun(idx+1,True)
                data[key]=max(sell,hold)
            else:
                buy=-1*prices[idx]+fun(idx+1,True)
                skip=fun(idx+1,False)
                data[key]=max(buy,skip)
            return data[key]

        return fun(0,False) 