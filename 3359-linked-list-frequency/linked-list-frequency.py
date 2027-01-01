# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
from collections import Counter
class Solution:
    def frequenciesOfElements(self, head: Optional[ListNode]) -> Optional[ListNode]:
        vals = []
        temp = head
        while temp is not None:
            vals.append(temp.val)
            temp = temp.next
        if len(vals) < 1:
            return None
        out = ListNode()
        temp = out
        for i in Counter(vals).values():
            newnode = ListNode()
            newnode.val = i
            newnode.next = None
            temp.next = newnode
            temp = temp.next
        return out.next