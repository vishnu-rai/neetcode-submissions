class Solution {
public:
    int maxProfit(vector<int>& pr) {
        int n = pr.size();
        int ans = 0;
        int m=pr[n-1];
        for(int i=n-2;i>=0;i--)
        {
            if(pr[i]<m)
                ans = max(ans,m-pr[i]);
            m=max(pr[i],m);
        }
        return ans;
    }
};
