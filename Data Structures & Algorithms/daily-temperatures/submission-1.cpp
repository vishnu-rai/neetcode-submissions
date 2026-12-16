class Solution {
public:
    vector<int> dailyTemperatures(vector<int>& temp) {
        int n=temp.size();
        vector<int> ans(n);
        for(int i=0;i<n;i++)
            ans[i]=0;
        stack<pair<int,int>> st;
        for(int i=0;i<temp.size();i++)
        {
            if(st.empty())
                st.push({i,temp[i]});
            else if(st.top().second>=temp[i])
                st.push({i,temp[i]});
            else
            {
                while(!st.empty() && st.top().second<temp[i])
                {
                    int idx=st.top().first;
                    ans[idx]=i-idx;
                    st.pop();
                }
                st.push({i,temp[i]});
            }
        }
        return ans;
    }
};
