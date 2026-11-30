# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        n = 0
        node = head
        if not head:
            return False
        if not head.next:
            return False
        slow = node
        fast = node.next
        while slow and fast:
            if slow == fast:
                return True
            if slow.next and fast.next and fast.next.next:
                slow = slow.next
                fast = fast.next.next
            else:
                return False
        return False