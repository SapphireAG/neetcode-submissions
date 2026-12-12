# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

#if k>height of tree then the kth smallest is in the right subtree at k-height edges down 
#if k<height then in left subtree and at the height=k
#if the total number of nodes in the tree are<k then None 
#if root is null then None 
#at each root perform an inorder traversal until you reach k


class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # if root is None:
        #     return None
        res=[]
        def inorder(curr):
            
            if curr is None:
                return None
            
            left=inorder(curr.left)
            res.append(curr.val)
            right=inorder(curr.right)

        inorder(root)
        return res[k-1]