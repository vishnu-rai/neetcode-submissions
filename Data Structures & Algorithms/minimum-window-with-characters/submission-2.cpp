class Solution {
public:
    string minWindow(string s, string t) {
        if(s.size()<t.size())
            return "";

        map<char,int> cnt1,cnt2;

        for(int i=0;i<t.size();i++)
            cnt1[t[i]]++;

        int required = cnt1.size();
        int formed = 0;

        string ans="";
        int l=0,r=0;

        while(r<s.size())
        {
            char c = s[r];
            cnt2[c]++;
            if (cnt1.count(c) && cnt2[c] == cnt1[c])
                formed++;
            while(l<=r && formed==required)
            {
                if (ans == "" || r - l + 1 < ans.size())
                    ans = s.substr(l, r - l + 1);
                char ch = s[l];
                cnt2[ch]--;
                if (cnt1.count(ch) && cnt2[ch] < cnt1[ch])
                    formed--;
                l++;
            }
            r++;
        }
        return ans;
    }
};
