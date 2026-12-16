class Solution {
public:
    int minEatingSpeed(vector<int>& piles, int h) {
        sort(piles.begin(),piles.end());
        int m = piles[piles.size()-1];
        int l=1,r=m;
        int ttime = m+1;
        int ans=m+1;
        while(l<=r)
        {
            int mid = (l+r)/2;
            int time=0;
            for(int i=0;i<piles.size();i++)
            {
                double temp = piles[i];
                time+=ceil(temp/mid);
            }
            if(time<=h)
            {
                r=mid-1;
                ans = min(ans,mid);
            }
            else
                l=mid+1;
        }
        return ans;
    }
};
