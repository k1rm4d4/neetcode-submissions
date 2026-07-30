# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None
        p1 = head
        p2 = head.next

        while p2:
            p2_nxt = p2.next if p2 else None
            print(p1.val if p1 else None, p2.val if p2 else None, p2_nxt.val if p2_nxt else None)
            p2.next = p1
            if p1 and p1.next == p2:
                p1.next = None
            p1 = p2
            p2 = p2_nxt

        return p1










