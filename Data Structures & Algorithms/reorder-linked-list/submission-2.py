# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        curr = head

        while curr:
            n = curr.next
            curr.next = prev
            prev = curr
            curr = n

        return prev

    def reorderList(self, head: Optional[ListNode]) -> None:
        # find midpoint leaning right
        prev = ListNode()
        prev.next = head
        slow = head 
        fast = head
        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next
        
        if fast:
            prev = prev.next
            slow = slow.next

        # reverse back half linked list
        prev.next = self.reverseList(slow)

        left = head
        right = prev.next
        while right:
            nextLeft = left.next
            nextRight = right.next
            left.next = right
            right.next = nextLeft
            prev.next = nextRight

            left = nextLeft
            right = nextRight

        # print(left.val)
        # print(left.next.val)
        # print(prev.val)
        # print(prev.next.val)
        # print(right.val)

        if left != prev:
            prev.next = left
            left.next = None
