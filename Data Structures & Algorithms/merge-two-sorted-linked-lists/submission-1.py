# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        node_1 = list1
        node_2 = list2
        answer = None

        if node_1 is None:
            return node_2
        if node_2 is None:
            return node_1


        if node_1.val < node_2.val:
            answer = node_1
            node_1 = node_1.next
        else:
            answer = node_2
            node_2 = node_2.next
        
        prev_node = answer

        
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
        
        return answer
            

        
                

            


                
        


        