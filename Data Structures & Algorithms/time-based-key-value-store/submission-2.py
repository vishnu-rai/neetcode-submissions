from collections import defaultdict
class TimeMap:

    def __init__(self):
        self.data=defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.data[key].append((timestamp,value))
        

    def get(self, key: str, timestamp: int) -> str:
        temp_list = self.data.get(key,[])
        l,r=0,len(temp_list)-1
        ans=""
        while l<=r:
            m=l+((r-l)//2)
            if temp_list[m][0]<=timestamp:
                ans=temp_list[m][1]
                l=m+1
            else:
                r=m-1
        return ans