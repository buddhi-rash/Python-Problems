#time complexity 123ms (79.60%)
#space complexity 30.98mb (74.93%)
#Binary Tree DFS


# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return

        def good(root, current_max, count):
            if not root:
                return
            if root.val >= current_max:
                count[0] += 1
                current_max = root.val
            good(root.left, current_max, count)
            good(root.right, current_max, count)

            return count[0]

        count = [0]
        return good(root, root.val, count)


"""The problem lies in how the count variable is handled within the recursive function good. In Python, 
integers are immutable, so when you pass count into a function and modify it inside that function,
 you're actually modifying a local copy of count rather than the original variable. To fix this, 
 you can use a mutable object like a list to keep track of count across recursive calls. can use a list as above"""

