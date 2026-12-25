"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        hashmap = {}

        current = head
        while current:
            copy_current = Node(current.val)
            hashmap[current] = copy_current
            current = current.next

        for original, copies in hashmap.items():
            copies.next = hashmap.get(original.next)
            copies.random = hashmap.get(original.random)

        return hashmap.get(head)


