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
    bool isSubtree(TreeNode* root, TreeNode* subRoot) {
        return dfs(root,subRoot);
    }
    bool isSame(TreeNode* p, TreeNode* q)
    {
        if(p==nullptr && q==nullptr)
            return 1;
        if(p==nullptr)
            return 0;
        if(q==nullptr)
            return 0;
        if(p->val!=q->val)
            return 0;
        return isSame(p->left,q->left) && isSame(p->right,q->right);
    }
    bool dfs(TreeNode* root, TreeNode* subRoot)
    {
        stack<TreeNode*> st;
        st.push(root);
        while(!st.empty())
        {
            TreeNode* node = st.top();
            if(isSame(node,subRoot))
                return 1;
            st.pop();
            if(node->right)
                st.push(node->right);
            if(node->left)
                st.push(node->left);
        }
        return 0;
    }
};
