"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        tail=head
        ans=Node(0)
        cur=ans
        data={}

        while tail:
            temp=Node(tail.val)
            data[tail]=temp
            cur.next=temp
            cur=cur.next
            tail=tail.next

        tail=head
        cur=ans.next
        while tail:
            if tail.random==None:
                cur.random=None
            else:
                cur.random=data[tail.random]
            cur=cur.next
            tail=tail.next
        return ans.next