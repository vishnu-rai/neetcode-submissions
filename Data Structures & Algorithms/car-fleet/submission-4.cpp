class Solution {
public:
    int carFleet(int tgt, vector<int>& pos, vector<int>& spd) {
        vector<pair<int,int>> v;
        for (int i = 0; i < pos.size(); i++) {
            v.push_back({pos[i], spd[i]});
        }
        sort(v.begin(),v.end());
        int ans=0;
        double maxt=0.0;
        for(int i=v.size()-1;i>=0;i--)
        {
            int d=tgt-v[i].first;
            double t=(double)d/v[i].second;
            if(t>maxt)
            {
                ans++;
                maxt=t;
            }
        }
        return ans;
    }
};
