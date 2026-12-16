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
    int goodNodes(TreeNode* root) {
        if(root==nullptr)
            return 0;
        fun(root,-101);
        return ans;
    }
    void fun(TreeNode* root, int m)
    {
        if(root==nullptr)
            return;
        int t=m;
        if(root->val>=m)
        {
            ans++;
            t=root->val;
        }
        if(root->left)
            fun(root->left,t);
        if(root->right)
            fun(root->right,t);
    }
};
