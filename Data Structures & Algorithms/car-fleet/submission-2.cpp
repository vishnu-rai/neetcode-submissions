class Solution {
public:
    int carFleet(int tgt, vector<int>& pos, vector<int>& spd) {
        vector<pair<int,int>> v;
        for (int i = 0; i < pos.size(); i++) {
            v.push_back({pos[i], spd[i]});
        }
        sort(v.begin(),v.end());
        vector<float> time;
        for(int i=0;i<v.size();i++)
        {
            int d=tgt-v[i].first;
            float t=(float)d/v[i].second;
            time.push_back(t);
        }
        int ans=1;
        float maxt=time[time.size()-1];
        for(int i=time.size()-2;i>=0;i--)
        {
            if(time[i]>maxt)
            {
                ans++;
                maxt=time[i];
            }
        }
        return ans;
    }
};
