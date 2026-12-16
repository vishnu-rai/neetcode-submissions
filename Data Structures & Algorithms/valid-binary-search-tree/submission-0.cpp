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
    bool isValidBST(TreeNode* root) {
        return fun(root,-2000,2000);
    }
    bool fun(TreeNode* root, int l, int r)
    {
        if(root==nullptr)
            return 1;
        if(not(root->val<r and root->val>l))
            return 0;
        return (fun(root->left,l,root->val) and fun(root->right,root->val,r));
    }
};
