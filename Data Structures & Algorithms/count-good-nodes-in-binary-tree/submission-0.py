# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


#we need to start at the root and check if parent is greater or less than its children
# if greater mark as good node, else mark not good 
# so basically keep track of current max at all times 

class Solution:
    ct=0
    def goodNodes(self, root: TreeNode) -> int:

        ct=0
        def dfs(node,max_val):
            nonlocal ct
            if node is None:
                return 
            if(node.val>=max_val):
                max_val=node.val
                ct+=1
            dfs(node.left,max_val)
            dfs(node.right,max_val)
        dfs(root,float("-inf"))
        return ct



        