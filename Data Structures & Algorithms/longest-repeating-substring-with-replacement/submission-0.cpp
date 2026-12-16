class Solution {
public:
    int characterReplacement(string s, int k) {
        map<char,int> cnt;
        int f=0;
        int l=0,r=0;
        int ans=0;
        while(r<s.size())
        {
            int ch=s[r];
            int len=(r-l)+1;
            cnt[ch]++;
            if(cnt[ch]>f)
                f=cnt[ch];
            if(len-f<=k)
                ans=max(ans,len);
            else
            {
                while(len-f>k)
                {
                    cnt[s[l]]--;
                    l++;
                    len=(r-l)+1;
                }
            }
            r++;
        }
        return ans;
    }
};
