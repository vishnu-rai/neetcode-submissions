class Solution {
public:
    vector<vector<int>> ans;
    vector<vector<int>> combinationSum(vector<int>& nums, int target) {
        vector<int> sub;
        fun(nums,0,target,sub);
        return ans;
    }
    void fun(vector<int>& nums, int i, int t, vector<int>& sub)
    {
        if(t==0)
        {
            ans.push_back(sub);
            return;
        }
        if(i>=nums.size()||t<0)
            return;
        sub.push_back(nums[i]);
        fun(nums,i,t-nums[i],sub);
        sub.pop_back();
        fun(nums,i+1,t,sub);
    }

};
