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
    vector<vector<int>> levelOrder(TreeNode* root) {
        vector<vector<int>> lists;
        if(root==nullptr)
            return lists;
        queue<TreeNode*> que;
        que.push(root);
        while(!que.empty())
        {
            int val=que.size();
            vector<int> list;
            for(int i=0;i<val;i++)
            {
                TreeNode* temp = que.front();
                que.pop();
                list.push_back(temp->val);
                if(temp->left)
                    que.push(temp->left);
                if(temp->right)
                    que.push(temp->right);
            }
            lists.push_back(list);
        }
        return lists;
    }
};
