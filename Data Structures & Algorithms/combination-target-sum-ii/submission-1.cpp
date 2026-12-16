class Solution {
public:
    vector<vector<int>> ans;
    vector<vector<int>> combinationSum2(vector<int>& candidates, int target) {
        sort(candidates.begin(),candidates.end());
        vector<int> sub;
        fun(candidates,0,target,sub);
        return ans;
    }
    void fun(vector<int>& nums, int idx, int t, vector<int>& sub)
    {
        if(t==0)
        {
            ans.push_back(sub);
            return;
        }
        if(idx>=nums.size()||t<0)
            return;
        int prev=-1;
        for(int i=idx;i<nums.size();i++)
        {
            if(prev==nums[i])
                continue;
            sub.push_back(nums[i]);
            fun(nums,i+1,t-nums[i],sub);
            sub.pop_back();
            prev=nums[i];
        }
    }
};
