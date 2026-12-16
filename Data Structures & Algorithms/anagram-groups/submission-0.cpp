class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        vector<vector<string>> ans;
        map<string,int> idx;
        int i=0;
        for(string s:strs)
        {
            string str=s;
            sort(s.begin(),s.end());
            auto it = idx.find(s);
            if(it!=idx.end())
                ans[it->second].push_back(str);
            else
            {
                idx[s]=i;
                ans.push_back({str});
                i++;
            }
            
        }
        return ans;
    }
};
