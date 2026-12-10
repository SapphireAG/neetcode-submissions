# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        
        diff=[]
        bal_h=[0,1]
        def dfs(curr):
            if curr is None:
                return 0
            left=dfs(curr.left)
            right=dfs(curr.right)
            diff.append(abs(left-right))
            return 1+max(left,right)
        dfs(root)
        for e in diff:
            if e not in bal_h:
                return False
        return True
