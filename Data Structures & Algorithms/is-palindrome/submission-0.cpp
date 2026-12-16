class Solution {
public:
    bool isPalindrome(string s) {
        string p="";
        for(char ch : s)
            if(ch>='a'&&ch<='z' || ch>='A'&&ch<='Z' || ch>='0'&&ch<='9')
                p=p+ch;
        int r=p.size()-1;
        int l=0;
        while(r>l)
        {
            if(tolower(p[r])!=tolower(p[l]))
                return 0;
            r--;
            l++;
        }
        return 1;
    }
};
