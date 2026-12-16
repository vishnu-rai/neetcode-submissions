class Solution {
public:
    int maxArea(vector<int>& hei) {
        int n=hei.size();
        int l=0,r=n-1;
        int ans=0;
        while(l<r)
        {
            ans=max(ans,((r-l)*min(hei[l],hei[r])));
            if(hei[l]<hei[r])
                l++;
            else
                r--;
        }
        return ans;
    }
};
