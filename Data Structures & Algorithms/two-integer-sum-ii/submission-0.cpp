class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        vector<int> ans;
        int r=nums.size();
        int l=1;
        while(l<r)
        {
            if(nums[l-1]+nums[r-1]==target)
            {
                ans.push_back(l);
                ans.push_back(r);
                break;
            }
            else if(nums[l-1]+nums[r-1]<target)
                l++;
            else
                r--;
        }
        return ans;
    }
};
