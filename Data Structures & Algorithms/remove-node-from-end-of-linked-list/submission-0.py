# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        prev = None
        slow = head
        fast = head
        while fast and n > 0:
            fast = fast.next
            n -= 1 
        
        while fast:
            prev = slow
            slow = slow.next 
            fast = fast.next

        # print("none" if not prev else prev.val)
        # print("none" if not slow else slow.val)
        # print(prev.val)
        # print(slow.val)
        if prev:
            prev.next = slow.next
            return head
        else:
            return slow.next
