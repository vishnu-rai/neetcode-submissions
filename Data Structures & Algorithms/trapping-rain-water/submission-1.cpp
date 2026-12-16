class Solution {
public:
    int trap(vector<int>& hei) {
        int n=hei.size();
        int ans=0;
        int lef[n],rig[n];
        lef[0]=0;
        for(int i=1;i<n;i++)
            lef[i]=max(hei[i-1],lef[i-1]);
        rig[n-1]=0;
        for(int i=n-2;i>=0;i--)
           rig[i]=max(hei[i+1],rig[i+1]);
        for(int i=0;i<n;i++)
        {
            int m = min(lef[i],rig[i]);
            if(hei[i]<m)
                ans=ans+(m-hei[i]);
        } 
        return ans;
    }
};
