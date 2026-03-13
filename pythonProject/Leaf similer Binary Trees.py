#time complexity 31ms (87.02%)
#space complexity 16.45mb (71.84%)
#Linked Lists

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def leafSimilar(self, root1: [TreeNode], root2: [TreeNode]) -> bool:

        def leaves(root, leaves_list):
            if not root:
                return
            if not root.left and not root.right:
                leaves_list.append(root.val)
                return
            leaves(root.left, leaves_list)
            leaves(root.right, leaves_list)

        leaves1, leaves2 = [], []
        leaves(root1, leaves1)
        leaves(root2, leaves2)

        if leaves1 == leaves2:
            return True
        return False







