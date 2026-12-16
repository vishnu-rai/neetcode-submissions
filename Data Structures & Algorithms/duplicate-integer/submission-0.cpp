class Solution {
public:
    bool hasDuplicate(vector<int>& nums) {
        map<int,int> cnt;
        for(int i:nums)
        {
            if(cnt.find(i)!=cnt.end())
                return 1;
            cnt[i]=1;
        }
        return 0;
    }
};