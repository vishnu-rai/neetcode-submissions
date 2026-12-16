class Solution {
public:
    vector<vector<int>> ans;
    vector<vector<int>> subsets(vector<int>& nums) {
        vector<int> subset;
        fun(nums,0,subset);
        return ans;
    }
    void fun(vector<int>& nums, int i,vector<int>& subset)
    {
        if(i==nums.size())
        {
            ans.push_back(subset);
            return;
        }
        subset.push_back(nums[i]);
        fun(nums,i+1,subset);
        subset.pop_back();
        fun(nums,i+1,subset);
    }
};
