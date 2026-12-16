class Solution {
public:
    int findDuplicate(vector<int>& nums) {
        int ans=0,fast=0,slow=0;
        while(true)
        {
            ans=nums[ans];
            fast=nums[nums[fast]];
            if(ans==fast)
                break;
        }
        while(true)
        {
            ans=nums[ans];
            slow=nums[slow];
            if(slow==ans)
                break;
        }
        return ans;
    }
};
