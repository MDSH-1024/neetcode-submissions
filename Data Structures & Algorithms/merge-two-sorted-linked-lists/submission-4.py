# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        node_1 = list1
        node_2 = list2
        dummy = ListNode()
        prev_node = dummy

        
        while node_1 is not  None and node_2 is not None:
            if node_1.val < node_2.val:
                prev_node.next = node_1
                prev_node = node_1
                node_1 = node_1.next
            else:
                prev_node.next = node_2
                prev_node = node_2
                node_2 = node_2.next
        
        if node_1 is None:
            prev_node.next = node_2
        else:
            prev_node.next = node_1
        
        return dummy.next
            

        
                

            


                
        


        