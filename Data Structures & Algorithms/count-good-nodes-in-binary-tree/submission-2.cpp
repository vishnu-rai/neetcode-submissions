/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */

class Solution {
public:
    int goodNodes(TreeNode* root) {
        return fun(root,-101);
    }
    int fun(TreeNode* root, int m)
    {
        if(root==nullptr)
            return 0;
        int ans=0;
        if(root->val>=m)
        {
            ans=1;
            m=root->val;
        }
        int l =fun(root->left,m);
        int r =fun(root->right,m);
        return ans+l+r;
    }
};
