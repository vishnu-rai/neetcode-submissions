class Solution {
public:
    string minWindow(string s, string t) {
        if(s.size()<t.size())
            return "";
        map<char,int> cnt1,cnt2;
        for(int i=0;i<t.size();i++)
            cnt1[t[i]]++;
        string ans="";
        int l=0,r=0;
        while(r<=s.size())
        {
            cnt2[s[r]]++;
            while(l<r)
            {
                int ch=s[l];
                if(cnt1[ch]>0 && cnt2[ch]-1>=cnt1[ch])
                {
                    cnt2[ch]--;
                    l++;
                }
                else if(cnt1[ch]==0)
                    l++;
                else
                    break;
            }
            bool flag = 1;
            for(auto it=cnt1.begin();it!=cnt1.end();it++)
            {
                cout<<it->first<<" "<<it->second<<" "<<cnt1[it->first]<<" "<<cnt2[it->first]<<endl;
                if(cnt2.find(it->first)!=cnt2.end())
                    if(it->second>cnt2[it->first])
                        flag = 0;
            }
            if(flag)
            {
                if(ans == "")
                    ans = s.substr(l, r - l + 1);
                else
                {
                    string temp = s.substr(l, r - l + 1);
                    if(temp.size()<ans.size())
                        ans=temp;
                }
            }
            r++;
        }
        return ans;
    }
};
