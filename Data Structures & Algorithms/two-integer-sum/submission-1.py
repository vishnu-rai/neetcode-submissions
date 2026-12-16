from collections import defaultdict
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        data=defaultdict(list)

        for i in range(len(nums)):
            data[nums[i]].append(i)

        for i in range(len(nums)):
            t=target-nums[i]
            l=data[t]
            if len(l)==0:
                continue
            for j in l:
                if i==j:
                    continue
                else:
                    return [i,j]
        return []