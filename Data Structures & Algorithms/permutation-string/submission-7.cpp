class Solution {
public:
    bool checkInclusion(string s1, string s2) {
        if(s2.size()<s1.size())
            return 0;
        int cnt[26]={0};
        int z = 0;
        for(int i=0;i<s1.size();i++)
        {
            int idx=((int)s1[i])-97;
            if(cnt[idx]==0)
                z++;
            cnt[idx]++;
        }
        int l=0,r=0;
        while(r<s2.size())
        {
            int len=(r-l)+1;
            if(len<=s1.size())
            {
                int idx=((int)s2[r])-97;
                if(cnt[idx]==0)
                    z++;
                else if(cnt[idx]==1)
                    z--;
                cnt[idx]--;
                r++;
            }
            if(len>s1.size())
            {
                int idx=((int)s2[l])-97;
                if(cnt[idx]==0)
                    z++;
                else if(cnt[idx]==-1)
                    z--;
                cnt[idx]++;
                l++;
            }
            if (z == 0 && (r - l) == s1.size())
                return 1;
        }
        return 0;
    }
};
