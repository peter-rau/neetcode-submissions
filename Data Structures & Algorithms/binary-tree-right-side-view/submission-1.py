# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def __init__(self):
        self.deepestLevel = 0
        self.result = []

    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        
        self.rightSide(root, 1)
        return self.result

    
    def rightSide(self, node, level):
        if level > self.deepestLevel:
            self.result.append(node.val)
            self.deepestLevel = level
        
        if node.right:
            self.rightSide(node.right, level + 1)
        if node.left:
            self.rightSide(node.left, level + 1)