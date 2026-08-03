# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        max_lv, max_width = self.recursive(root)

        return max(max_lv, max_width)


    def recursive(self, node) -> (int, int):
        if not node.left and not node.right:
            print('N: {}, {}'.format(node.val, (1, 0)))
            return 0, 0
        left_lv = 0
        right_lv = 0
        left_max_width = 0
        right_max_width = 0
        if node.left:
            left_lv, left_max_width = self.recursive(node.left)
            left_lv += 1
        if node.right:
            right_lv, right_max_width = self.recursive(node.right)
            right_lv += 1
        
        ret = (max(left_lv, right_lv), max(left_lv + right_lv, left_max_width, right_max_width))
        print('N: {}, {}'.format(node.val, ret))
        return ret