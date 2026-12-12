# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:
            return []
        # result=[]
        # while root.right:
        #     result.append(root.right)
        res=[]
        queue=deque([root])
        while queue:
            level_size=len(queue)
            for i in range(level_size):
                node=queue.popleft()
                if(i==level_size-1):
                    res.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
                
        #the objective is to find the rightmost node at each step
        #if null on the rifht the left nodes can also be visible 
        #Brute force is to check each level from the right and the first node 
        #that is not none is the answer 
        return res