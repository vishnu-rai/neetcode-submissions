class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        map<int,int> cnt;
        for(int i=0;i<nums.size();i++)
        {
            int d = target-nums[i];
            if(cnt.find(d)!=cnt.end())
                return {cnt[d],i};
            cnt[nums[i]]=i;
        }
        return {};
    }
};
