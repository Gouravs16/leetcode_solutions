 # Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        # Create a dummy node to act as the start of the merged list
        dummy = ListNode()
        current = dummy
        
        # Pointer for list1 and list2
        p1 = list1
        p2 = list2
        
        # Traverse both lists until one is exhausted
        while p1 and p2:
            if p1.val <= p2.val:
                current.next = p1
                p1 = p1.next
            else:
                current.next = p2
                p2 = p2.next
            current = current.next
            
        # Attach the remaining elements from whichever list is not empty
        if p1:
            current.next = p1
        elif p2:
            current.next = p2
            
        return dummy.next