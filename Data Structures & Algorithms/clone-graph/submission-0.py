"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        copiedNode = dict()

        def pathToClone(node):
            if not node:
                return
            if node.val in copiedNode:
                return copiedNode[node.val]

            copy = Node(node.val)
            copiedNode[node.val] = copy
            if node.neighbors == None:
                copy.neighbors = None
            else:
                copy.neighbors = []

            if node.neighbors:
                for n in node.neighbors:
                    copy.neighbors.append(pathToClone(n))

            return copy
        
        return pathToClone(node)
