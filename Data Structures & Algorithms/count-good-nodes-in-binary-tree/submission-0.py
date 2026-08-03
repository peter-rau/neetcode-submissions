# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        return self.numGoodNodes(root, -101)
    
    def numGoodNodes(self, node, max):
        nodeVal = node.val

        numGoodNode = 1 if nodeVal >= max else 0
        print('Node: {}, isGood: {}'.format(node.val, numGoodNode > 0))

        if node.left:
            numGoodNode += self.numGoodNodes(node.left, nodeVal if nodeVal > max else max)
        if node.right:
            numGoodNode += self.numGoodNodes(node.right, nodeVal if nodeVal > max else max)

        return numGoodNode