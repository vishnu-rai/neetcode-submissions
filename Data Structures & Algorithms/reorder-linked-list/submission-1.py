# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow,fast=head,head
        while fast and fast.next:
            slow=slow.next
            fast=fast.next.next

        stack=[]
        cur=slow.next
        slow.next=None

        while cur:
            stack.append(cur)
            cur=cur.next

        tail=head
        while stack:
            nxt=tail.next
            node=stack.pop()
            tail.next=node
            node.next=nxt
            tail=nxt
        