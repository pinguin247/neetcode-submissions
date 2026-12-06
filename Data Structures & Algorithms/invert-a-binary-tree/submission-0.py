# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # root = 1
        if not root:
            return

        left = root.left
        right = root.right
        root.left = right
        root.right = left

        self.invertTree(root.left)
        #print(root.val)
        self.invertTree(root.right)
        #print(root.val)

        return root
