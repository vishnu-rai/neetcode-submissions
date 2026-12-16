class Solution {
public:
    int findDuplicate(vector<int>& nums) {
        int i=0;
        int ans = 0;
        while(i<nums.size())
        {
            if(nums[i]==-1)
            {
                ans=i;
                break;
            }
            int j=nums[i];
            nums[i]=-1;
            i=j;
        }
        return ans;
    }
};
