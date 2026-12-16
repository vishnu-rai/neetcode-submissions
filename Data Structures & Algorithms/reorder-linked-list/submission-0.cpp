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
    void reorderList(ListNode* head) {
        ListNode* slow = head;
        ListNode* fast = head->next;
        while(fast && fast->next)
        {
            slow=slow->next;
            fast=fast->next->next;
        }
        ListNode* head2 = slow->next;
        slow->next = nullptr;
        ListNode* prev = nullptr;
        while(head2)
        {
            ListNode* temp = head2->next;
            head2->next = prev;
            prev = head2;
            head2=temp;
        }
        ListNode* first = head;
        ListNode* second = prev;
        while(first && second)
        {
            ListNode* f=first->next;
            ListNode* s=second->next;
            first->next=second;
            second->next=f;
            first=f;
            second=s;
        }
    }
};
