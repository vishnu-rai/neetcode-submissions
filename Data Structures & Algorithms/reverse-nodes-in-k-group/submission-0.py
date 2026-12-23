# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if not head or k<=1:
            return head
        
        dummy = ListNode(0,head)
        group_prev=dummy

        while True:
            kth=group_prev
            c=0

            while kth and c<k:
                kth=kth.next
                c+=1
            
            if not kth:
                break
            
            group_next=kth.next

            prev=group_next
            cur=group_prev.next
            while cur!=group_next:
                nxt=cur.next
                cur.next=prev
                prev=cur
                cur=nxt
            
            new_tail=group_prev.next
            group_prev.next=kth
            group_prev=new_tail
            
        return dummy.next