/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */

class Solution {
public:
    ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
        ListNode* head = new ListNode();
        ListNode* ans=head;
        int s=0,c=0;
        while(l1 && l2)
        {
            ListNode* temp = new ListNode();
            s=l1->val+l2->val+c;
            c=s/10;
            s=s%10;
            temp->val=s;
            head->next = temp;
            head = temp;
            l1=l1->next;
            l2=l2->next;
        }
        while(l1)
        {
            ListNode* temp = new ListNode();
            s=l1->val+c;
            c=s/10;
            s=s%10;
            temp->val=s;
            head->next = temp;
            head = temp;
            l1=l1->next;
        }
        while(l2)
        {
            ListNode* temp = new ListNode();
            s=l2->val+c;
            c=s/10;
            s=s%10;
            temp->val=s;
            head->next = temp;
            head = temp;
            l2=l2->next;
        }
        if(c>0)
        {
            ListNode* temp = new ListNode();
            temp->val=c;
            head->next = temp;
            head = temp;
        }
        ans = ans->next;
        return ans;
    }
};
