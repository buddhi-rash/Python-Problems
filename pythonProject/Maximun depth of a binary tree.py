#time complexity 44ms (28.69%)
#space complexity 17.53mb (68.17%)
#Binary Trees

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def maxDepth(self, root: [TreeNode]) -> int:
        def depth(root):
            if not root:
                return 0
            return 1 + max(depth(root.left), depth(root.right))

        return depth(root)


#we can use self.

class Solution:
    def maxDepth(self, root: [TreeNode]) -> int:
        if not root:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))





