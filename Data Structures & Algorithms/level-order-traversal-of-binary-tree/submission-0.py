# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        queue = []
        queue.append([root])
        level = 1
        while True:
            newLevelNodes = []
            levelNodes = queue[-1]
            for n in levelNodes:
                if n.left:
                    newLevelNodes.append(n.left)
                if n.right:
                    newLevelNodes.append(n.right)
            if newLevelNodes:
                queue.append(newLevelNodes)
            else:
                break
        
        result = [[n.val for n in listNodes] for listNodes in queue]

        return result