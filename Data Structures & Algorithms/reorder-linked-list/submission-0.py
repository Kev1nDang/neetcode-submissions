# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        n = 0
        curr = head
        dic = {}
        while curr:
            dic[n] = curr
            n += 1
            curr = curr.next
        decrement = 1
        for i in range((len(dic)-1)//2):
            dic[i].next = dic[n-1-i]
            dic[n-i-1].next = dic[i+1]

        dic[n//2].next = None

            

    
        

            

        