# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        cur=head
        l=0
        while cur:
            l+=1
            cur=cur.next
            
        if l==1:
            return None
        if l==n:
            return head.next

        pos=l-n
        tail=head
        i=1
        while i<pos:
            tail=tail.next
            i+=1

        if tail.next and tail.next.next==None:
            tail.next=None
        elif tail.next.next:
            tail.next=tail.next.next
        return head