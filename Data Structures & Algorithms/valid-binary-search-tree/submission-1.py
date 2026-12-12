# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

#for a valid tree, every candidate in the left subtree is smaller than the candidate as root and every candidate in the right subtree

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        def valid(node,left,right):
            if not node:
                return True 
            if not (node.val<right and node.val>left):
                return False
            
            return (valid(node.left,left,node.val) and valid(node.right,node.val,right)) #left subtree and right subtree
        return valid(root, float("-inf"),float("inf"))
    
        



        
        