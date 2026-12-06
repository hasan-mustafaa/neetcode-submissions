# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:

        if not head : return None

        curr = head
        len_list = 1

        while curr.next:
            curr = curr.next
            len_list += 1
        
        shift = k % len_list
        curr.next = head
        curr = curr.next

        for i in range(len_list - shift - 1):
            curr = curr.next

        
        new_head = curr.next
        curr.next = None

        return new_head



        
        