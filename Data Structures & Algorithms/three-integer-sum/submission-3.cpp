class Solution {
public:
    vector<vector<int>> threeSum(vector<int>& nums) {
        sort(nums.begin(),nums.end());
        vector<vector<int>> ans;
        unordered_map<string,int> count;
        int n = nums.size();
        for(int i=0;i<n-2;i++)
        {
            if(i>0 && nums[i]==nums[i-1])
                continue;
            int l=i+1;
            int r=n-1;
            while(l<r)
            {
                if(nums[l]+nums[r]+nums[i]==0)
                {
                    string s = to_string(nums[i])+to_string(nums[l])+to_string(nums[r]);
                    if(count.find(s)==count.end())
                    {
                        ans.push_back({nums[i],nums[l],nums[r]});
                        count[s]++;
                    }
                    l++;
                    r--;
                }
                else if(nums[l]+nums[r]+nums[i]<0)
                    l++;
                else
                    r--;
            }
        }
        return ans;
    }
};
