# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        """


        """
        node = self.hasTargetNodes(root, p, q)
        #print('root node: {}, ancestor node: {}'.format(root.val, node.val if node else None))
        return node

    
    def hasTargetNodes(self, node, p, q):
        #print('node: {}'.format(node.val if node else None))
        if not node:
            return None

        targetLeft = self.hasTargetNodes(node.left, p, q)
        targetRight = self.hasTargetNodes(node.right, p, q)
        targetMiddle = node if (node.val == p.val or node.val == q.val) else None


        if targetMiddle:
            #print('target middle: {}'.format(targetMiddle.val))
            return targetMiddle
        else:
            if targetLeft and targetRight:
                #print('left: {}, right: {}'.format(targetLeft.val, targetRight.val))
                return node
            elif targetLeft:
                #print('node: {}, left: {}'.format(node.val, targetLeft.val))
                return targetLeft
            elif targetRight:
                #print('node: {}, right: {}'.format(node.val, targetRight.val))
                return targetRight
            else:
                return None

