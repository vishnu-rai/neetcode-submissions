class Solution {
public:
    bool checkInclusion(string s1, string s2) {
        if(s2.size()<s1.size())
            return 0;
        int cnt[26]={0};
        for(int i=0;i<s1.size();i++)
        {
            int idx=((int)s1[i])-97;
            cnt[idx]++;
        }
        int l=0,r=0;
        while(r<=s2.size())
        {
            int len=(r-l)+1;
            if(len<=s1.size())
            {
                int idx=((int)s2[r])-97;
                cnt[idx]--;
                r++;
            }
            if(len>s1.size())
            {
                int idx=((int)s2[l])-97;
                cnt[idx]++;
                l++;
            }
            int flag =1;
            for(int i:cnt)
                if(i!=0)
                    flag=0;
            if(flag && len == s1.size())
                return 1;
        }
        return false;
    }
};
