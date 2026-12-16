class Solution {
public:
    bool searchMatrix(vector<vector<int>>& matrix, int target) {
        int row=matrix.size();
        int col=matrix[0].size();
        int l=0,r=row-1;
        int m;
        while(l<=r)
        {
            m=(r+l)/2;
            if(matrix[m][0]<=target && matrix[m][col-1]>=target)
                break;
            if(matrix[m][0]>target)
                r=m-1;
            else if(matrix[m][0]<target)
                l=m+1;
        }
        l=0,r=col-1;
        while(l<=r)
        {
            int mid=(r+l)/2;
            if(matrix[m][mid]>target)
                r=mid-1;
            else if(matrix[m][mid]<target)
                l=mid+1;
            else if(matrix[m][mid]==target)
                return 1;
        }
        return 0;
    }
};
