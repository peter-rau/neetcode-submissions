# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        return self.depth(root, 0)
    
    def depth(self, node, level):
        if not node:
            return level
        
        thisLevel = level + 1

        leftLevel = self.depth(node.left, thisLevel)
        rightLevel = self.depth(node.right, thisLevel)
        print('current: {}, left: {}, right: {}'.format(level, leftLevel, rightLevel))

        return max(leftLevel, rightLevel)