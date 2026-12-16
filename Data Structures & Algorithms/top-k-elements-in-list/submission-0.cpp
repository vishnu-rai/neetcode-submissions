class Solution {
public:
    vector<int> topKFrequent(vector<int>& nums, int k) {
        map<int,int> count;
        vector<pair<int,int>> cnt;
        for(int n:nums)
            count[n]++;
        for(auto it=count.begin();it!=count.end();it++)
            cnt.push_back({it->first,it->second});
        sort(cnt.begin(),cnt.end(),[](const pair<int,int>& a,const pair<int,int>& b)
        {
            return a.second<b.second;
        });
        vector<int> ans;
        for(int i=cnt.size()-1;i>=0;i--)
        {
            if(k==0)
                break;
            ans.push_back(cnt[i].first);
            k--;
        }
        return ans;
    }
};
