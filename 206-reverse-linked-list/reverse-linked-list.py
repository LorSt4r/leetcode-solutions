# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

from typing import Optional


class Solution:
    def reverseList(self, head: Optional["ListNode"]) -> Optional["ListNode"]:
        previous = None
        current = head
        while current is not None:
            nxt = current.next
            current.next = previous
            previous = current
            current = nxt
        return previous
