# Add Two Numbers
# https://leetcode.com/problems/add-two-numbers/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        count = 1
        x = 0
        while l1 is not None:
            x += l1.val * count
            l1 = l1.next
            count = count * 10
        count = 1
        y = 0
        while l2 is not None:
            y += l2.val * count
            l2 = l2.next
            count = count * 10
      
        z = x + y
        z = str(z)
        reverse = z[::-1]
        print(reverse)
        head = ListNode(int(reverse[0]))
        curr = head
        for i in range(1, len(reverse)):
            temp = ListNode(int(reverse[i]))
            curr.next = temp
            curr = temp
        return head
