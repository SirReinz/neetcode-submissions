# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:

        def dfs(node: TreeNode, total, targetSum):
            if not node:
                return False
            if node.left == None and node.right == None:
                if total+node.val != targetSum:
                    return False
                else:
                    return True
            
            return dfs(node.left, total+node.val, targetSum) or dfs(node.right, total+node.val, targetSum)
        
        return dfs(root, 0, targetSum)
