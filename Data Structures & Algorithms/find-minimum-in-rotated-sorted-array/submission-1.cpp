class Solution {
public:
    int findMin(vector<int> &nums) {
        int len = nums.size();
        if(len==1)
            return nums[0];
        if(nums[0]<nums[1]&&nums[0]<nums[len-1])
            return nums[0];
        if(nums[len-1]<nums[len-2]&&nums[len-1]<nums[0])
            return nums[len-1];
        int r=len-1;
        int l=0;
        int ans=0;
        while(l<=r)
        {
            int m=(l+r)/2;
            if(nums[m]<nums[m+1]&&nums[m]<nums[m-1])
            {
                ans=nums[m];
                break;
            }
            if(nums[m]>nums[r])
                l=m+1;
            else
                r=m-1;
        }
        return ans;
    }
};
