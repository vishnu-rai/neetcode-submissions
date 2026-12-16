class Solution {
public:
    vector<vector<string>> groupAnagrams(vector<string>& strs) {
        vector<vector<string>> ans;
        map<string,vector<string>> idx;
        int arr[26]={0};
        string s = strs[0][0]+to_string(int(strs[0][0]));
        for(string str:strs)
        {
            string t="";
            for(char ch:str)
                arr[int(ch)-97]=arr[int(ch)-97]+1;
            for(int i=0;i<26;i++)
            {
                if(arr[i]>0)
                {
                    cout<<arr[i]<<endl;
                    t=t+char(i+97)+to_string(arr[i]);
                }
            }
            for(int i=0;i<26;i++)
                arr[i]=0;
            idx[t].push_back(str);
        }
        for(auto it=idx.begin();it!=idx.end();it++)
            ans.push_back(it->second);
        return ans;
    }
};
