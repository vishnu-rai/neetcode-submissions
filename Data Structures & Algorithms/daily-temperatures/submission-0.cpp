class Solution {
public:
    vector<int> dailyTemperatures(vector<int>& temp) {
        vector<int> ans;
        for(int i=0;i<temp.size();i++)
        {
            bool f=1;
            for(int j=i+1;j<temp.size();j++)
            {
                if(temp[j]>temp[i])
                {
                    ans.push_back(j-i);
                    f=0;
                    break;
                }
            }
            if(f)
                ans.push_back(0);
        }
        return ans;
    }
};
