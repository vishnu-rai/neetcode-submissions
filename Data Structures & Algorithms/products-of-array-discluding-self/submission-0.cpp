class Solution {
public:
    vector<int> productExceptSelf(vector<int>& nums) {
        vector<int> ans;
        int n = nums.size();
        int l[n];
        int r[n];
        l[0]=nums[0];
        r[n-1]=nums[n-1];
        for(int i=1;i<n;i++)
            l[i]=l[i-1]*nums[i];
        for(int i=n-2;i>=0;i--)
            r[i]=r[i+1]*nums[i];
        for(int i=0;i<n;i++)
        {
            if(i==0)
                ans.push_back(r[i+1]);
            else if(i==n-1)
                ans.push_back(l[i-1]);
            else
                ans.push_back(l[i-1]*r[i+1]);
        }
        return ans;
    }
};
