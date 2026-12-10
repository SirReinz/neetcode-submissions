# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        if not root:
            return False

        def dfs(node: TreeNode, total, targetSum):
            if node.left == None and node.right == None:
                if total+node.val != targetSum:
                    return False
                else:
                    return True
            if node.left and node.right:
                if True in (dfs(node.left, total+node.val, targetSum), dfs(node.right, total+node.val, targetSum)):
                    return True
                else:
                    return False
            if node.left:
                return dfs(node.left, total+node.val, targetSum)
            if node.right:
                return dfs(node.right, total+node.val, targetSum)
        
        return dfs(root, 0, targetSum)

            

            