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
    int ans=0;
    bool isBalanced(TreeNode* root) {
        int t=fun(root);
        if(ans>1)
            return 0;
        return 1;
    }
    int fun(TreeNode* root){
        if(root==nullptr)
            return 0;
        int l=fun(root->left);
        int r=fun(root->right);
        ans = max(ans,abs(l-r));
        return 1+max(l,r);
    }
};
