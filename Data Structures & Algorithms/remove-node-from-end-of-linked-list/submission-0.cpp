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
    ListNode* removeNthFromEnd(ListNode* head, int n) {
        int len = 0;
        ListNode* first = head;
        ListNode* ans = head;
        while(head)
        {
            len++;
            head=head->next;
        }
        if(len-n==0)
            return first->next;
        int d=len-n;
        while(d>1)
        {
            first=first->next;
            d--;
        }
        first->next=first->next->next;
        return ans;
    }
};
