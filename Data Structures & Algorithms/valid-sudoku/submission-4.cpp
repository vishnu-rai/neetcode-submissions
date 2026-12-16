class Solution {
public:
    bool isValidSudoku(vector<vector<char>>& board) {
        int arr[9]={0};
        for(int i=0;i<9;i++)
        {
            for(int j=0;j<9;j++)
            {
                if(board[i][j]=='.')
                    continue;
                int n=int(board[i][j])-49;
                if(arr[n]>0)
                    return 0;
                arr[n]++;
            }
            for(int j=0;j<9;j++)
                arr[j]=0;
        }
        cout<<"one"<<endl;
        for(int i=0;i<9;i++)
        {
            for(int j=0;j<9;j++)
            {
                if(board[j][i]=='.')
                    continue;
                int n=int(board[j][i])-49;
                if(arr[n]>0)
                    return 0;
                arr[n]++;
            }
            for(int j=0;j<9;j++)
                arr[j]=0;
        }
        cout<<"two"<<endl;
        int s=0,t=0;
        for(int k=0;k<9;k++)
        {
            t=(k*3)%9;
            s=(k/3)*3;
            cout<<k<<" "<<s<<" "<<t<<endl;
            for(int i=s;i<s+3;i++)
            {
                for(int j=t;j<t+3;j++)
                {
                    if(board[i][j]=='.')
                        continue;
                    int n=int(board[i][j])-49;
                    if(arr[n]>0)
                        return 0;
                    arr[n]++;
                }
            }
            for(int j=0;j<9;j++)
                arr[j]=0;
        }
        cout<<"three"<<endl;
        return 1;
    }
};
