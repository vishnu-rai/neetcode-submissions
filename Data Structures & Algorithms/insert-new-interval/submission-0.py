class Solution:
    def insert(self, itv: List[List[int]], new: List[int]) -> List[List[int]]:
        n=len(itv)
        ans=[]
        m1=new[0]
        m2=new[1]
        flag = False
        for i in range(n):
            if m1>itv[i][1]:
                ans.append(itv[i])
            elif m2<itv[i][0]:
                if not flag:
                    ans.append([m1,m2])
                    flag=True
                ans.append(itv[i])
            else:
                m1=min(m1,itv[i][0])
                m2=max(m2,itv[i][1])
        if not flag:
            ans.append([m1,m2])
        return ans
