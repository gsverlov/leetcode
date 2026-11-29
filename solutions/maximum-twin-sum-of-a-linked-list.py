# Maximum Twin Sum of a Linked List
# https://leetcode.com/problems/maximum-twin-sum-of-a-linked-list/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: Optional[ListNode]) -> int:
        list1 = []
        curr = head
        while curr != None:
            list1.append(curr.val)
            curr = curr.next
        print(list1)
        val = len(list1)//2
        list2 = list1[val:len(list1)]
        print(list2)
        max = 0
        for i in range(0, len(list2)):
            list2[i] = list2[i] + list1[len(list2)-i-1]
            if list2[i] > max:
                max =list2[i]
        return max
