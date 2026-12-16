class Solution {
public:
    int lengthOfLongestSubstring(string s) {
        int n=s.size();
        if(n<2)
            return n;
        int l=0,r=1;
        int ans=0;
        map<char,int> count;
        count[s[0]]++;
        while(r<n)
        {
            if(count[s[r]]>0)
            {
                ans=max(ans,r-l);
                while(count[s[r]]>0)
                {
                    count[s[l]]--;
                    l++;
                }
            }
            count[s[r]]++;
            r++;
        }
        ans=max(ans,r-l);
        return ans;
    }
};
